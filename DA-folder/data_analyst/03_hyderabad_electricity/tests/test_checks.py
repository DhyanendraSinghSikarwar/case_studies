"""Break a file on purpose, one way at a time, and make sure the check notices. Run: python -m pytest tests"""
import sys
from pathlib import Path
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from checks import check_file, clean


@pytest.fixture
def good():
    return pd.DataFrame({
        "circle": ["A", "A"], "division": ["D", "D"], "subdivision": ["S", "S"], "section": ["X", "X"], "area": ["P", "Q"],
        "catdesc": ["DOMESTIC"] * 2, "catcode": ["1"] * 2, "totservices": ["10", "4"], "billdservices": ["8", None],
        "units": ["500", "0"], "load": ["12", "3"]})


def test_good_file_passes(good):
    assert check_file(good, "good")["problem"] == ""


def test_missing_column(good):
    assert "billdservices" in check_file(good.drop(columns="billdservices"), "x")["problem"]


def test_repeated_rows_are_counted_and_removed(good):
    twice = pd.concat([good, good])
    assert check_file(twice, "x")["repeated_rows"] == 2
    assert len(clean(twice)) == 2


def test_text_in_a_number(good):
    good.loc[0, "units"] = "five hundred"
    assert "hold text" in check_file(good, "x")["problem"]


def test_more_billed_than_total(good):
    good.loc[0, "billdservices"] = "11"
    assert "more billed" in check_file(good, "x")["problem"]


def test_blank_billed_count_with_units_is_a_problem(good):
    good.loc[1, "units"] = "90"
    assert "blank although" in check_file(good, "x")["problem"]


def test_blank_billed_count_means_nobody_was_billed(good):
    assert clean(good)["unbilled"].tolist() == [2, 4]
