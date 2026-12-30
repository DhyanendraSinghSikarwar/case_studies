"""Runs the whole project. Without a model it uses the saved AI answers.
pip install -r requirements.txt     then: python run_all.py            (add a quarter for another report: python run_all.py 2026-Q2, needs Ollama)"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
quarter = sys.argv[1:2]
steps = [["python/facts.py"], ["python/02_can_ai_do_the_sums.py"], ["python/03_write_reports.py", *quarter], ["python/06_test_the_checker.py"], ["python/04_ask_the_data.py"], ["python/05_make_pages.py", *quarter]]
if quarter:                      # a new quarter: only the report, not the tests
    steps = [s for s in steps if not any(n in s[0] for n in ("02_", "04_", "06_"))]
for step in steps:
    print("\n==", " ".join(step), flush=True)
    subprocess.run([sys.executable, *step], cwd=ROOT, check=True)
subprocess.run([sys.executable, "-m", "pytest", "-q", "tests"], cwd=ROOT, check=True)
