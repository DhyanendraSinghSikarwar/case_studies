"""Step 4. Answers questions in plain English about the payments data.
The AI never writes SQL and never writes a number. It only fills in a small form. Fixed code turns the form into a query.
Usage: python python/04_ask_the_data.py          runs the 40 test questions
       python python/04_ask_the_data.py "Which 3 states had the most payments in Q3 2026?" """
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
import ai
from facts import count, open_data, rupees

ROOT = Path(__file__).resolve().parent.parent
db, _ = open_data()
STATES = db.execute("SELECT DISTINCT state FROM state_quarter ORDER BY 1").df()["state"].tolist()
QUARTERS = db.execute("SELECT DISTINCT quarter FROM state_quarter ORDER BY 1").df()["quarter"].tolist()

MEASURES = {  # word in the form: (SQL, how to write the result)
    "payments": ("SUM(payments)", count),
    "value": ("SUM(value_rupees)", rupees),
    "average_payment": ("SUM(value_rupees) / SUM(payments)", lambda n: f"₹{n:,.0f}"),
    "shop_share": ("100.0 * SUM(shop_payments) / SUM(payments)", lambda n: f"{n:.1f}%"),
    "registered_users": ("SUM(registered_users)", count),
}
# The model fills the form from top to bottom, in alphabetical order. So it first says what is asked, and decides last if the data has it.
SHAPE = {"type": "object", "required": ["asked", "how", "measure", "place", "quarter", "top", "unavailable"], "properties": {
    "asked": {"type": "string"},
    "how": {"type": "string", "enum": ["one_number", "change_in_a_year", "highest", "lowest"]},
    "measure": {"type": "string", "enum": list(MEASURES)},
    "place": {"type": "string", "enum": ["India", "all states", *STATES]},
    "quarter": {"type": "string", "enum": QUARTERS},
    "top": {"type": "integer"},
    "unavailable": {"type": "boolean"}}}
SYSTEM = f"""You turn a question about digital payments in India into a small form. A program then looks up the number.
The data has these five measures, for each of the 36 states and for India, for every quarter from {QUARTERS[0]} to {QUARTERS[-1]}:
- payments: how many payments were made (transactions)
- value: how much money was paid in total
- average_payment: money per payment, the usual size of one payment
- shop_share: which percentage of the payments went to shops and businesses
- registered_users: how many people had signed up
Fill in the form:
- asked: the question in a few plain English words
- how: one_number for a single value. change_in_a_year for growth or change against a year before. highest for the most, biggest or number one state. lowest for the fewest, smallest or last state
- place: one state, or India for the whole country, or all states when states are ranked
- quarter: Q1 is January to March, Q2 is April to June, Q3 is July to September, Q4 is October to December. Use {QUARTERS[-1]} when no time is given, and for now, latest or last year's growth
- top: how many states to list when ranking, otherwise 1
- unavailable: true if the question needs something that is not in the five measures: reasons (why), forecasts, failed payments, other companies, cities, age groups, or years before 2018. Otherwise false
Examples:
"Which 2 states had the lowest value in Q1 2022?" -> {{"asked": "lowest 2 states by value, Q1 2022", "how": "lowest", "measure": "value", "place": "all states", "quarter": "2022-Q1", "top": 2, "unavailable": false}}
"How many payments in Goa?" -> {{"asked": "number of payments in Goa, latest quarter", "how": "one_number", "measure": "payments", "place": "Goa", "quarter": "{QUARTERS[-1]}", "top": 1, "unavailable": false}}
"Why do people in Goa pay by phone?" -> {{"asked": "reasons for paying by phone in Goa", "how": "one_number", "measure": "payments", "place": "Goa", "quarter": "{QUARTERS[-1]}", "top": 1, "unavailable": true}}
Answer only with JSON in this shape."""


def run_form(form):
    """Fixed code: checks the form, builds the query, writes the answer."""
    if not form or form["unavailable"]:
        return "I can't answer that from this data."
    sql, write = MEASURES[form["measure"]]
    quarter, name = form["quarter"], form["measure"].replace("_", " ")
    if form["how"] in ("highest", "lowest"):
        order = "DESC" if form["how"] == "highest" else "ASC"
        top = min(max(form["top"], 1), 10)
        rows = db.cursor().execute(f"SELECT state, {sql} AS n FROM state_quarter WHERE quarter = ? GROUP BY state ORDER BY n {order}, state LIMIT {top}", [quarter]).fetchall()
        return f"{name}, {form['how']}, {quarter}: " + "; ".join(f"{state} {write(n)}" for state, n in rows)
    where, values = ("quarter = ?", [quarter]) if form["place"] in ("India", "all states") else ("quarter = ? AND state = ?", [quarter, form["place"]])
    place = "India" if form["place"] == "all states" else form["place"]
    now = db.cursor().execute(f"SELECT {sql} FROM state_quarter WHERE {where}", values).fetchone()[0]
    if form["how"] == "one_number":
        return f"{name}, {place}, {quarter}: {write(now)}"
    before_quarter = f"{int(quarter[:4]) - 1}{quarter[4:]}"
    if before_quarter not in QUARTERS:
        return "I can't answer that from this data."
    before = db.cursor().execute(f"SELECT {sql} FROM state_quarter WHERE {where}", [before_quarter, *values[1:]]).fetchone()[0]
    if form["measure"] == "shop_share":
        return f"{name}, {place}, {quarter}: {now - before:+.1f} points in a year"
    return f"{name}, {place}, {quarter}: {100 * (now / before - 1):+.1f}% in a year"


def ask(question):
    reply = ai.ask(SYSTEM, f"Question: {question}", SHAPE, 150)
    return reply["answer"], run_form(reply["answer"]), reply["seconds"]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "practice":
        print(ask(sys.argv[1])[1])
        sys.exit()
    tests = pd.read_csv(ROOT / "tests/questions.csv", keep_default_na=False)
    if sys.argv[1:] == ["practice"]:
        tests = tests[tests["part"] == "practice"].reset_index(drop=True)
    tests["top"] = tests["top"].astype(int)
    tests["unavailable"] = tests["can_answer"] == "no"
    tests["right_answer"] = [run_form(form) for form in tests[SHAPE["required"][1:]].to_dict("records")]
    with ThreadPoolExecutor(2) as pool:
        replies = list(pool.map(ask, tests["question"]))
    tests["ai_form"] = [str(form) for form, _, _ in replies]
    tests["ai_answer"] = [answer for _, answer, _ in replies]
    tests["seconds"] = [seconds for _, _, seconds in replies]
    tests["right"] = tests["ai_answer"] == tests["right_answer"]
    tests.to_csv(ROOT / "outputs/04_questions_answered.csv", index=False)
    print(tests.groupby("part")["right"].agg(["size", "sum"]).to_string())
    print(tests.loc[~tests["right"], ["question", "right_answer", "ai_answer"]].to_string())
