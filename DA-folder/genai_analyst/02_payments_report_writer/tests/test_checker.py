"""The checker has to catch wrong sentences and let right ones pass."""
import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))
from checker import check  # noqa: E402

PAYMENTS = {"facts": {"state": "Bihar", "period": "July to September 2026", "n": "226.0 crore", "q": "down 1.3%", "y": "up 25.3%"},
            "must": ["Bihar", "226.0 crore", "1.3%", "25.3%"], "moves": [("1.3%", "down"), ("25.3%", "up")],
            "compared_with": [("1.3%", "quarter"), ("25.3%", "year")]}
AVERAGE = {"facts": {"now": "₹1,078", "before": "₹1,181", "direction": "down"}, "must": ["₹1,078", "₹1,181"], "old": "₹1,181", "moves": [(None, "down")]}
SHOPS = {"facts": {"now": "64.2%", "before": "64.3%", "direction": "down"}, "must": ["64.2%", "64.3%"], "old": "64.3%", "moves": [(None, "down")]}
PLACES = {"facts": {"a": "Patna", "b": "11.6%", "c": "Pashchim Champaran", "d": "up 29.7%"}, "must": ["Patna", "11.6%", "Pashchim Champaran", "29.7%"],
          "moves": [("29.7%", "up")], "belongs": [("11.6%", "Patna"), ("29.7%", "Pashchim Champaran")]}


@pytest.mark.parametrize("sentence, group", [
    ("Bihar made 226.0 crore payments in July to September 2026, down 1.3% from the quarter before but up 25.3% from a year ago.", PAYMENTS),
    ("The average payment fell from ₹1,181 to ₹1,078.", AVERAGE),
    ("Payments to shops made up 64.2% of the total, down from 64.3% a year ago.", SHOPS),
    ("Patna had the most payments with 11.6%, and Pashchim Champaran grew fastest at 29.7%.", PLACES),
])
def test_right_sentences_pass(sentence, group):
    assert check(sentence, group) == []


@pytest.mark.parametrize("sentence, group, problem", [
    ("Bihar made 226.0 crore payments, down 1.3% on the quarter but up 25.8% on the year.", PAYMENTS, "25.8% is not in the facts"),
    ("Bihar made 226.0 lakh payments, down 1.3% on the quarter but up 25.3% on the year.", PAYMENTS, "226.0 lakh is not in the facts"),
    ("Bihar made 226.0 crore payments, up 1.3% on the quarter and up 25.3% on the year.", PAYMENTS, "should say down for 1.3%"),
    ("Bihar made 226.0 crore payments, up 25.3% on the year.", PAYMENTS, "1.3% is missing"),
    ("The average payment rose from ₹1,181 to ₹1,078.", AVERAGE, "should say down"),
    ("The average payment is ₹1,078. It was ₹1,181.", AVERAGE, "does not say that it went down"),
    ("₹1,078, down from ₹1,181", AVERAGE, "not a full sentence"),
    ("", AVERAGE, "empty"),
    ("Bihar made 226.0 crore payments, up 25.3% from the quarter before and down 1.3% from a year ago.", PAYMENTS, "against the quarter before"),
    ("The average payment fell from ₹1,078 a year ago to ₹1,181.", AVERAGE, "₹1,181 was the number a year ago"),
    ("Pashchim Champaran had the most payments, with 11.6%, and Patna grew fastest, up 29.7%.", PLACES, "11.6% belongs to Patna"),
])
def test_wrong_sentences_are_caught(sentence, group, problem):
    assert any(problem in p for p in check(sentence, group)), check(sentence, group)
