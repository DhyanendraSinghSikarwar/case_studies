"""Extra test. The checker is only useful if it finds mistakes. So this file puts one mistake into each right sentence, in nine ways,
and counts how many the checker finds. No AI here."""
import random
import re
from pathlib import Path
import pandas as pd
from checker import DOWN, UP, check
from facts import facts_for, open_data

ROOT = Path(__file__).resolve().parent.parent
random.seed(1)
db, _ = open_data()
sentences = pd.read_csv(ROOT / "outputs/03_sentences.csv", keep_default_na=False)


def swap(text, a, b):
    """Exchanges two pieces of the text."""
    if not a or not b or a == b or a not in text or b not in text or a in b or b in a:
        return text
    return text.replace(a, "\0").replace(b, a).replace("\0", b)


def one_digit(text, f):
    spots = [m.start() for m in re.finditer(r"\d", text)]
    spot = random.choice(spots)
    return text[:spot] + str((int(text[spot]) + random.randint(1, 9)) % 10) + text[spot + 1:]


def unit(text, f):
    return text.replace("lakh crore", "crore", 1) if "lakh crore" in text else swap(text.replace("crore", "lakh", 1) if "crore" in text else text.replace("lakh", "crore", 1), "", "")


def direction(text, f):
    other = {"up": "down", "down": "up", "rose": "fell", "fell": "rose"}
    return re.sub(r"\b(up|down|rose|fell)\b", lambda m: other[m.group()], text, count=1)


MISTAKES = {
    "one digit changed": one_digit,
    "wrong unit (crore, lakh)": unit,
    "up and down exchanged": direction,
    "a number left out": lambda t, f: re.sub(r"\s?[₹\d][\d,.]*\d\s?(lakh crore|crore|lakh|%)?", "", t, count=1),
    "this year and last year exchanged": lambda t, f: swap(t, f.get("average payment now") or f.get("share of payments made to shops"), f.get("average payment a year ago") or f.get("the same share a year ago")),
    "change in the quarter and in the year exchanged": lambda t, f: swap(t, f.get("change from the quarter before") if "number of payments" in f else None, f.get("change from a year ago")),
    "wrong months": lambda t, f: t.replace("July to September", "April to June"),
    "two districts exchanged": lambda t, f: swap(t, f.get("district with the most payments"), f.get("district growing fastest in a year")),
    "a district of another state": lambda t, f: t.replace(f["district with the most payments"], "Hyderabad") if "district with the most payments" in f else t,
}

rows = []
for r in sentences.itertuples():
    group = facts_for(db, r.state, r.quarter)[1][r.part]
    for mistake, make in MISTAKES.items():
        wrong = make(r.final, group["facts"])
        if wrong != r.final:                  # some mistakes are not possible in some sentences
            problems = check(wrong, group)
            rows.append({"mistake": mistake, "state": r.state, "sentence": wrong, "found": bool(problems), "problem": "; ".join(problems)})
result = pd.DataFrame(rows)
result.to_csv(ROOT / "outputs/06_checker_test.csv", index=False)
summary = result.groupby("mistake", sort=False)["found"].agg(tested="size", found="sum")
summary.loc["all"] = summary.sum()
print(summary.to_string())
missed = result[~result["found"]]
if len(missed):
    print("Missed, for example:\n" + "\n".join(missed.groupby("mistake").first()["sentence"]))
