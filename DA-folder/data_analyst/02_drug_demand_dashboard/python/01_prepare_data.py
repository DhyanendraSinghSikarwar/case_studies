"""STEP 1. Turn the CMS files into a star schema: two fact tables and three dimension tables.

In : data/raw/*.csv
Out: powerbi/data/*.csv and outputs/01_*.csv
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, OUT, MODEL = ROOT / "data" / "raw", ROOT / "outputs", ROOT / "powerbi" / "data"
YEARS = range(2020, 2025)


def clean_name(col):
    """CMS marks some names with * (a footnote). Remove it and extra spaces."""
    return col.str.replace("*", "", regex=False).str.strip()


# ---------- National file: one row per drug and maker, years side by side ----------
raw = pd.read_csv(RAW / "cms_spending_by_drug_2020_2024.csv")
# TRAP: each drug has an "Overall" row AND one row per maker. Adding every row counts the money twice.
nat = raw[raw["Mftr_Name"] == "Overall"].copy()
nat["Brnd_Name"], nat["Gnrc_Name"] = clean_name(nat["Brnd_Name"]), clean_name(nat["Gnrc_Name"])
assert not nat.duplicated(["Brnd_Name", "Gnrc_Name"]).any()

# ---------- Drug dimension ----------
GROUPS = [   # our own grouping of newer type 2 diabetes medicines, by the active ingredient
    ("GLP-1 (such as Ozempic)", r"semaglutide|tirzepatide|dulaglutide|liraglutide|exenatide|lixisenatide|albiglutide"),
    ("DPP-4 and SGLT2 together", r"empaglifloz\w*/linaglip|dapaglifloz\w*/saxaglip|ertuglifloz\w*/sitaglip"),
    ("SGLT2 (such as Jardiance)", r"empaglifloz|dapaglifloz|canaglifloz|ertuglifloz"),
    ("DPP-4 (such as Januvia)", r"sitaglip|saxaglip|linaglip|aloglip"),
]


def diabetes_group(brand, generic):
    # Left out: mixes with insulin, and the two brands sold for weight loss. The state file leaves them out too.
    if "insulin" in generic.lower() or brand in ("Wegovy", "Zepbound"):
        return "Other medicine"
    for name, pattern in GROUPS:
        if pd.Series([generic]).str.contains(pattern, case=False, regex=True).iat[0]:
            return name
    return "Other medicine"


state_names = pd.read_csv(RAW / "state_diabetes_medicine_names.csv")
names = pd.concat([
    nat[["Brnd_Name", "Gnrc_Name"]].set_axis(["brand", "generic"], axis=1),
    state_names[["brand_name", "generic_name"]].set_axis(["brand", "generic"], axis=1),
])
names["key"] = names["brand"].str.lower() + "|" + names["generic"].str.lower()
drug = names.drop_duplicates("key").sort_values(["brand", "generic"]).reset_index(drop=True)
drug.insert(0, "drug_id", drug.index + 1)
drug["drug"] = drug["brand"].where(~drug["brand"].str.lower().duplicated(keep=False), drug["brand"] + " (" + drug["generic"] + ")")
drug["diabetes_group"] = [diabetes_group(b, g) for b, g in zip(drug["brand"], drug["generic"])]
key_to_id = drug.set_index("key")["drug_id"]
assert drug["drug"].str.lower().is_unique

# ---------- National fact: one row per drug and year ----------
nat["drug_id"] = (nat["Brnd_Name"].str.lower() + "|" + nat["Gnrc_Name"].str.lower()).map(key_to_id)
fact = pd.concat([
    nat[["drug_id", f"Tot_Clms_{y}", f"Tot_Spndng_{y}", f"Tot_Benes_{y}"]]
    .set_axis(["drug_id", "claims", "spend", "patients"], axis=1).assign(year=y)
    for y in YEARS
]).dropna(subset=["spend"])
fact = fact[["year", "drug_id", "claims", "spend", "patients"]].sort_values(["year", "drug_id"])
fact["claims"] = fact["claims"].astype("int64")
fact["patients"] = fact["patients"].astype("Int64")      # blank = 10 patients or fewer, hidden by CMS for privacy

# ---------- State fact: newer diabetes medicines only ----------
state_raw = pd.read_csv(RAW / "state_diabetes_medicines_2019_2024.csv", dtype={"state_fips": str})
state_names["drug_id"] = (state_names["brand_name"].str.lower() + "|" + state_names["generic_name"].str.lower()).map(key_to_id)
sf = state_raw[state_raw["data_year"].isin(YEARS)].merge(state_names[["product_id", "drug_id"]], on="product_id")
sf = sf.rename(columns={"data_year": "year", "state_fips": "state_id", "total_claims": "claims", "total_drug_cost": "spend"})
sf["claims"] = sf["claims"].astype("int64")
state_fact = sf[["year", "state_id", "drug_id", "claims", "spend"]].sort_values(["year", "state_id", "drug_id"])
assert not state_fact.duplicated(["year", "state_id", "drug_id"]).any()

REGION = {  # United States Census Bureau regions
    "Northeast": "Connecticut Maine Massachusetts New_Hampshire Rhode_Island Vermont New_Jersey New_York Pennsylvania",
    "Midwest": "Illinois Indiana Michigan Ohio Wisconsin Iowa Kansas Minnesota Missouri Nebraska North_Dakota South_Dakota",
    "South": "Delaware District_of_Columbia Florida Georgia Maryland North_Carolina South_Carolina Virginia West_Virginia "
             "Alabama Kentucky Mississippi Tennessee Arkansas Louisiana Oklahoma Texas",
    "West": "Arizona Colorado Idaho Montana Nevada New_Mexico Utah Wyoming Alaska California Hawaii Oregon Washington",
}
to_region = {s.replace("_", " "): r for r, line in REGION.items() for s in line.split()}
states = sf[["state_id", "state_name"]].drop_duplicates().sort_values("state_id").rename(columns={"state_name": "state"})
states["region"] = states["state"].map(to_region)
assert len(states) == 51 and states["region"].notna().all()

MODEL.mkdir(parents=True, exist_ok=True)
fact.to_csv(MODEL / "fact_drug_year.csv", index=False)
state_fact.to_csv(MODEL / "fact_state_drug_year.csv", index=False)
drug[["drug_id", "drug", "brand", "generic", "diabetes_group"]].to_csv(MODEL / "dim_drug.csv", index=False)
states.to_csv(MODEL / "dim_state.csv", index=False)
pd.DataFrame({"year": list(YEARS)}).to_csv(MODEL / "dim_year.csv", index=False)

# ---------- Checks ----------
old = pd.read_csv(RAW / "cms_spending_by_drug_2016_2020.csv", encoding="latin-1")
old_2020 = old.loc[old["Mftr_Name"] == "Overall", "Tot_Spndng_2020"].sum()
nat_2024 = fact[fact["year"] == 2024].merge(drug, on="drug_id")
extract = pd.read_csv(RAW / "cms_state_file_2024_glp1_extract.csv")
extract = extract[(extract["Prscrbr_Geo_Lvl"] == "State") & (extract["Brnd_Name"] == "Ozempic") & extract["Prscrbr_Geo_Desc"].isin(states["state"])]
ozempic = drug.loc[drug["brand"] == "Ozempic", "drug_id"].iat[0]
checks = [
    ("Rows in the CMS file", len(raw), ""),
    ("Rows kept (Overall rows only)", len(nat), "One per drug"),
    ("2024 spend, Overall rows, $bn", round(nat["Tot_Spndng_2024"].sum() / 1e9, 2), "Correct total"),
    ("2024 spend if every row is added, $bn", round(raw["Tot_Spndng_2024"].sum() / 1e9, 2), "Exactly double. This is the trap"),
    ("2020 spend in this file, $bn", round(nat["Tot_Spndng_2020"].sum() / 1e9, 2), "Too low: the file lists only drugs still sold in 2024"),
    ("2020 spend in the CMS file published earlier, $bn", round(old_2020 / 1e9, 2), "Used as the true 2020 total"),
    ("Patient counts hidden by CMS", int(fact["patients"].isna().sum()), "10 patients or fewer. Left blank, not set to zero"),
    ("Ozempic 2024 claims, sum of 51 states", int(state_fact.query("year == 2024 and drug_id == @ozempic")["claims"].sum()), ""),
    ("Ozempic 2024 claims, same states in a second copy of the CMS file", int(extract["Tot_Clms"].sum()), "Must match the line above"),
    ("Ozempic 2024 claims, national file", int(nat_2024.loc[nat_2024["drug_id"] == ozempic, "claims"].sum()), "A little higher: also counts Puerto Rico, territories and unknown"),
]
OUT.mkdir(exist_ok=True)
pd.DataFrame(checks, columns=["check", "value", "what it means"]).to_csv(OUT / "01_data_checks.csv", index=False)

both = state_fact.groupby(["year", "drug_id"])["claims"].sum().rename("state_claims").reset_index().merge(fact, on=["year", "drug_id"])
by_year = both.groupby("year")[["state_claims", "claims"]].sum()
by_year["states_as_pct_of_national"] = (100 * by_year["state_claims"] / by_year["claims"]).round(2)
by_year.rename(columns={"claims": "national_claims"}).to_csv(OUT / "01_state_vs_national.csv")
print(pd.DataFrame(checks).to_string(index=False, header=False)); print(by_year)
print(drug["diabetes_group"].value_counts())
