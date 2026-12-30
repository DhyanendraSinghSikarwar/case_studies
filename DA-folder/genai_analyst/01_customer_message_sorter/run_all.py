"""Runs the whole project. Without a model it uses the saved AI answers.
pip install -r requirements.txt     then: python run_all.py"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for step in (["python/01_prepare.py"], ["python/02_hide_private_data.py"], ["python/prompts.py"], ["python/03_sort_with_ai.py", "practice"],
             ["python/03_sort_with_ai.py", "final", "2"], ["python/04_compare.py"], ["python/05_excel_report.py"], ["python/06_names_with_ai.py"]):
    print("\n==", " ".join(step), flush=True)
    subprocess.run([sys.executable, *step], cwd=ROOT, check=True)
subprocess.run([sys.executable, "-m", "pytest", "-q", "tests"], cwd=ROOT, check=True)
