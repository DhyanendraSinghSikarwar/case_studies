"""The checks that every monthly file must pass. Kept in one place so that they can be tested."""
import pandas as pd

COLUMNS = ["circle", "division", "subdivision", "section", "area", "catdesc", "catcode",
           "totservices", "billdservices", "units", "load"]
NUMBERS = ["totservices", "billdservices", "units", "load"]


def check_file(df, name):
    """Return one dictionary of findings for a monthly file. 'problem' is empty when the file can be used."""
    df = df.rename(columns=lambda c: c.strip().lower())
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        return {"file": name, "rows": len(df), "problem": "Missing columns: " + ", ".join(missing)}
    num = df[NUMBERS].apply(pd.to_numeric, errors="coerce")
    text_in_numbers = int((num.isna() & df[NUMBERS].notna()).sum().sum())
    repeated = int(df.duplicated(COLUMNS).sum())
    billed_blank = num["billdservices"].isna()
    problems = []
    if text_in_numbers:
        problems.append(f"{text_in_numbers} number cells hold text")
    if num["totservices"].isna().any():
        problems.append("blank total connections")
    if (num["billdservices"] > num["totservices"]).any():
        problems.append("more billed than total connections")
    if (billed_blank & (num["units"].fillna(0) != 0)).any():
        problems.append("billed count is blank although units were sold")
    return {
        "file": name, "rows": len(df), "repeated_rows": repeated,
        "blank_billed_count": int(billed_blank.sum()),
        "negative_units": int((num["units"] < 0).sum()),
        "connections": int(num["totservices"].sum()),
        "problem": "; ".join(problems),
    }


def clean(df):
    """Apply the cleaning decisions: drop repeated rows, blank billed count = 0 billed, tidy names."""
    df = df.rename(columns=lambda c: c.strip().lower())[COLUMNS].drop_duplicates().copy()
    for c in ["circle", "division", "subdivision", "section", "area"]:
        df[c] = df[c].fillna("NOT GIVEN").str.strip().replace("", "NOT GIVEN")
    for c in NUMBERS:
        df[c] = pd.to_numeric(df[c])
    df["billdservices"] = df["billdservices"].fillna(0)
    df["unbilled"] = df["totservices"] - df["billdservices"]
    return df
