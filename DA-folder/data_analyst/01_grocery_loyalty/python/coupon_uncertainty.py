"""How sure can we be about the coupon result?

Reads powerbi/data/fact_coupon_test.csv (made by the SQL steps 8 and 9).

1. Compares mailed and not mailed at-risk shoppers inside each spend band.
2. Repeats the sum on 2,000 random re-draws of the shoppers (a bootstrap) to get a 95% range.
   Shoppers are re-drawn whole, because one shopper can appear in more than one mailing.
3. Measures the same gap in the 8 weeks BEFORE the mailing. A fair comparison would show no gap there.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
data = pd.read_csv(ROOT / "powerbi" / "data" / "fact_coupon_test.csv")
shopper_no, shoppers = pd.factorize(data["household_id"])
cell = (data["spend_band"] - 1) * 2 + (data["mailed"] == "Mailed")   # 4 bands x 2 groups = 8 cells


def gap(column, times_drawn):
    """Mailed minus not mailed, in percent of earlier spend, weighted by the money in each band."""
    w = times_drawn[shopper_no]
    before = np.bincount(cell, w * data["spend_before"], 8).reshape(4, 2)
    after = np.bincount(cell, w * data[column], 8).reshape(4, 2)
    kept = after / before
    return 100 * np.average(kept[:, 1] - kept[:, 0], weights=before.sum(axis=1))


rng = np.random.default_rng(42)
n = len(shoppers)
draws = [rng.multinomial(n, np.full(n, 1 / n)) for _ in range(2000)]
rows = []
for label, column in [("8 weeks after the mailing", "spend_next_8w"), ("8 weeks before the mailing", "spend_last_8w")]:
    low, high = np.percentile([gap(column, d) for d in draws], [2.5, 97.5])
    rows.append({"period": label, "gap_points": round(gap(column, np.ones(n)), 1),
                 "low_95": round(low, 1), "high_95": round(high, 1)})
result = pd.DataFrame(rows)
result.to_csv(ROOT / "outputs" / "08c_coupon_uncertainty.csv", index=False)
print(result.to_string(index=False))
