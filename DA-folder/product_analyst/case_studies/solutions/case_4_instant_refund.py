"""CASE 4, worked answer. Made-up practice data. Try it yourself first."""
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent.parent
OTHERS = ["Chennai", "Kolkata", "Pune"]


def change(d, city):
    """After minus before, in points. Total divided by total, never the average of weekly rates."""
    t = d[d["city"] == city].groupby("period")[["ordered_again_in_30_days", "customers"]].sum()
    rate = 100 * t["ordered_again_in_30_days"] / t["customers"]
    return rate["after"] - rate["before"]


def main():
    d = pd.read_csv(HERE / "practice_data" / "case_4_instant_refund.csv")
    print("1. Before and after, each city")
    for city in ["Hyderabad", *OTHERS]:
        print(f"   {city:<10} {change(d, city):+.2f} points")
    usual = np.mean([change(d, c) for c in OTHERS])
    print(f"2. Usual change in the other cities: {usual:+.2f} points")
    print(f"3. Hyderabad minus usual: {change(d, 'Hyderabad') - usual:+.2f} points")

    # 4. Did Hyderabad move like the others BEFORE the launch? If not, the comparison is worthless.
    d["rate"] = 100 * d["ordered_again_in_30_days"] / d["customers"]
    wide = d.pivot(index="week", columns="city", values="rate")
    gap = wide["Hyderabad"] - wide[OTHERS].mean(axis=1)
    slope = np.polyfit(gap.loc[:8].index, gap.loc[:8], 1)[0]
    print(f"4. Gap to the others, weeks 1 to 8: from {gap.loc[:8].min():.2f} to {gap.loc[:8].max():.2f}, trend {slope:+.3f} a week")

    # 5. Fake launch: pretend it started in week 5 and use only weeks 1 to 8. The answer should be near zero.
    fake = gap.loc[5:8].mean() - gap.loc[1:4].mean()
    print(f"5. Fake launch in week 5: {fake:+.2f} points")

    # 6. Pretend each other city was the launch city. Is Hyderabad special?
    print("6. The same sum for every city:")
    for city in ["Hyderabad", *OTHERS]:
        rest = [c for c in wide.columns if c != city]
        if city != "Hyderabad":
            rest.remove("Hyderabad")            # the launch city must not serve as a normal one
        print(f"   {city:<10} {change(d, city) - np.mean([change(d, c) for c in rest]):+.2f} points")


if __name__ == "__main__":
    main()
