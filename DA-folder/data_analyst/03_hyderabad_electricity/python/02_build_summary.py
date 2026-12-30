"""STEP 2. Read all months, clean them, and save the small tables that the Excel report uses."""
from pathlib import Path
import pandas as pd
from checks import clean

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
parts = []
for f in (ROOT / "data" / "raw" / "monthly").glob("*.csv"):
    d = clean(pd.read_csv(f, dtype=str))
    d["month"] = pd.to_datetime(f.stem, format="%b %Y")
    parts.append(d)
df = pd.concat(parts, ignore_index=True)
assert df["totservices"].notna().all() and (df["unbilled"] >= 0).all()

SUM = {"totservices": "sum", "unbilled": "sum", "units": "sum"}
circle_month = df.groupby(["month", "circle"], as_index=False).agg(SUM).rename(columns={"totservices": "connections"})
circle_month.to_csv(OUT / "02_circle_month.csv", index=False)

month = circle_month.groupby("month")[["connections", "unbilled", "units"]].sum()
month["unbilled_pct"] = (100 * month["unbilled"] / month["connections"]).round(2)
month.to_csv(OUT / "02_month.csv")

# Average month in the last 12 months against the 12 months before.
last = df["month"].max()
this_year = df[df["month"] > last - pd.DateOffset(months=12)]
year_before = df[(df["month"] <= last - pd.DateOffset(months=12)) & (df["month"] > last - pd.DateOffset(months=24))]


def average_month(d, keys, tag):
    t = d.groupby(keys)[["totservices", "unbilled"]].sum() / 12
    return t.rename(columns={"totservices": f"connections_{tag}", "unbilled": f"unbilled_{tag}"})


keys = ["circle", "division", "subdivision", "section"]
section = average_month(this_year, keys, "last12").join(average_month(year_before, keys, "before12"), how="left").round(1)
section = section[section["connections_last12"] >= 1000].reset_index()     # tiny sections give jumpy percentages
section.to_csv(OUT / "02_section_12_months.csv", index=False)

print(month.iloc[[0, -13, -1]])
print(len(df), "clean rows,", len(section), "sections with 1,000 or more connections")
c = average_month(this_year, "circle", "last12"); c["pct"] = 100 * c["unbilled_last12"] / c["connections_last12"]
print(c.sort_values("pct").round(1))
