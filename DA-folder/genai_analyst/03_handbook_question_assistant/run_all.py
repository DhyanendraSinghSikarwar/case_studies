"""Runs the whole project. Without a model it uses the saved AI answers.
pip install -r requirements.txt     then: python run_all.py"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for step in ("python/pieces.py", "python/03_test_search.py", "python/04_answer.py", "python/05_score.py", "python/06_trap_test.py"):
    print("\n==", step, flush=True)
    subprocess.run([sys.executable, step], cwd=ROOT, check=True)
subprocess.run([sys.executable, "-m", "pytest", "-q", "tests"], cwd=ROOT, check=True)
