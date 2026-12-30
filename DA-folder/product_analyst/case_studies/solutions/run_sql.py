"""Runs a worked SQL answer and prints every result.
From the case_studies folder:  python solutions/run_sql.py case_2_orders_fell
"""
import os
import sys
from pathlib import Path

import duckdb

HERE = Path(__file__).resolve().parent
os.chdir(HERE.parent)
con = duckdb.connect()
for part in (HERE / f"{sys.argv[1]}.sql").read_text(encoding="utf-8").split(";"):
    lines = [x for x in part.splitlines() if x.strip()]
    if not [x for x in lines if not x.startswith("--")]:
        continue
    print("\n".join(x for x in lines if x.startswith("--")))
    result = con.execute(part)
    if "CREATE" not in part:
        print(result.df().to_string(index=False), "\n")
