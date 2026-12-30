"""Step 1. SQL works out every number. This file turns each number into the exact words that may stand in the report."""
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent


def open_data():
    db = duckdb.connect()
    for table in ("state_quarter", "district_quarter"):
        db.execute(f"CREATE TABLE {table} AS SELECT * FROM read_csv_auto('{(ROOT / 'data/raw' / table).as_posix()}.csv')")
    checks = db.execute((ROOT / "sql/01_checks.sql").read_text()).df()
    if not (checks["result"] == "ok").all():
        raise SystemExit("Stop: the data failed a check.\n" + checks.to_string(index=False))
    db.execute((ROOT / "sql/02_state_facts.sql").read_text())
    return db, checks


def count(n):
    """Indian units: 1 lakh = 100,000 and 1 crore = 10,000,000."""
    return f"{n / 1e7:,.1f} crore" if n >= 1e7 else f"{n / 1e5:,.1f} lakh"


def rupees(n):
    return f"₹{n / 1e12:,.2f} lakh crore" if n >= 1e12 else f"₹{n / 1e7:,.0f} crore"


def change(p):
    return f"{abs(p):.1f}%"


def word(p):
    return "up" if p >= 0.05 else "down" if p <= -0.05 else "flat"


def quarter_name(q):
    year, number = q.split("-Q")
    return ["January to March", "April to June", "July to September", "October to December"][int(number) - 1] + f" {year}"


def facts_for(db, state, quarter):
    """The facts of one report, in five groups. Each group becomes one sentence.
    must: text that has to appear.  moves: which number goes with which direction (None = the whole sentence).
    belongs: which number belongs to which place.  compared_with: the period of a change.  old: the number of a year ago."""
    r = db.execute("SELECT * FROM state_facts JOIN district_facts USING (state, quarter) WHERE state = ? AND quarter = ?", [state, quarter]).df().iloc[0]
    groups = {
        "s1_payments": {
            "facts": {"state": state, "period": quarter_name(quarter), "number of payments": count(r.payments),
                      "change from the quarter before": f"{word(r.payments_change_quarter)} {change(r.payments_change_quarter)}",
                      "change from a year ago": f"{word(r.payments_change_year)} {change(r.payments_change_year)}"},
            "must": [state, quarter_name(quarter), count(r.payments), change(r.payments_change_quarter), change(r.payments_change_year)],
            "moves": [(change(r.payments_change_quarter), word(r.payments_change_quarter)), (change(r.payments_change_year), word(r.payments_change_year))],
            "compared_with": [(change(r.payments_change_quarter), "quarter"), (change(r.payments_change_year), "year")]},
        "s2_value": {
            "facts": {"total value of the payments": rupees(r.value_rupees),
                      "change from a year ago": f"{word(r.value_change_year)} {change(r.value_change_year)}"},
            "must": [rupees(r.value_rupees), change(r.value_change_year)], "moves": [(change(r.value_change_year), word(r.value_change_year))]},
        "s3_average": {
            "facts": {"average payment now": f"₹{r.average_payment:,.0f}", "average payment a year ago": f"₹{r.average_payment_last_year:,.0f}",
                      "direction": word(100 * (round(r.average_payment) / round(r.average_payment_last_year) - 1))},
            "must": [f"₹{r.average_payment:,.0f}", f"₹{r.average_payment_last_year:,.0f}"], "old": f"₹{r.average_payment_last_year:,.0f}",
            "moves": [(None, word(100 * (round(r.average_payment) / round(r.average_payment_last_year) - 1)))]},
        "s4_types": {
            "facts": {"share of payments made to shops": f"{r.shop_share:.1f}%", "the same share a year ago": f"{r.shop_share_last_year:.1f}%",
                      "direction": word(round(r.shop_share, 1) - round(r.shop_share_last_year, 1))},
            "must": [f"{r.shop_share:.1f}%", f"{r.shop_share_last_year:.1f}%"], "old": f"{r.shop_share_last_year:.1f}%",
            "moves": [(None, word(round(r.shop_share, 1) - round(r.shop_share_last_year, 1)))]},
        "s5_places": {
            "facts": {"district with the most payments": r.biggest_district, "its share of the state's payments": f"{r.biggest_share:.1f}%"},
            "must": [r.biggest_district, f"{r.biggest_share:.1f}%"], "belongs": [(f"{r.biggest_share:.1f}%", r.biggest_district)]},
    }
    if r.districts > 1 and not r.districts_changed:
        groups["s5_places"]["facts"] |= {"district growing fastest in a year": r.fastest_district, "its growth": f"up {change(r.fastest_growth)}"}
        groups["s5_places"]["belongs"].append((change(r.fastest_growth), r.fastest_district))
        groups["s5_places"]["moves"] = [(change(r.fastest_growth), "up")]
        groups["s5_places"]["must"] += [r.fastest_district, change(r.fastest_growth)]
    return r, groups


if __name__ == "__main__":
    db, checks = open_data()
    (ROOT / "outputs").mkdir(exist_ok=True)
    print(checks.to_string(index=False))
    checks.to_csv(ROOT / "outputs/01_data_checks.csv", index=False)
    db.execute(f"COPY (SELECT * FROM state_facts JOIN district_facts USING (state, quarter) ORDER BY state, quarter) TO '{(ROOT / 'outputs/01_state_facts.csv').as_posix()}'")
    import json
    print(json.dumps(facts_for(db, "Telangana", "2026-Q3")[1], ensure_ascii=False, indent=1))
