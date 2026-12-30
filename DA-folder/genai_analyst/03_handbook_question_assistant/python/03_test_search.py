"""Step 3. Is the right page among the first pieces? Tested without any answer writing."""
from pathlib import Path
import re
import pandas as pd
from search import Search

ROOT = Path(__file__).resolve().parent.parent
questions = pd.read_csv(ROOT / "data/questions.csv", keep_default_na=False)
answerable = questions[questions["must_contain"] != ""]
search = Search()


def useful(piece, q):
    """A piece is useful if it is from the right page and holds the words that prove the answer."""
    right_page = piece["page"][:2] in q.answer_in_page.split("|")
    text = re.sub(r"\s+", " ", piece["text"]).lower()
    return right_page and any(proof.lower() in text for proof in q.proof_in_page.split("|"))


rows = []
for q in answerable.itertuples():
    for method in ("words", "meaning", "both"):
        found = search.find(q.question, method, top=10)
        places = [i for i, (_, piece) in enumerate(found.iterrows(), 1) if useful(piece, q)]
        rows.append({"id": q.id, "part": q.part, "question": q.question, "method": method, "place": places[0] if places else None})
result = pd.DataFrame(rows)
result.to_csv(ROOT / "outputs/03_search_places.csv", index=False)
summary = result.groupby(["part", "method"])["place"].agg(
    questions="size", first=lambda p: (p == 1).sum(), in_first_3=lambda p: (p <= 3).sum(),
    in_first_4=lambda p: (p <= 4).sum(), in_first_6=lambda p: (p <= 6).sum(), in_first_10=lambda p: p.notna().sum())
summary.to_csv(ROOT / "outputs/03_search_summary.csv")
print(summary.to_string())
