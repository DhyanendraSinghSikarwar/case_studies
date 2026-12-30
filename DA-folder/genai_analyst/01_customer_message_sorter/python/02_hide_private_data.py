"""Step 2. Hide private details before any message goes to an AI model, and test how well that works."""
import re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent

# The order matters: an email must be found before the UPI rule sees its first half, and 16 digits before 12 and 10.
RULES = [
    ("EMAIL", re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")),
    ("UPI_ID", re.compile(r"\b[\w.-]{2,}@[a-zA-Z]{2,}\b")),
    ("CARD", re.compile(r"\b\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}\b")),
    ("ID_NUMBER", re.compile(r"\b\d{4}[ -]?\d{4}[ -]?\d{4}\b")),
    ("PHONE", re.compile(r"(?<!\d)(?:\+?91[ -]?|0)?[6-9]\d{4}[ -]?\d{5}(?!\d)")),
]
NAME = re.compile(r"\b(my name is|name is|name:|myself)\s+([A-Za-z]+(?:\s[A-Z][a-z]+)?)", re.IGNORECASE)


def hide(text):
    """Replace private details with a word in brackets. The message stays readable."""
    for word, rule in RULES:
        text = rule.sub(f"[{word}]", text)
    return NAME.sub(lambda found: f"{found.group(1)} [NAME]", text)


if __name__ == "__main__":
    # Part A: messages written for this test, with made-up private details. The answer is known, so misses can be counted.
    planted = pd.read_csv(ROOT / "tests/planted_private_details.csv", dtype=str)
    planted["after"] = planted["message"].map(hide)
    planted["hidden"] = [secret not in after for secret, after in zip(planted["secret"], planted["after"])]
    result = planted.groupby("kind")["hidden"].agg(planted="size", hidden="sum").reset_index()
    result["missed"] = result["planted"] - result["hidden"]
    print(result.to_string(index=False))
    result.to_csv(ROOT / "outputs/02_private_data_test.csv", index=False)
    planted[~planted["hidden"]].to_csv(ROOT / "outputs/02_private_data_missed.csv", index=False)

    # Part B: the real messages
    for part in ["labelled", "practice", "final"]:
        data = pd.read_csv(ROOT / f"outputs/01_{part}.csv")
        data["safe_message"] = data["message"].astype(str).map(hide)
        print(part, "messages changed:", (data["safe_message"] != data["message"]).sum())
        data.to_csv(ROOT / f"outputs/02_{part}_safe.csv", index=False)
