"""Runs the whole project: load, check, build sessions, read out the test, test the method, plan the next test.

First time:  pip install -r requirements.txt
             python get_data.py
Then:        python run_all.py      (about 20 seconds)
Tests:       python -m pytest
"""
import os
import subprocess
import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"


def main():
    os.chdir(ROOT)                      # the SQL files use paths from the project folder
    if not (ROOT / "data" / "raw" / "events_log.csv.gz").exists():
        sys.exit("No data yet. Run: python get_data.py")
    OUT.mkdir(exist_ok=True)
    con = duckdb.connect(str(ROOT / "data" / "search.duckdb"))
    for file in sorted((ROOT / "sql").glob("*.sql")):
        print("Running", file.name)
        con.execute(file.read_text(encoding="utf-8"))
    for table, name in [("quality_checks", "02_quality_checks"), ("q04a_daily", "04a_daily"),
                        ("q04b_first_click", "04b_first_click")]:
        con.execute(f"COPY {table} TO '{(OUT / (name + '.csv')).as_posix()}' (HEADER)")
    con.close()
    for script in sorted((ROOT / "python").glob("0*.py")):
        print("Running", script.name)
        subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)
    print("Done. See the outputs folder.")


if __name__ == "__main__":
    main()
