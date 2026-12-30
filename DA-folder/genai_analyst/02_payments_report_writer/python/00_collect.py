"""Step 0, only needed for a new quarter. Turns the many small JSON files of PhonePe Pulse into two CSV files.
First: git clone --depth 1 https://github.com/PhonePe/pulse      then: python python/00_collect.py path/to/pulse"""
import json
import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
data = Path(sys.argv[1]) / "data"
TYPES = {"Retail": "shop_payments", "P2P": "person_payments", "Utility": "bill_payments"}


def quarters(folder):
    for file in sorted(folder.glob("20*/*.json")):
        yield f"{file.parent.name}-Q{file.stem}", json.loads(file.read_text(encoding="utf-8"))["data"]


states, districts = [], []
for quarter, content in quarters(data / "map/transaction/hover/country/india"):
    for place in content["hoverDataList"]:
        states.append({"state": place["name"], "quarter": quarter, "payments": place["metric"][0]["count"],
                       "value_rupees": round(place["metric"][0]["amount"])})
states = pd.DataFrame(states)

extra = []
for folder in sorted((data / "aggregated/transaction/country/india/state").iterdir()):
    state = folder.name
    row = {}
    for quarter, content in quarters(folder):
        row[quarter] = {TYPES[t["name"]]: t["paymentInstruments"][0]["count"] for t in content["transactionData"] or []}
    for kind, column in [("user", "registered_users"), ("merchant", "registered_shops")]:
        for quarter, content in quarters(data / f"aggregated/{kind}/country/india/state/{state}"):
            row.setdefault(quarter, {})[column] = (content.get("aggregated") or {}).get("registeredCount")
    extra += [{"folder": state, "quarter": q, **values} for q, values in row.items()]
    for quarter, content in quarters(data / f"map/transaction/hover/country/india/state/{state}"):
        for place in content["hoverDataList"] or []:
            districts.append({"folder": state, "district": place["name"], "quarter": quarter,
                              "payments": place["metric"][0]["count"], "value_rupees": round(place["metric"][0]["amount"])})
extra, districts = pd.DataFrame(extra), pd.DataFrame(districts)


def tidy(name):
    name = name.replace("-", " ").replace("&", "and").replace("  ", " ").strip().title().replace(" And ", " and ")
    return name.removesuffix(" District").removesuffix("District").strip()


states["state"], extra["state"], districts["state"] = states["state"].map(tidy), extra["folder"].map(tidy), districts["folder"].map(tidy)
districts["district"] = districts["district"].str.replace("district", "").map(tidy)
districts['district'] = districts['district'].replace({'Dr Br Ambedkar Konaseema': 'Dr B. R. Ambedkar Konaseema'})
print("names only in one place:", set(states["state"]) ^ set(extra["state"]))
full = states.merge(extra.drop(columns="folder"), on=["state", "quarter"], how="outer", validate="1:1").sort_values(["state", "quarter"])
full.to_csv(ROOT / "data/raw/state_quarter.csv", index=False)
districts[["state", "district", "quarter", "payments", "value_rupees"]].sort_values(["state", "district", "quarter"]).to_csv(ROOT / "data/raw/district_quarter.csv", index=False)
print(full.shape, districts.shape, full["quarter"].min(), full["quarter"].max())
