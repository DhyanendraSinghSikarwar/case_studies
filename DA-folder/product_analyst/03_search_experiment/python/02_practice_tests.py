"""Before running a new test, test the test.

Take ONE group and split it by coin flip, 2,000 times. Nothing differs between the halves,
so every "winner" is a false alarm. A sound method gives about 5% of them.
Done for group b (complete, 1.1 searches per session) and group a (busy sessions only, 3.1 searches per session).
"""
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd

from stats_tools import ratio_and_variance, two_sided_p

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
ROUNDS = 2000
METHODS = ["Sessions with a click, one look at the end",
           "Sessions with a click, a look every day, stop at the first winner",
           "Clicks per search, one pair of numbers per session",
           "Clicks per search, every search treated as independent"]


def practice(s, rng):
    """Splits these sessions by coin flip again and again. Returns how often each method cried "winner"."""
    clicked = (s["clicks"] > 0).to_numpy(float)
    clicks, searches = s["clicks"].to_numpy(float), s["searches"].to_numpy(float)
    day_ends = np.cumsum(s.groupby("day").size().to_numpy())       # sessions seen by the end of each day
    pool = clicks.sum() / searches.sum()

    alarms = dict.fromkeys(METHODS, 0)
    for _ in range(ROUNDS):
        new = rng.random(len(s)) < 0.5

        # The share of sessions with a click, looked at after every day
        n1, n0 = np.cumsum(new)[day_ends - 1], np.cumsum(~new)[day_ends - 1]
        x1, x0 = np.cumsum(clicked * new)[day_ends - 1], np.cumsum(clicked * ~new)[day_ends - 1]
        pooled = (x1 + x0) / (n1 + n0)
        p = two_sided_p((x1 / n1 - x0 / n0) / np.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n0)))
        alarms[METHODS[0]] += p[-1] < 0.05                # look once, at the end
        alarms[METHODS[1]] += (p < 0.05).any()            # look every day and stop at the first "winner"

        # Clicks per search: the right way, and the way that treats every search as independent
        r1, v1 = ratio_and_variance(clicks[new], searches[new])
        r0, v0 = ratio_and_variance(clicks[~new], searches[~new])
        alarms[METHODS[2]] += two_sided_p((r1 - r0) / np.sqrt(v1 + v0)) < 0.05
        simple = pool * (1 - pool) * (1 / searches[new].sum() + 1 / searches[~new].sum())
        alarms[METHODS[3]] += two_sided_p((r1 - r0) / np.sqrt(simple)) < 0.05
    return alarms


def main():
    con = duckdb.connect(str(ROOT / "data" / "search.duckdb"), read_only=True)
    s = con.sql("SELECT test_group, day, clicks, searches FROM sessions ORDER BY day, session_id").df()
    con.close()
    rng = np.random.default_rng(7)
    rows = [{"sessions_from": f"Group {g}", "method": method, "false_alarms": int(n), "rounds": ROUNDS,
             "false_alarm_pct": round(100 * n / ROUNDS, 1)}
            for g in "ab" for method, n in practice(s[s["test_group"] == g], rng).items()]
    pd.DataFrame(rows).to_csv(OUT / "07_false_alarms.csv", index=False)


if __name__ == "__main__":
    main()
