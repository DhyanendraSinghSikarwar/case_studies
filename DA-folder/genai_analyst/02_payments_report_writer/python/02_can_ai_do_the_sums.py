"""Step 2, a test. Give the AI model raw numbers and ask it to work out the changes itself.
Every answer is compared with the SQL result. This decides who does the arithmetic in the report."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
import ai
from facts import open_data

ROOT = Path(__file__).resolve().parent.parent
QUARTER = "2026-Q3"
ASKED = {  # name in the answer: (column with the true value, allowed difference)
    "average_payment_rupees": ("average_payment", 1),
    "payments_change_from_last_quarter_percent": ("payments_change_quarter", 0.1),
    "payments_change_from_last_year_percent": ("payments_change_year", 0.1),
    "shop_share_percent": ("shop_share", 0.1),
    "value_change_from_last_year_percent": ("value_change_year", 0.1),
}
SHAPE = {"type": "object", "properties": {k: {"type": "number"} for k in ASKED}, "required": list(ASKED)}
SYSTEM = """You are a careful data analyst. Work out these numbers from the table:
- average_payment_rupees = value_rupees of this quarter / payments of this quarter
- payments_change_from_last_quarter_percent = 100 * (payments of this quarter / payments of last quarter - 1)
- payments_change_from_last_year_percent = 100 * (payments of this quarter / payments of last year - 1)
- shop_share_percent = 100 * shop_payments of this quarter / payments of this quarter
- value_change_from_last_year_percent = 100 * (value_rupees of this quarter / value_rupees of last year - 1)
Use a minus sign when something went down. Give percentages with one decimal. Answer only with JSON with these five keys."""

db, _ = open_data()
raw = db.execute("SELECT * FROM state_quarter WHERE quarter IN ('2025-Q3', '2026-Q2', '2026-Q3') ORDER BY state, quarter").df()
truth = db.execute("SELECT * FROM state_facts WHERE quarter = ?", [QUARTER]).df().set_index("state")


def one_state(state):
    table = raw[raw["state"] == state][["quarter", "payments", "value_rupees", "shop_payments"]].to_csv(index=False)
    return state, ai.ask(SYSTEM, f"State: {state}\nThis quarter: 2026-Q3. Last quarter: 2026-Q2. Last year: 2025-Q3.\n{table}", SHAPE, 200)


with ThreadPoolExecutor(2) as pool:
    replies = list(pool.map(one_state, truth.index))

rows = []
for state, reply in replies:
    for name, (column, allowed) in ASKED.items():
        said, true = (reply["answer"] or {}).get(name), float(truth.loc[state, column])
        rows.append({"state": state, "number": name, "ai_said": said, "true_value": round(true, 2),
                     "right": said is not None and abs(said - true) <= allowed + 0.05,
                     "wrong_direction": said is not None and "change" in name and abs(true) > 0.05 and said * true < 0})
result = pd.DataFrame(rows)
result.to_csv(ROOT / "outputs/02_ai_sums.csv", index=False)
summary = result.groupby("number").agg(asked=("right", "size"), right=("right", "sum"), wrong_direction=("wrong_direction", "sum"))
summary.loc["all"] = summary.sum()
summary.to_csv(ROOT / "outputs/02_ai_sums_summary.csv")
print(summary.to_string())
