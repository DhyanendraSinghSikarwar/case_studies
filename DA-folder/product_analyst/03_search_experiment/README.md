# The test result that was too good

A personal experiment project on 400,165 real search events from Wikipedia. Tools: SQL (DuckDB), Python, statistics.

## What I found

| Question | Answer |
|---|---|
| What does the test seem to say? | Group a clicks a result in **67%** of sessions, group b in **17%**. A gap of 50 points, with a p-value of almost zero. |
| Can we believe it? | **No.** Group a has **not one** session with a single event. In group b, 72% are like that. Sessions where people search once and leave are missing from a. |
| Does it help to compare only longer sessions? | The gap shrinks from 50 points to **6**, but the groups still differ in other ways (3.1 searches per session against 1.5). It is not a fair test either. |
| What would I tell the team? | **No decision from this test.** Fix the logging, then run it again. For a rise of 1 point it needs about 23,000 sessions per group, so one to two full weeks. |
| Which habits create false winners? | Looking every day and stopping at the first "winner": **17%** false alarms instead of 5%. Treating each search as independent: up to **43%**. |

![Missing sessions](outputs/chart_1_missing_sessions.png)

## Why this project matters

Most A/B test projects show how to calculate a p-value. In real work, the harder part is to notice that the data is broken. A big gap is more often a fault than a miracle.

## The data

- One week of search logs from Wikipedia, 1 to 8 March 2016, published by the Wikimedia Foundation for its data analyst hiring task: `wikimedia-research/Discovery-Hiring-Analyst-2016` on GitHub.
- Three kinds of events: a search results page is shown, a result is clicked, and a "still here" signal while the page is open.
- The page does not say what differed between group a and group b, or what split was planned. I say so wherever it matters.
- **The raw file is not in this folder**, because no licence is stated. `get_data.py` downloads it (18 MB).

## How it works

| Step | File | What it does |
|---|---|---|
| 1 to 3 | `sql/01_load.sql` to `sql/03_sessions.sql` | Load, check, one row per session |
| 4 | `sql/04_product_metrics.sql` | How is search doing: clicks, empty results, first position clicked |
| 5 to 6 | `python/01_readout.py` | The exciting result, then the trust checks |
| 7 | `python/02_practice_tests.py` | 2,000 pretend tests where nothing changed, to test the method itself |
| 8 | `python/03_next_test.py` | How long the repeat must run |
| | `python/stats_tools.py` | The formulas, written out and explained |
| Tests | `tests/test_stats_tools.py` | Compares my formulas with known libraries and with resampling |

Read `FULL_PROJECT_EXPLAINED.md` for every step with its reason, and `docs/experiment_readout.md` for the one-page report.

## Run it

1. `pip install -r requirements.txt`
2. `python get_data.py`
3. `python run_all.py` (about 20 seconds)
4. `python -m pytest`

## What has and has not been run

Everything here was run on the real data, and all 6 tests pass. The next test in `docs/next_test_plan.md` is a plan and has not been run.

## Limits

- I do not know why single-event sessions are missing in group a. A rule in the logging or in the sampling is the likely reason, but the source does not say.
- A click is not proof of a happy user. Someone may read the answer on the results page and leave.
- Only a small sample of desktop users was logged, for eight days in 2016.
