"""Step 4. Compares the AI with the people who sorted the messages, and with two simpler methods that need no AI."""
import re
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline, make_union

ROOT = Path(__file__).resolve().parent.parent
NONE = "None of these"
CHOSEN_PROMPT = 2           # as good as prompt 3 on the 100 practice messages, and less than half as long. See outputs/04_practice.csv
labelled, practice, final = (pd.read_csv(ROOT / f"outputs/02_{p}_safe.csv") for p in ("labelled", "practice", "final"))

# --- Simple method 1: key words, written after reading only the 324 labelled messages. The first match wins. ---
KEYWORDS = [
    ("Pillows", r"pillow|cushion"), ("Cancel order", r"cancel"), ("Warranty", r"warrant"), ("Trial offer", r"trial|100 ?night|100 free"),
    ("Pay in instalments", r"\bemi\b|instal|financ|down ?payment|interest"), ("Cash on delivery", r"\bcod\b|cash on|pay later on"),
    ("Return or exchange", r"return|refund|exchange|replace"), ("Discounts and offers", r"offer|discount|coupon"),
    ("Custom size", r"custom"), ("Late delivery", r"delay|not receiv|haven't received|so long|days|month"),
    ("Order status", r"status|track|where is my"), ("Delivery area", r"pin ?code|deliver"),
    ("Shops and dealers", r"shop|store|show ?room|dealer|branch|retail|demo"), ("Compare products", r"compar|differen|\bvs\b"),
    ("Ergo mattress", r"ergo"), ("Ortho mattress and back pain", r"ortho|pain|\bback\b|slip disc"),
    ("Price", r"price|cost|rate\b|how much"), ("Standard sizes", r"size|inch|king|queen|length|\d ?[x*] ?\d"),
    ("Wants to buy or a call", r"buy|call|agent|contact|order|touch"), ("About the company", r"\bsof\b|company"),
    ("Product range", r"product|mattress|feature|variant"),
]


def by_keywords(text):
    return next((topic for topic, rule in KEYWORDS if re.search(rule, text, re.I)), NONE)


# --- Simple method 2: a small machine learning model that learns from the 324 labelled messages. ---
model = make_pipeline(
    make_union(TfidfVectorizer(ngram_range=(1, 2)), TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5))),
    LogisticRegression(C=10, max_iter=3000, class_weight="balanced"))
model.fit(labelled["safe_message"], labelled["human_topic"])


def by_model(messages, limit):
    """The labelled messages hold no 'None of these', so the model says it when its best guess is weaker than the limit."""
    chance = model.predict_proba(messages)
    return np.where(chance.max(axis=1) < limit, NONE, model.classes_[chance.argmax(axis=1)])


limits = np.arange(0.05, 0.95, 0.05)
limit = max(limits, key=lambda x: (by_model(practice["safe_message"], x) == practice["human_topic"]).mean())

practice_rows = [{"method": f"AI, prompt {v}", "right": (pd.read_csv(ROOT / f"outputs/03_practice_prompt{v}.csv").eval("ai_topic == human_topic")).mean()} for v in (1, 2, 3)]
practice_rows += [{"method": "Key words", "right": (practice["safe_message"].map(by_keywords) == practice["human_topic"]).mean()},
                  {"method": f"Small model, limit {limit:.2f}", "right": (by_model(practice["safe_message"], limit) == practice["human_topic"]).mean()}]
pd.DataFrame(practice_rows).round(3).to_csv(ROOT / "outputs/04_practice.csv", index=False)
print(pd.DataFrame(practice_rows).round(3).to_string(index=False), "\n")

# --- The final messages, each method once ---
final["Key words"] = final["safe_message"].map(by_keywords)
final["Small model"] = by_model(final["safe_message"], limit)
for v in (1, 2, 3):
    file = ROOT / f"outputs/03_final_prompt{v}.csv"
    if file.exists():
        final[f"AI, prompt {v}"] = pd.read_csv(file)["ai_topic"]
methods = [c for c in final.columns if c in ("Key words", "Small model") or c.startswith("AI, prompt")]
best_ai = f"AI, prompt {CHOSEN_PROMPT}"
truth, asked = final["human_topic"], final["human_topic"] != NONE
random = np.random.default_rng(1)
picks = random.integers(0, len(final), (4000, len(final)))         # draw the 297 messages again and again, to see how much luck matters

rows = []
for m in methods:
    right = (final[m] == truth).to_numpy()
    low, high = np.percentile(right[picks].mean(axis=1), [2.5, 97.5])
    rows.append({"method": m, "right": right.mean(), "low": low, "high": high,
                 "right_when_topic_exists": right[asked].mean(), "right_when_none": right[~asked].mean()})
scores = pd.DataFrame(rows).round(3)
scores.to_csv(ROOT / "outputs/04_scores.csv", index=False)
print(scores.to_string(index=False), "\n")
gap = ((final[best_ai] == truth).to_numpy()[picks].mean(axis=1) - (final["Small model"] == truth).to_numpy()[picks].mean(axis=1))
print(f"AI minus small model: {100 * ((final[best_ai] == truth).mean() - (final['Small model'] == truth).mean()):.1f} points, 95% range {100 * np.percentile(gap, 2.5):.1f} to {100 * np.percentile(gap, 97.5):.1f}\n")

# --- Topic by topic: found = of the real ones, how many did the AI find. trusted = of those the AI named, how many are right. ---
topic_rows = []
for topic in truth.value_counts().index:
    real, said = truth == topic, final[best_ai] == topic
    topic_rows.append({"topic": topic, "people_count": real.sum(), "ai_count": said.sum(), "both": (real & said).sum(),
                       "found": (real & said).sum() / real.sum(), "trusted": (real & said).sum() / said.sum() if said.sum() else None})
pd.DataFrame(topic_rows).round(3).to_csv(ROOT / "outputs/04_topics.csv", index=False)
print(pd.DataFrame(topic_rows).round(2).to_string(index=False), "\n")
wrong = final[final[best_ai] != truth]
wrong.groupby(["human_topic", best_ai]).size().sort_values(ascending=False).rename("messages").reset_index().to_csv(ROOT / "outputs/04_mix_ups.csv", index=False)

# --- Which messages should a person look at? ---
final["ai_unsure"] = pd.read_csv(ROOT / f"outputs/03_final_prompt{CHOSEN_PROMPT}.csv")["ai_unsure"]
final["agree"] = final[best_ai] == final["Small model"]
check = [{"group": name, "messages": int(rows_.sum()), "ai_right": (final[best_ai] == truth)[rows_].mean() if rows_.any() else None}
         for name, rows_ in {"AI says it is unsure": final["ai_unsure"], "AI says it is sure": ~final["ai_unsure"],
                             "AI and small model agree": final["agree"], "AI and small model disagree": ~final["agree"]}.items()]
pd.DataFrame(check).round(3).to_csv(ROOT / "outputs/04_who_to_check.csv", index=False)
print(pd.DataFrame(check).round(3).to_string(index=False))
final["send_to_person"] = ~final["agree"]
final.to_csv(ROOT / "outputs/04_final_all_methods.csv", index=False)
