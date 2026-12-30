"""The formulas an experiment needs, written out so each one can be explained."""
import numpy as np
from scipy.stats import chi2, norm


def two_sided_p(z):
    return 2 * norm.sf(np.abs(z))


def split_check(n_a, n_b, planned_share_a=0.5):
    """Sample ratio mismatch: did each group get the share of sessions it should?

    Returns the p-value. Below 0.001 means something is wrong with the split or the logging.
    """
    total = n_a + n_b
    want_a, want_b = total * planned_share_a, total * (1 - planned_share_a)
    statistic = (n_a - want_a) ** 2 / want_a + (n_b - want_b) ** 2 / want_b
    return chi2.sf(statistic, df=1)


def compare_rates(x_a, n_a, x_b, n_b, sure=0.95):
    """Difference b - a between two shares, its range, and the p-value."""
    p_a, p_b = x_a / n_a, x_b / n_b
    pooled = (x_a + x_b) / (n_a + n_b)
    z = (p_b - p_a) / np.sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))
    error = np.sqrt(p_a * (1 - p_a) / n_a + p_b * (1 - p_b) / n_b) * norm.ppf(0.5 + sure / 2)
    return p_b - p_a, p_b - p_a - error, p_b - p_a + error, two_sided_p(z)


def ratio_and_variance(top, bottom):
    """A metric like clicks per search, when SESSIONS were put into groups, not searches.

    Searches in one session are alike, so counting each search as independent makes the result look
    more certain than it is. The delta method works with one (clicks, searches) pair per session.
    """
    n = len(top)
    ratio = top.sum() / bottom.sum()
    leftover = top - ratio * bottom
    return ratio, leftover.var(ddof=1) / (n * bottom.mean() ** 2)


def sessions_per_group(base, lift, false_alarm=0.05, power=0.80):
    """Sessions needed in EACH group to notice a rise of `lift` (0.01 = 1 point) from `base`."""
    p0, p1 = base, base + lift
    z = norm.ppf(1 - false_alarm / 2) + norm.ppf(power)
    return int(np.ceil(z ** 2 * (p0 * (1 - p0) + p1 * (1 - p1)) / lift ** 2))
