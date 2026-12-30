"""The three calculations behind the project, written out so that each one can be explained."""
import numpy as np
import pandas as pd
from scipy import stats


def compare_two(clicks_a, shown_a, clicks_b, shown_b):
    """Two-proportion z-test. Is A's click rate different from B's? Works on single numbers or whole columns."""
    rate_a, rate_b = clicks_a / shown_a, clicks_b / shown_b
    pooled = (clicks_a + clicks_b) / (shown_a + shown_b)                 # the rate if there were no difference
    se_test = np.sqrt(pooled * (1 - pooled) * (1 / shown_a + 1 / shown_b))
    p_value = 2 * stats.norm.sf(np.abs(rate_a - rate_b) / se_test)
    se_range = np.sqrt(rate_a * (1 - rate_a) / shown_a + rate_b * (1 - rate_b) / shown_b)
    diff = rate_a - rate_b
    return pd.DataFrame({"diff": diff, "low": diff - 1.96 * se_range, "high": diff + 1.96 * se_range, "p_value": p_value})


def any_difference(clicks, shown):
    """Chi-square test on one whole test: do its headlines differ at all?"""
    if clicks.sum() == 0:
        return 1.0
    return stats.chi2_contingency(np.array([clicks, shown - clicks]), correction=False)[1]


def correct_for_many(p_values, level=0.05):
    """Benjamini-Hochberg. Of the results we call real, only about 5% should be false alarms.
    Sort the p-values, compare the k-th smallest with k / n * 5%, and keep everything up to the last one that passes."""
    p = np.asarray(p_values)
    order = np.argsort(p)
    passes = p[order] <= level * np.arange(1, len(p) + 1) / len(p)
    real = np.zeros(len(p), dtype=bool)
    if passes.any():
        real[order[: np.flatnonzero(passes).max() + 1]] = True
    return real


def smallest_visible_lift(rate, shown):
    """The relative rise in clicks that a two-headline comparison can detect 80% of the time."""
    return (1.96 + 0.84) * np.sqrt(2 * rate * (1 - rate) / shown) / rate
