"""How long should the repeat of this test run? Uses group b, whose log looks complete, as the starting point."""
import math
from pathlib import Path

import duckdb
import pandas as pd

from stats_tools import sessions_per_group

ROOT = Path(__file__).resolve().parent.parent


def main():
    con = duckdb.connect(str(ROOT / "data" / "search.duckdb"), read_only=True)
    base, per_day = con.execute("""
        SELECT AVG((clicks > 0)::INT), COUNT(*) / COUNT(DISTINCT day)
        FROM sessions WHERE test_group = 'b' AND day < DATE '2016-03-08'     -- the last day is not complete
    """).fetchone()
    rows = []
    for lift in (0.005, 0.01, 0.02):
        n = sessions_per_group(base, lift)
        days = 2 * n / (2 * per_day)                   # both groups together get twice the traffic of b
        rows.append({"rise_worth_finding_points": 100 * lift, "with_click_now_pct": round(100 * base, 1),
                     "sessions_per_group": n, "sessions_per_group_per_day": round(per_day),
                     "days_needed": round(days, 1), "run_for_weeks": max(1, math.ceil(days / 7))})
    pd.DataFrame(rows).to_csv(ROOT / "outputs" / "08_next_test.csv", index=False)


if __name__ == "__main__":
    main()
