"""Runs the whole project in order: clean in Python, analyse in SQL, check in Excel.

Before the first run: create an empty PostgreSQL database called drugs and set the connection, for example in PowerShell:
  $env:PGUSER="postgres"; $env:PGDATABASE="drugs"; $env:PGPASSWORD="your own password"
Then: pip install pandas openpyxl   and   python run_all.py
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
steps = [
    [sys.executable, "python/01_prepare_data.py"],
    ["psql", "-q", "-v", "ON_ERROR_STOP=1", "-f", "sql/01_load_star_schema.sql"],
    ["psql", "-q", "-v", "ON_ERROR_STOP=1", "-f", "sql/02_analysis.sql"],
    [sys.executable, "python/02_make_excel_check.py"],
]
for step in steps:
    print("Running", step[-1])
    subprocess.run(step, cwd=ROOT, check=True)
print("Done. See the outputs and excel folders. Excel works out its formulas when you open the file.")
