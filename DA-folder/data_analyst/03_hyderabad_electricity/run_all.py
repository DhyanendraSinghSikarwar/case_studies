"""Runs the project in order: check the files, build the small tables, build the Excel report.

First: pip install pandas openpyxl pytest
Then:  python run_all.py      (it unpacks the data first. About 20 seconds)
"""
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def unzip_data(archive, folder, first_file):
    """The big raw files are kept zipped. Unpack them once."""
    if not (ROOT / folder / first_file).exists():
        with zipfile.ZipFile(ROOT / folder / archive) as z:
            z.extractall(ROOT / folder)


unzip_data("monthly.zip", "data/raw", "monthly/Jun 2021.csv")
for step in ["python/01_check_files.py", "python/02_build_summary.py", "python/03_make_workbook.py"]:
    print("\nRunning", step)
    subprocess.run([sys.executable, step], cwd=ROOT, check=True)
print("\nDone. Open excel/unbilled_homes_report.xlsx. Excel works out the formulas when it opens.")
