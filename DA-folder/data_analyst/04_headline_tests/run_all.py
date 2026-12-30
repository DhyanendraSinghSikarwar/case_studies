"""Runs the whole project in order: load and filter in SQL, then the statistics in Python.

Before the first run: create an empty PostgreSQL database called headlines and set the connection, for example in PowerShell:
  $env:PGUSER="postgres"; $env:PGDATABASE="headlines"; $env:PGPASSWORD="your own password"
Then: pip install pandas scipy statsmodels pytest   and   python run_all.py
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


unzip_data("upworthy_files.zip", "data/raw", "upworthy_confirmatory.csv")
(ROOT / "outputs").mkdir(exist_ok=True)
steps = [
    ["psql", "-q", "-v", "ON_ERROR_STOP=1", "-f", "sql/01_load.sql"],
    ["psql", "-q", "-v", "ON_ERROR_STOP=1", "-f", "sql/02_choose_fair_tests.sql"],
    [sys.executable, "python/01_analyse.py"],
]
for step in steps:
    print("Running", step[-1])
    subprocess.run(step, cwd=ROOT, check=True)
print("Done. See the outputs folder.")
