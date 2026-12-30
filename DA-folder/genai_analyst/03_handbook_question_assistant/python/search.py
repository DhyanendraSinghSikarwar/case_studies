"""Step 2. Three ways to find the right pieces: by words, by meaning, and both together."""
import json
import math
import re
from collections import Counter
from pathlib import Path
import numpy as np
import ai
from pieces import all_pieces

ROOT = Path(__file__).resolve().parent.parent
MEANING_MODEL = "nomic-embed-text"
SAVED = ROOT / "saved_meaning_numbers.json"
SKIP = set("a an the is are was were be been do does did i my me we you your it its of in on at to for from and or if how what when who which "
           "where can may will would should have has had after before by with as this that there them they any get".split())


def words(text):
    """Lower case, no very common words, and a simple cut of endings: hours -> hour, booking -> book."""
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w not in SKIP:
            for ending in ("ing", "ies", "es", "s", "ed"):
                if w.endswith(ending) and len(w) - len(ending) >= 3:
                    w = w[: -len(ending)] + ("y" if ending == "ies" else "")
                    break
            out.append(w)
    return out


class Search:
    def __init__(self):
        self.pieces = all_pieces()
        self.texts = (self.pieces["heading"] + "\n" + self.pieces["text"]).tolist()
        self.counts = [Counter(words(t)) for t in self.texts]
        self.lengths = np.array([sum(c.values()) for c in self.counts])
        self.in_pieces = Counter(w for c in self.counts for w in c)          # in how many pieces is each word?
        self.saved = json.loads(SAVED.read_text()) if SAVED.exists() else {}
        self.vectors = self._meaning(["search_document: " + t for t in self.texts])

    # --- by words (BM25) ---
    def word_scores(self, question, k=1.5, b=0.75):
        scores = np.zeros(len(self.texts))
        for w in set(words(question)):
            n = self.in_pieces.get(w, 0)
            if n:
                rare = math.log(1 + (len(self.texts) - n + 0.5) / (n + 0.5))     # rare words count more
                tf = np.array([c[w] for c in self.counts])
                scores += rare * tf * (k + 1) / (tf + k * (1 - b + b * self.lengths / self.lengths.mean()))
        return scores

    # --- by meaning (embeddings) ---
    def _meaning(self, texts):
        missing = [t for t in texts if t not in self.saved]
        for start in range(0, len(missing), 32):
            batch = missing[start:start + 32]
            reply = ai._post("/api/embed", {"model": MEANING_MODEL, "input": batch})
            for text, vector in zip(batch, reply["embeddings"]):
                self.saved[text] = [round(v, 5) for v in vector]
        if missing:
            SAVED.write_text(json.dumps(self.saved))
        vectors = np.array([self.saved[t] for t in texts])
        return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)

    def meaning_scores(self, question):
        return self.vectors @ self._meaning(["search_query: " + question])[0]

    # --- both ---
    def find(self, question, method="meaning", top=4):
        """Returns the best pieces, best first. 'both' adds 1 / (60 + place) from each list, so a piece high in both lists wins."""
        lists = []
        if method in ("words", "both"):
            lists.append(np.argsort(-self.word_scores(question), kind="stable"))
        if method in ("meaning", "both"):
            lists.append(np.argsort(-self.meaning_scores(question), kind="stable"))
        total = np.zeros(len(self.texts))
        for order in lists:
            total[order] += 1 / (60 + np.arange(1, len(order) + 1))
        return self.pieces.iloc[np.argsort(-total, kind="stable")[:top]]
