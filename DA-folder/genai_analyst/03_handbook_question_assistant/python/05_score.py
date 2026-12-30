"""Step 5. Scores the answers with fixed rules. A person reads every shown answer afterwards (docs/answers_read_by_hand.csv)."""
import re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


def score(row):
    in_handbook, shown = row["must_contain"] != "", row["status"] == "shown"
    if not in_handbook:
        return "right: no answer" if not shown else "wrong: made up an answer"
    if not shown:
        return "missed: no answer"
    facts = row["must_contain"].split(";")
    return "right" if all(re.search(rf"(?<![\d,.])(?:{f})", row["reply"], re.I) for f in facts) else "wrong"


tables = []
for name in ("without_handbook", "with_handbook"):
    data = pd.read_csv(ROOT / f"outputs/04_answers_{name}.csv", keep_default_na=False)
    data["result"], data["way"] = data.apply(score, axis=1), name
    tables.append(data)
everything = pd.concat(tables)
everything[["way", "id", "part", "question", "reply", "status", "result", "evidence", "heading", "must_contain"]].to_csv(ROOT / "outputs/05_scored.csv", index=False)
summary = everything.groupby(["part", "way", "result"]).size().unstack(fill_value=0)
summary.to_csv(ROOT / "outputs/05_summary.csv")
print(summary.to_string())
