"""Read out the test: first the exciting number, then the checks that decide if it can be believed."""
from pathlib import Path

import duckdb
import pandas as pd

from stats_tools import compare_rates, split_check

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"


def line(sessions, name):
    a, b = (sessions[sessions["test_group"] == g] for g in "ab")
    diff, low, high, p = compare_rates((a["clicks"] > 0).sum(), len(a), (b["clicks"] > 0).sum(), len(b))
    return {"sessions_used": name, "sessions_a": len(a), "sessions_b": len(b),
            "with_click_a_pct": 100 * (a["clicks"] > 0).mean(), "with_click_b_pct": 100 * (b["clicks"] > 0).mean(),
            "difference_points": 100 * diff, "low": 100 * low, "high": 100 * high,
            "p_value": "below 0.0001" if p < 0.0001 else f"{p:.4f}"}


def main():
    con = duckdb.connect(str(ROOT / "data" / "search.duckdb"), read_only=True)
    s = con.sql("SELECT * FROM sessions ORDER BY session_id").df()
    con.close()

    # 1. What a rushed analyst would report
    # 2. The same test, using only the kind of session that both groups contain
    pd.DataFrame([line(s, "All sessions"), line(s[s["events"] > 1], "Sessions with two or more events")]
                 ).round(2).to_csv(OUT / "05_test_result.csv", index=False)

    # 3. Can the groups be compared at all?
    a, b = s[s["test_group"] == "a"], s[s["test_group"] == "b"]
    checks = [
        ("Share of sessions in group a", len(a) / len(s), 0.5,
         f"p = {split_check(len(a), len(b)):.1e} if 50/50 was planned. The source does not say what was planned"),
        ("Sessions with only one event, group a", (a["events"] == 1).mean(), None,
         "Impossible in real life: some people search once and leave"),
        ("Sessions with only one event, group b", (b["events"] == 1).mean(), None, "Normal for a search page"),
        ("Searches per session, group a", a["searches"].mean(), None, "Among sessions with two or more events: "
         f"{a[a['events'] > 1]['searches'].mean():.2f}"),
        ("Searches per session, group b", b["searches"].mean(), None, "Among sessions with two or more events: "
         f"{b[b['events'] > 1]['searches'].mean():.2f}"),
        ("Searches with no result, group a", a["empty_searches"].sum() / a["searches"].sum(), None, ""),
        ("Searches with no result, group b", b["empty_searches"].sum() / b["searches"].sum(), None,
         "Nearly the same as a, so the search engine itself did not change much"),
    ]
    pd.DataFrame(checks, columns=["check", "result", "expected", "note"]).round(4).to_csv(
        OUT / "06_trust_checks.csv", index=False)


if __name__ == "__main__":
    main()
