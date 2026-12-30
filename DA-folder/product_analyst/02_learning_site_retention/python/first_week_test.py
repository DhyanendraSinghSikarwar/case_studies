"""Is the first week link fair, and how would I prove that a nudge works?

1. Compares like with like: learners on the same course run who did, or did not, look before the start.
2. Works out how many learners a real test would need.
"""
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
from scipy.stats import norm

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"


def like_for_like(learners):
    """Gap in week 8 activity between 3+ active days and fewer, inside each small group, then averaged.

    Each small group counts by n1*n0/(n1+n0), so groups that hold plenty of both kinds count the most.
    """
    keen = learners["days_active_week_1"] >= 3
    gaps, weights = [], []
    for _, group in learners.assign(keen=keen).groupby(["course_run", "looked_before_start"]):
        a, b = group[group["keen"]]["active_week_8"], group[~group["keen"]]["active_week_8"]
        if len(a) == 0 or len(b) == 0:
            continue
        gaps.append(a.mean() - b.mean())
        weights.append(len(a) * len(b) / (len(a) + len(b)))
    return np.average(gaps, weights=weights)


def people_per_group(base, lift, false_alarm=0.05, power=0.80):
    p0, p1 = base, base + lift
    z = norm.ppf(1 - false_alarm / 2) + norm.ppf(power)
    return int(np.ceil(z ** 2 * (p0 * (1 - p0) + p1 * (1 - p1)) / lift ** 2))


def main():
    con = duckdb.connect(str(ROOT / "data" / "learning.duckdb"), read_only=True)
    learners = con.sql("""SELECT course_run, looked_before_start, days_active_week_1, days_active_first_3,
                                 active_week_8, start_group FROM learners ORDER BY course_run, id_student""").df()
    con.close()
    learners["active_week_8"] = learners["active_week_8"].astype(float)

    keen = learners["days_active_week_1"] >= 3
    plain = learners[keen]["active_week_8"].mean() - learners[~keen]["active_week_8"].mean()
    fair = like_for_like(learners)
    # Range by resampling: draw the same number of learners again and again, and see how much the gap moves
    rng = np.random.default_rng(2026)
    draws = [like_for_like(learners.iloc[rng.integers(0, len(learners), len(learners))]) for _ in range(300)]
    low, high = np.percentile(draws, [2.5, 97.5])
    pd.DataFrame([
        {"comparison": "Plain: 3+ days against fewer", "gap_points": 100 * plain, "low": None, "high": None},
        {"comparison": "Like for like: same course run, same early look", "gap_points": 100 * fair,
         "low": 100 * low, "high": 100 * high},
    ]).round(1).to_csv(OUT / "q08a_like_for_like.csv", index=False)

    # Test plan: nudge learners who have not been seen in days 0 to 2, hold half back as the comparison
    alarm = learners[learners["days_active_first_3"] == 0]
    base = alarm["active_week_8"].mean()
    october = alarm["start_group"].eq("2014J").sum()
    rows = [{"smallest_rise_worth_finding_points": 100 * lift, "active_week_8_now_pct": round(100 * base, 1),
             "learners_per_group": people_per_group(base, lift),
             "alarm_learners_in_one_october_start": int(october),
             "one_start_is_enough": "Yes" if 2 * people_per_group(base, lift) <= october else "No"}
            for lift in [0.02, 0.03, 0.05, 0.08]]
    pd.DataFrame(rows).to_csv(OUT / "q08b_nudge_test_size.csv", index=False)


if __name__ == "__main__":
    main()
