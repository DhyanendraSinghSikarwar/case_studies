"""How sure am I about the rates, and how long would a fair test take?

Reads the visits table that the SQL step made. Writes two answer files to outputs.
"""
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
from scipy.stats import norm

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"


def rate_difference(x0, n0, x1, n1, sure=0.95):
    """Difference between two rates with its range (normal approximation, fine for samples this big)."""
    p0, p1 = x0 / n0, x1 / n1
    error = np.sqrt(p0 * (1 - p0) / n0 + p1 * (1 - p1) / n1)
    z = norm.ppf(0.5 + sure / 2)
    return p1 - p0, p1 - p0 - z * error, p1 - p0 + z * error


def people_per_group(base, lift, false_alarm=0.05, power=0.80):
    """Visits needed in EACH group to notice a rise of `lift` (0.02 = 2 points) from `base`."""
    p0, p1 = base, base + lift
    z = norm.ppf(1 - false_alarm / 2) + norm.ppf(power)
    return int(np.ceil(z ** 2 * (p0 * (1 - p0) + p1 * (1 - p1)) / lift ** 2))


def main():
    con = duckdb.connect(str(ROOT / "data" / "shop.duckdb"), read_only=True)
    counts = con.sql("""
        SELECT product_group, period, COUNT(*) AS visits,
               COUNT(*) FILTER (did_cart) AS carts,
               COUNT(*) FILTER (did_buy) AS buys,
               COUNT(*) FILTER (did_cart AND did_buy) AS cart_buys
        FROM visits WHERE period IN ('Oct to Nov', 'Jan to Feb')
        GROUP BY ALL""").df().set_index(["product_group", "period"])

    rows = []
    for group in ["Everything else", "Video cards"]:
        before, after = counts.loc[(group, "Oct to Nov")], counts.loc[(group, "Jan to Feb")]
        for name, top, bottom in [("Visit to cart", "carts", "visits"),
                                  ("Cart to purchase", "cart_buys", "carts"),
                                  ("Visit to purchase", "buys", "visits")]:
            diff, low, high = rate_difference(before[top], before[bottom], after[top], after[bottom])
            rows.append({"product_group": group, "rate": name,
                         "before_pct": 100 * before[top] / before[bottom],
                         "after_pct": 100 * after[top] / after[bottom],
                         "change_points": 100 * diff, "range_low": 100 * low, "range_high": 100 * high,
                         "clear_change": "Yes" if low > 0 or high < 0 else "No"})
    pd.DataFrame(rows).round(2).to_csv(OUT / "q08a_rate_changes.csv", index=False)

    # How long would a test on cart visits take? Use the newest full weeks as the guide to traffic.
    base, per_week = con.execute("""
        SELECT AVG(did_buy::INT), COUNT(*) / 8.0 FROM visits
        WHERE did_cart AND started_at >= DATE '2021-01-04' AND started_at < DATE '2021-03-01'""").fetchone()
    plan = []
    for lift in [0.01, 0.02, 0.03, 0.05]:
        n = people_per_group(base, lift)
        plan.append({"smallest_rise_worth_finding_points": 100 * lift,
                     "cart_to_buy_now_pct": round(100 * base, 1),
                     "cart_visits_per_group": n,
                     "cart_visits_per_week": round(per_week),
                     "weeks_needed": round(2 * n / per_week, 1)})
    pd.DataFrame(plan).to_csv(OUT / "q08b_test_length.csv", index=False)
    con.close()


if __name__ == "__main__":
    main()
