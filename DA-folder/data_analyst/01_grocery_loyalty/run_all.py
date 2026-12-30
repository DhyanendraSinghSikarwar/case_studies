"""Runs the whole project in order: SQL steps 1 to 9, then the coupon check in Python.

Before the first run:
  1. Install PostgreSQL and create an empty database called grocery (pgAdmin: Databases > Create).
  2. Set the connection, for example in Windows PowerShell:
       $env:PGUSER="postgres"; $env:PGDATABASE="grocery"; $env:PGPASSWORD="your own password"
  3. python run_all.py
It uses psql, which is installed with PostgreSQL. If psql is not found, add its bin folder to PATH.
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


unzip_data("transactions.zip", "data/raw", "transactions.csv")
(ROOT / "outputs").mkdir(exist_ok=True)
(ROOT / "powerbi" / "data").mkdir(parents=True, exist_ok=True)

for script in sorted((ROOT / "sql").glob("*.sql")):
    print("Running", script.name)
    subprocess.run(["psql", "-q", "-v", "ON_ERROR_STOP=1", "-f", str(script.relative_to(ROOT))], cwd=ROOT, check=True)

print("Running coupon_uncertainty.py")
subprocess.run([sys.executable, "python/coupon_uncertainty.py"], cwd=ROOT, check=True)
print("Done. See the outputs folder.")
