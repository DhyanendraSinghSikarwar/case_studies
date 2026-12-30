"""Check my own calculations against statsmodels, a well known library. Run: python -m pytest tests"""
import sys
from pathlib import Path
import numpy as np
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import confint_proportions_2indep, proportions_ztest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from stats_tools import compare_two, correct_for_many


def test_z_test_matches_library():
    mine = compare_two(np.array([63]), np.array([2055]), np.array([40]), np.array([2146])).iloc[0]
    _, p = proportions_ztest([63, 40], [2055, 2146])
    low, high = confint_proportions_2indep(63, 2055, 40, 2146, method="wald")
    assert np.isclose(mine["p_value"], p) and np.isclose(mine["low"], low, atol=1e-6) and np.isclose(mine["high"], high, atol=1e-6)


def test_correction_matches_library():
    p = np.random.default_rng(1).uniform(size=500) ** 3
    assert (correct_for_many(p) == multipletests(p, 0.05, "fdr_bh")[0]).all()


def test_no_false_alarms_when_all_headlines_are_equal():
    """2,000 pretend tests where both headlines have the same true click rate. After correction almost nothing is 'real'."""
    rng = np.random.default_rng(7)
    a, b = rng.binomial(3000, 0.011, 2000), rng.binomial(3000, 0.011, 2000)
    r = compare_two(a, np.full(2000, 3000), b, np.full(2000, 3000))
    assert 0.03 < (r["p_value"] < 0.05).mean() < 0.07      # about 5% look real by luck
    assert correct_for_many(r["p_value"]).sum() <= 2       # the correction removes them
