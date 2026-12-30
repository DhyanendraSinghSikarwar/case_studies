# Did the editors pick real winners?

**Want every detail?** [FULL_PROJECT_EXPLAINED.md](FULL_PROJECT_EXPLAINED.md) explains the data, each step, each decision and each number.

A personal A/B testing project on 8,227 real headline tests from the news site Upworthy. Tools: PostgreSQL, Python, Power BI.

## What I found

| Question | Answer |
|---|---|
| Do headlines matter? | Yes. In **45.9%** of fair tests the headlines really differ in clicks, after correcting for testing thousands at once. |
| Did editors pick the headline with the most clicks? | **74.9%** of the time. A blind guess would manage 25.6%. |
| Was the pick a proven winner? | Often not. The pick was clearly better than the others in **35.6%** of tests. In 64.1% nobody can tell. It was clearly worse in only 0.3%. |
| Why can't they tell? | The tests were too small. With about 3,100 people per headline, only a rise in clicks of about **66%** or more shows up reliably. |

![Dashboard preview](powerbi/dashboard_preview.png)

*The picture is a preview drawn in Python. The Power BI file is in `powerbi`.*

## The data

- Upworthy Research Archive (CC BY 4.0), by J. Nathan Matias, Kevin Munger, Marianne Aubin Le Quere and Charles Ebersole. 32,487 tests were released. I use two of its files: exploratory (4,873 tests) and confirmatory (22,743 tests).
- I read them from a copy on GitHub (`am12523/headlineiq`) and kept only the columns I use.
- **I set the rules on the small file and ran them once on the large one.** Both give nearly the same answers, which is a good sign that the rules do not just fit one file. See `outputs/05_summary.csv`.

## How it works

| Step | File | What it does |
|---|---|---|
| 1 | `sql/01_load.sql` | Loads 128,217 headline versions |
| 2 to 3 | `sql/02_choose_fair_tests.sql` | Keeps fair headline tests, works out click rates and ranks |
| 4 | `python/01_analyse.py` | Chi-square test per test, z-test with a 95% range for each pick, correction for many tests |
| | `python/stats_tools.py` | The formulas, written out and explained |
| Tests | `tests/test_stats_tools.py` | Compares my formulas with the statsmodels library, and checks for false alarms on pretend data |

## Which tests were left out, and why

| Rule (large file) | Tests removed | Tests left |
|---|---|---|
| All tests | | 22,743 |
| The picture changed too, or a headline appeared twice | 12,388 | 10,355 |
| Made between 25 Jun 2013 and 10 Jan 2014 | 2,083 | 8,272 |
| People were split very unevenly | 45 | **8,227** |

**The faulty period.** The archive's authors warn about it. I checked it myself: in that period **70%** of tests have an uneven split of people. In all other months it is 0.5%. If people are not split fairly, a click rate cannot be trusted.

## Run it

1. Create an empty PostgreSQL database called `headlines`, then `pip install pandas scipy statsmodels pytest`.
2. `python run_all.py` (under a minute, it unpacks the data first).
3. Open the dashboard with `powerbi/OPEN_IN_POWER_BI.md`.

## Limits

- Editors chose **after** seeing the clicks. A headline picked for being ahead was often also lucky, so the gaps shown are a little too large. A fresh test would be needed to know the true gap.
- The archive records an editors' pick in only 15% of these tests. It does not say why the others have none.
- Clicks are not the same as reading, sharing or liking the story.
- These are headlines from 2013 to 2015 on one site.
