# Who comes back to the learning site?

A personal retention project on 10.7 million rows of real clicks by 29,496 course enrolments at an online university. Tools: SQL (DuckDB), Python, Excel, and event data ready for Mixpanel or Amplitude.

## What I found

| Question | Answer |
|---|---|
| Do learners stay? | About 80% visit in week 1. By week 8 it is **65% to 72%**, depending on the start group. |
| Why is there a big hole in weeks 11 to 13? | **Christmas.** Only October starters have it, and **9 in 10** of the people missing in week 12 were back by week 16. |
| Did it get worse from Oct 2013 to Oct 2014? | Week 8 fell from 70.3% to 65.0%. **Half of the fall** comes from one course that did not run in 2013. The other half is a real fall in the same courses. |
| Does the first week matter? | 38% of people with no visit in week 1 are active in week 8, against **94%** of people who came every day. |
| Is that because keen people do more of everything? | Partly. Comparing like with like, the gap between 3+ days and fewer drops from 30 to **22 points** (range 21 to 23). |
| Who needs help early? | People not seen in the first 3 days: 38% of learners, but **57%** of those gone by week 8. |

![Retention](outputs/chart_1_retention.png)

## What I would tell the product team

1. **Do not raise an alarm in December.** Compare October starters with last October, never with last month.
2. **Test a nudge on day 3** for people who have not visited yet. Hold half of them back as a comparison. One October start is big enough to see a 5 point rise. The plan is in `docs/nudge_test_plan.md`.
3. **Look at course DDD.** Its week 8 rate fell from 78% to 66% in one year, the largest fall of all.

## The data

- Open University Learning Analytics Dataset (OULAD), **CC BY 4.0**: Kuzilek J., Hlosta M., Zdrahal Z., Scientific Data 4:170171 (2017), doi.org/10.1038/sdata.2017.171.
- Real, anonymous data from 22 course runs that started in February and October of 2013 and 2014. I read it from the R package `jakubkuzilek/oulad` and kept only the columns I use. Age, region, disability and income band are left out on purpose: this project does not need them.
- Days are counted from the start of the course. Day 0 is the first day. There is no clock time.

## How it works

| Step | File | What it does |
|---|---|---|
| 1 to 2 | `sql/01_load.sql`, `sql/02_quality_checks.sql` | Loads four files and checks them |
| 3 | `sql/03_learners.sql` | Decides who counts, builds daily and weekly activity |
| 4 | `sql/04_retention.sql` | Cohort table, year against year, the winter hole |
| 5 | `sql/05_growth_accounting.sql` | New, kept, came back, lost, for every week |
| 6 | `sql/06_stickiness.sql` | DAU divided by WAU |
| 7 | `sql/07_first_week.sql` | First week against week 8, and a simple early alarm |
| 8 | `python/first_week_test.py` | Like for like comparison, size of the nudge test |
| 9 | `python/make_excel.py` | Cohort workbook with live formulas |
| 10 | `mixpanel_amplitude/` | Turns one course into app events and sends them to your own project |

Read `FULL_PROJECT_EXPLAINED.md` for every step with its reason.

## Run it

1. `pip install -r requirements.txt`
2. `python run_all.py` (under a minute)
3. Open `excel/cohort_workbook.xlsx` and change the yellow cells.
4. For Mixpanel or Amplitude, follow `mixpanel_amplitude/GUIDE.md`.

## What has and has not been run

- **Run on the real data:** all SQL, all Python, the Excel file (all 83 formulas were recalculated in LibreOffice and match).
- **Tested without the real tool:** the sender was tried against a stand-in server that checks the published limits of both tools. All 88,115 events arrived once.
- **Not run:** nothing was sent to a real Mixpanel or Amplitude project, because that needs your own free account.

## Limits

- "Active" means at least one click on the course site in that week. Reading a printed book does not show.
- The first week link is not proof that a push in week 1 makes people stay. Only a test can show that.
- One person on two courses counts twice (29,496 enrolments, 26,358 people).
- University courses have deadlines. An app without them will show a different curve.
