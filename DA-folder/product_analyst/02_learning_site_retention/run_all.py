"""Runs the whole project: load, check, build cohorts, test the first week idea, make the Excel file and charts.

First time:  pip install -r requirements.txt
Then:        python run_all.py      (about a minute, the click file has 10.7 million rows)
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
    OUT.mkdir(exist_ok=True)
    con = duckdb.connect(str(ROOT / "data" / "learning.duckdb"))
    for file in sorted((ROOT / "sql").glob("*.sql")):
        print("Running", file.name)
        con.execute(file.read_text(encoding="utf-8"))
    for (table,) in con.execute("SHOW TABLES").fetchall():
        if table.startswith("q"):
            con.execute(f"COPY {table} TO '{(OUT / (table + '.csv')).as_posix()}' (HEADER)")
    con.close()
    for script in ["python/first_week_test.py", "python/make_excel.py", "python/charts.py",
                   "mixpanel_amplitude/make_events.py", "mixpanel_amplitude/expected_numbers.py"]:
        print("Running", script)
        subprocess.run([sys.executable, script], cwd=ROOT, check=True)
    print("Done. See the outputs and excel folders.")


if __name__ == "__main__":
    main()
