"""Tests of the parts that need no AI: cutting pages, and the check that stops bad answers."""
import importlib
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))
from pieces import all_pieces, split_long  # noqa: E402
answers = importlib.import_module("04_answer")

PIECES = pd.DataFrame([{"heading": "Leave types > Sick leave", "text": "All federal employees accrue four hours of sick leave per pay period.\nYou can use up to 13 days."}])


def make(evidence, reply, found=True):
    return {"evidence": evidence, "found": found, "reply": reply, "source": 1}


def test_a_proven_answer_is_shown():
    assert answers.check(make("accrue four hours of sick leave", "You earn four hours."), PIECES) == "shown"


def test_an_invented_sentence_is_stopped():
    assert answers.check(make("Employees earn ten hours of sick leave", "You earn ten hours."), PIECES).startswith("stopped: the copied sentence")


def test_an_invented_number_is_stopped():
    assert answers.check(make("accrue four hours of sick leave", "You earn 6 hours."), PIECES).startswith("stopped: the number 6")


def test_no_answer_is_refused():
    assert answers.check(make("", "", found=False), PIECES) == "refused by the AI"
    assert answers.check(None, PIECES) == "refused by the AI"


def test_no_paragraph_is_lost():
    text = "\n\n".join(f"Paragraph {i} " + "word " * 50 for i in range(12))
    parts = split_long(text)
    assert all(any(f"Paragraph {i} " in p for p in parts) for i in range(12)) and len(parts) > 1


def test_every_page_has_pieces():
    assert all_pieces()["page"].nunique() == 20
