"""Checks my formulas against the statsmodels library and against hand-made cases. Run: python -m pytest"""
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.stats import chisquare
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportions_ztest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))
import stats_tools as st


def test_split_check_matches_scipy():
    assert st.split_check(5200, 4800) == pytest.approx(chisquare([5200, 4800]).pvalue)


def test_even_split_is_fine_and_uneven_split_is_caught():
    assert st.split_check(5000, 5000) == 1
    assert st.split_check(29420, 38531) < 0.001


def test_compare_rates_matches_statsmodels():
    _, p = proportions_ztest([310, 260], [2000, 2000])
    assert st.compare_rates(310, 2000, 260, 2000)[3] == pytest.approx(p)


def test_ratio_variance_equals_plain_variance_when_each_session_has_one_search():
    x = np.array([1, 0, 0, 1, 1, 0, 1, 0], float)
    ratio, variance = st.ratio_and_variance(x, np.ones(8))
    assert ratio == 0.5
    assert variance == pytest.approx(x.var(ddof=1) / 8)


def test_ratio_variance_matches_resampling():
    rng = np.random.default_rng(1)
    searches = rng.integers(1, 6, 4000).astype(float)
    clicks = rng.binomial(searches.astype(int), rng.beta(1, 4, 4000)).astype(float)
    _, variance = st.ratio_and_variance(clicks, searches)
    picks = rng.integers(0, 4000, (2000, 4000))
    draws = clicks[picks].sum(axis=1) / searches[picks].sum(axis=1)
    assert np.sqrt(variance) == pytest.approx(draws.std(), rel=0.06)


def test_sample_size_is_close_to_statsmodels():
    p0, p1 = 0.17, 0.18
    effect = 2 * np.arcsin(np.sqrt(p1)) - 2 * np.arcsin(np.sqrt(p0))
    other = NormalIndPower().solve_power(effect, alpha=0.05, power=0.8)
    assert st.sessions_per_group(p0, p1 - p0) == pytest.approx(other, rel=0.01)
