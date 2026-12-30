"""Hiding private details must work, and must leave harmless numbers alone."""
import importlib
import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))
hide = importlib.import_module("02_hide_private_data").hide


@pytest.mark.parametrize("before, after", [
    ("Call me on 9000000001", "Call me on [PHONE]"),
    ("whatsapp +91 9000000003 pls", "whatsapp [PHONE] pls"),
    ("mail ravi.k@example.com", "mail [EMAIL]"),
    ("refund to ravi.k@okbank", "refund to [UPI_ID]"),
    ("card 4000 1234 5678 9010 charged", "card [CARD] charged"),
    ("My name is Ravi Kumar", "My name is [NAME]"),
])
def test_private_details_are_hidden(before, after):
    assert hide(before) == after


@pytest.mark.parametrize("text", ["500065 is my pincode", "72*36 size cost?", "my order no is 15487", "I am 22 years old", "Rs 12000 or 9,989", "It's been 30 days"])
def test_harmless_numbers_stay(text):
    assert hide(text) == text
