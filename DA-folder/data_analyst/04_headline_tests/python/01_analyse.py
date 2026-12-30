"""STEP 4. Which tests show a real difference, and did the editors pick real winners?

The rules were set on the small exploratory file. The large confirmatory file gives the answer.
"""
from pathlib import Path
import pandas as pd
from scipy import stats
from stats_tools import any_difference, compare_two, correct_for_many, smallest_visible_lift

ROOT = Path(__file__).resolve().parents[1]
OUT, MODEL = ROOT / "outputs", ROOT / "powerbi" / "data"
MODEL.mkdir(parents=True, exist_ok=True)

# ---------- 1. Were people split evenly? A fair test shows every headline to about the same number of people ----------
allt = pd.read_csv(OUT / "02_all_tests_split.csv")
allt = allt[allt["versions"] > 1]
allt["uneven"] = stats.chi2.sf(allt["split_chi_square"], allt["versions"] - 1) < 0.001
split = allt.groupby(["part", "faulty_period"])["uneven"].agg(tests="size", uneven_pct=lambda s: round(100 * s.mean(), 1)).reset_index()
split.to_csv(OUT / "04_split_check.csv", index=False)

rows = pd.read_csv(OUT / "03_headline_click_rates.csv")
rows["split_p"] = stats.chi2.sf(rows["split_chi_square"], rows["versions"] - 1)
uneven_left = rows.loc[rows["split_p"] < 0.001].groupby("part")["test_id"].nunique()
rows = rows[rows["split_p"] >= 0.001]


def analyse(d):
    """All results for one file."""
    d = d.copy()
    g = d.groupby("test_id")
    tests = g.agg(test_date=("test_date", "first"), versions=("headline", "size"), people=("impressions", "sum"), clicks=("clicks", "sum"),
                  picks=("editors_pick", "sum"))
    tests["p_value"] = g[["clicks", "impressions"]].apply(lambda t: any_difference(t["clicks"].to_numpy(), t["impressions"].to_numpy()))
    tests["real_difference"] = correct_for_many(tests["p_value"])

    # Editors' pick against all the other headlines of the same test, added together.
    one = d[d["test_id"].isin(tests.index[tests["picks"] == 1])]
    pick = one[one["editors_pick"] == 1].set_index("test_id")
    rest = one[one["editors_pick"] == 0].groupby("test_id")[["clicks", "impressions"]].sum().reindex(pick.index)
    result = compare_two(pick["clicks"], pick["impressions"], rest["clicks"], rest["impressions"])
    real = correct_for_many(result["p_value"])
    result["verdict"] = "2. Cannot tell"
    result.loc[real & (result["diff"] > 0), "verdict"] = "1. Clearly better"
    result.loc[real & (result["diff"] < 0), "verdict"] = "3. Clearly worse"
    result["headline"], result["pick_rate"], result["rest_rate"] = pick["headline"], pick["clicks"] / pick["impressions"], rest["clicks"] / rest["impressions"]
    result["rank_in_test"] = pick["rank_in_test"]
    result = result.join(tests[["test_date", "versions", "people", "real_difference"]])

    # Editors' pick against the best of the others.
    second = one[one["editors_pick"] == 0].sort_values("click_rate_pct", ascending=False).groupby("test_id").first().reindex(pick.index)
    close = compare_two(pick["clicks"], pick["impressions"], second["clicks"], second["impressions"])
    close_real = correct_for_many(close["p_value"]) & (close["diff"] > 0)

    n = len(tests); share = lambda x: round(100 * float(x), 1)
    rate = d["clicks"].sum() / d["impressions"].sum()
    top = result["rank_in_test"] == 1
    summary = {
        "Fair headline tests": n,
        "Click rate, all headlines, %": round(100 * rate, 2),
        "Usual number of people per headline": int(d["impressions"].median()),
        "Tests that look different at 5%, no correction": int((tests["p_value"] < 0.05).sum()),
        "Tests expected to look different by luck alone": round(0.05 * n),
        "Tests with a real difference after correction": int(tests["real_difference"].sum()),
        "Tests with a real difference after correction, %": share(tests["real_difference"].mean()),
        "Tests where editors chose one headline": len(result),
        "Pick had the highest click rate, %": share(top.mean()),
        "Same, if editors had picked blindly, %": share((1 / result["versions"]).mean()),
        "Pick had the highest click rate, tests with a real difference, %": share(top[result["real_difference"]].mean()),
        "Pick had the highest click rate, other tests, %": share(top[~result["real_difference"]].mean()),
        "Pick clearly better than the other headlines, %": share((result["verdict"] == "1. Clearly better").mean()),
        "Cannot tell, %": share((result["verdict"] == "2. Cannot tell").mean()),
        "Pick clearly worse than the other headlines, %": share((result["verdict"] == "3. Clearly worse").mean()),
        "Pick clearly better than the runner-up, %": share(close_real.mean()),
        "Smallest rise in clicks a test this size can see, %": round(100 * smallest_visible_lift(rate, d["impressions"].median())),
    }
    return tests.reset_index(), result.reset_index(), summary


summaries = {}
for part in ("exploratory", "confirmatory"):
    tests, picks, summaries[part] = analyse(rows[rows["part"] == part])
    summaries[part]["Uneven tests removed outside the faulty period"] = int(uneven_left.get(part, 0))
summary = pd.DataFrame(summaries); summary.index.name = "result"
summary.to_csv(OUT / "05_summary.csv")
print(split.to_string(index=False)); print(summary.to_string())

# ---------- Files for Power BI (confirmatory file only) ----------
tests["test_no"] = range(1, len(tests) + 1)
no = tests.set_index("test_id")["test_no"]
tests["result"] = tests["real_difference"].map({True: "Real difference", False: "Cannot tell"})
tests["editors_chose"] = tests["picks"].map(lambda x: "Yes" if x == 1 else "No")
tests[["test_no", "test_date", "versions", "people", "clicks", "p_value", "result", "editors_chose"]].round({"p_value": 6}).to_csv(MODEL / "dim_test.csv", index=False)
picks["test_no"] = picks["test_id"].map(no)
for c in ("diff", "low", "high", "pick_rate", "rest_rate"): picks[c] = picks[c].round(6)
picks["was_top"] = (picks["rank_in_test"] == 1).astype(int)
picks[["test_no", "headline", "verdict", "rank_in_test", "was_top", "pick_rate", "rest_rate", "diff", "low", "high"]].to_csv(MODEL / "fact_pick.csv", index=False)
h = rows[rows["part"] == "confirmatory"]
h.assign(test_no=h["test_id"].map(no))[["test_no", "headline", "impressions", "clicks", "rank_in_test", "editors_pick"]].to_csv(MODEL / "fact_headline.csv", index=False)
days = pd.date_range("2013-01-01", "2015-12-31")
pd.DataFrame({"date": days.strftime("%Y-%m-%d"), "year": days.year, "month": days.strftime("%b %Y"), "month_no": days.year * 100 + days.month}).to_csv(MODEL / "dim_date.csv", index=False)
