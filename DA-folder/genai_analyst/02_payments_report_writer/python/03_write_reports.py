"""Step 3. The AI writes five sentences per state from ready facts. The checker reads each one.
Failed sentences go back once with the problem. If they fail again, a fixed sentence takes their place."""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
import ai
from checker import check
from facts import facts_for, open_data

ROOT = Path(__file__).resolve().parent.parent
SYSTEM = """You write a short quarterly report on digital payments for a busy manager in India.
You get facts in five groups. Write exactly one plain sentence for each group.
Rules:
- Copy every number exactly as it is written, with its unit. Never round, add, or work out a new number.
- Use every fact of the group. Say clearly whether things went up or down.
- Do not give reasons, opinions, or facts that are not in the group.
- Each sentence has a verb, ends with a full stop, and can be read alone.
The style, shown with invented numbers for another state:
"Kerala made 26.1 crore payments in January to March 2024, up 3.0% from the quarter before and up 41.2% from a year ago."
"The payments were worth ₹30,500 crore, up 35.1% from a year ago."
"The average payment fell from ₹1,220 a year ago to ₹1,168."
"Shops received 58.9% of all payments, up from 55.0% a year ago."
"Ernakulam had the most payments, with 18.3% of the total, and Wayanad grew fastest, up 52.0% in a year."
Answer only with JSON with the keys """


def fixed_sentence(name, f):
    """The safe text without AI."""
    if name == "s1_payments":
        return (f"{f['state']} made {f['number of payments']} payments in {f['period']}, {f['change from the quarter before']} "
                f"from the quarter before and {f['change from a year ago']} from a year ago.")
    if name == "s2_value":
        return f"The payments were worth {f['total value of the payments']}, {f['change from a year ago']} from a year ago."
    if name == "s3_average":
        return f"The average payment was {f['average payment now']}, {f['direction']} from {f['average payment a year ago']} a year ago."
    if name == "s4_types":
        return f"Payments to shops made up {f['share of payments made to shops']} of the total, {f['direction']} from {f['the same share a year ago']} a year ago."
    text = f"{f['district with the most payments']} had the most payments, with {f['''its share of the state's payments''']} of the total."
    if "its growth" in f:
        text += f" {f['district growing fastest in a year']} grew fastest in a year, {f['its growth']}."
    return text


def ask_for(groups, extra=""):
    shape = {"type": "object", "properties": {name: {"type": "string"} for name in groups}, "required": list(groups)}
    facts = {name: group["facts"] for name, group in groups.items()}
    return ai.ask(SYSTEM + ", ".join(groups) + ".", json.dumps(facts, ensure_ascii=False, indent=1) + extra, shape, 500)


def write_report(state, quarter, db_row_and_groups):
    row, groups = db_row_and_groups
    first = ask_for(groups)
    sentences, log = first["answer"] or {}, []
    problems = {name: check(sentences.get(name), group) for name, group in groups.items()}
    bad = {name: groups[name] for name, p in problems.items() if p}
    second = {}
    if bad:
        notes = "\n".join(f"- {name}: you wrote \"{sentences.get(name)}\". Problem: {'; '.join(problems[name])}." for name in bad)
        reply = ask_for(bad, "\n\nYour first try had problems. Write these sentences again and repair them:\n" + notes)
        second = reply["answer"] or {}
    for name, group in groups.items():
        entry = {"state": state, "quarter": quarter, "part": name, "first_try": sentences.get(name), "problems_first": "; ".join(problems[name])}
        if not problems[name]:
            entry |= {"source": "AI, first try", "final": sentences[name]}
        else:
            again = check(second.get(name), group)
            entry |= {"second_try": second.get(name), "problems_second": "; ".join(again)}
            entry |= {"source": "AI, second try", "final": second[name]} if not again else {"source": "fixed sentence", "final": fixed_sentence(name, group["facts"])}
        assert check(entry["final"], group) == [], (state, name, entry["final"], check(entry["final"], group))
        log.append(entry | {"seconds": first["seconds"]})
    return log


if __name__ == "__main__":
    quarter = sys.argv[1] if len(sys.argv) > 1 else "2026-Q3"
    db, _ = open_data()
    states = db.execute("SELECT DISTINCT state FROM state_quarter ORDER BY 1").df()["state"].tolist()
    ready = {state: facts_for(db, state, quarter) for state in states}
    with ThreadPoolExecutor(2) as pool:
        logs = list(pool.map(lambda s: write_report(s, quarter, ready[s]), states))
    result = pd.DataFrame([entry for log in logs for entry in log])
    result.to_csv(ROOT / "outputs/03_sentences.csv", index=False)
    print(result.groupby("part")["source"].value_counts().unstack(fill_value=0).to_string())
    print("sentences:", len(result), "| wrong at first try:", (result["problems_first"] != "").sum())
