"""Runs the whole project: load, check, clean, build visits, answer the questions, draw the charts.

First time:  pip install duckdb pandas scipy matplotlib
             python get_data.py
Then:        python run_all.py      (about 20 seconds)
"""
import subprocess
import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "outputs"


def find_source():
    """Use the downloaded copy, or the Kaggle file if that is the one you have."""
    parquet, csv = RAW / "events.parquet", RAW / "events.csv"
    if parquet.exists():
        return f"SELECT * FROM read_parquet('{parquet.as_posix()}')"
    if csv.exists():
        return f"SELECT * FROM read_csv('{csv.as_posix()}', all_varchar = true)"
    sys.exit("No data yet. Run: python get_data.py")


def main():
    OUT.mkdir(exist_ok=True)
    con = duckdb.connect(str(ROOT / "data" / "shop.duckdb"))
    con.execute(f"CREATE OR REPLACE VIEW source_file AS {find_source()}")
    for file in sorted((ROOT / "sql").glob("*.sql")):
        print("Running", file.name)
        con.execute(file.read_text(encoding="utf-8"))
    # Save every answer table as a CSV, so anyone can read the results without running anything
    tables = [t for (t,) in con.execute("SHOW TABLES").fetchall() if t.startswith("q")]
    for table in tables:
        con.execute(f"COPY {table} TO '{(OUT / (table + '.csv')).as_posix()}' (HEADER)")
    con.execute("DROP VIEW source_file")
    con.close()
    for script in ["python/rates_and_test_plan.py", "python/charts.py", "python/power_bi_files.py"]:
        print("Running", script)
        subprocess.run([sys.executable, script], cwd=ROOT, check=True)
    print("Done. See the outputs folder.")


if __name__ == "__main__":
    main()
