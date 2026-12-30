"""STEP 1. Check every monthly file BEFORE it goes into the report. Run it each time a new month arrives."""
from pathlib import Path
import sys
import pandas as pd
from checks import check_file

ROOT = Path(__file__).resolve().parents[1]
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "raw" / "monthly"
files = sorted(folder.glob("*.csv"), key=lambda f: pd.to_datetime(f.stem, format="%b %Y"))
report = pd.DataFrame([check_file(pd.read_csv(f, dtype=str), f.stem) for f in files])

months = pd.to_datetime(report["file"], format="%b %Y")
missing_months = pd.date_range(months.min(), months.max(), freq="MS").difference(months)
# A sudden jump in rows is how the repeated rows of Aug 2025 were first noticed.
report["rows_vs_usual_pct"] = (100 * (report["rows"] / report["rows"].rolling(3, center=True, min_periods=1).median() - 1)).round(1)
if len(sys.argv) == 1:
    (ROOT / "outputs").mkdir(exist_ok=True)
    report.to_csv(ROOT / "outputs" / "01_file_checks.csv", index=False)

print(f"{len(report)} files, {report['rows'].sum():,} rows")
print("Months missing in between:", ", ".join(missing_months.strftime("%b %Y")) or "none")
print("Files with repeated rows:", report.loc[report["repeated_rows"] > 0, ["file", "repeated_rows"]].to_dict("records"))
bad = report[report["problem"] != ""]
print("Files that cannot be used:", "none" if bad.empty else "\n" + bad[["file", "problem"]].to_string(index=False))
sys.exit(0 if bad.empty and missing_months.empty else 1)
