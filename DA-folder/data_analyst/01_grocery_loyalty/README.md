# Which regular shoppers are buying less, and do coupons bring them back?

**Want every detail?** [FULL_PROJECT_EXPLAINED.md](FULL_PROJECT_EXPLAINED.md) explains the data, each step, each decision and each number.

A personal SQL project on a year of real grocery loyalty card data. Tools: PostgreSQL, Power BI, a little Python.

## What I found

| Question | Answer |
|---|---|
| Who brings in the money? | The top fifth of shoppers make up **53.6%** of grocery sales. |
| Which regular shoppers are buying less? | On 31 Dec 2017, **395 of 1,479 regular shoppers (26.7%)** were at risk. They spent $77,540 less in the last 8 weeks than in the 8 weeks before. |
| Does the at-risk rule work? | Yes, on three past dates. High-risk shoppers went on to spend only **53% to 58%** of their earlier level. Healthy shoppers spent 106% to 115%. |
| Do coupons bring them back? | At-risk shoppers who were mailed coupons kept **68%** of their earlier spend, against **61%** for those not mailed. Inside equal spend bands the gap is 11 points (95% range 5 to 18). |
| Is that proof? | **No.** The store chose whom to mail, and mailed shoppers were already about 3 points ahead before the mailing. A fair test needs a random group that gets no coupon. |

![Dashboard preview](powerbi/dashboard_preview.png)

*The picture is a preview drawn in Python. The Power BI file is in `powerbi`.*

## The data

- Complete Journey data from 84.51° (the data science company of the US grocer Kroger): 1,469,307 purchase lines, 2,469 households, one year (2017).
- Read from the `completejourney_py` package on GitHub and saved as CSV. The original R package shares the data under CC0.
- It is a US data set. The promotions table (20.9 million rows) is not used.

## How it works

| Step | File | What it does |
|---|---|---|
| 1 to 2 | `sql/01`, `sql/02` | Create seven tables and load the CSV files |
| 3 | `sql/03_quality_checks.sql` | 14 checks: duplicates, missing products, odd quantities, dates |
| 4 | `sql/04_clean_tables.sql` | Clean tables, with a money check that shows $0 unexplained |
| 5 | `sql/05_business_questions.sql` | Ten business questions with joins, CTEs, LAG, NTILE and FILTER |
| 6 | `sql/06_shopper_groups.sql` | Groups shoppers by how recently, how often and how much they buy |
| 7 | `sql/07_at_risk_shoppers.sql` | Finds shoppers below their own usual habit and tests the rule on past dates |
| 8 | `sql/08_coupons_and_at_risk.sql` and `python/coupon_uncertainty.py` | Mailed against not mailed, inside equal spend bands, with a 95% range |
| 9 | `sql/09_export_for_power_bi.sql` | Star schema for Power BI |

## Run it

1. Install PostgreSQL, Python 3 and `pip install pandas numpy`.
2. Create an empty database called `grocery`.
3. Set `PGUSER`, `PGDATABASE` and `PGPASSWORD`, then run `python run_all.py` (under a minute, it unpacks the big file first). The steps are at the top of that file.
4. Open the dashboard with `powerbi/OPEN_IN_POWER_BI.md`.

## Decisions I made

- **Petrol is left out.** Its quantity is not in items (up to 89,638 on one line), so it would break any item count.
- **8,840 empty lines and a few hours of 1 Jan 2018 are left out.** Both are counted in the checks.
- **At risk means below the shopper's own habit.** Someone who shops twice a week is overdue after 10 days. Someone who shops monthly is not.
- **Shoppers with fewer than 10 visits are not judged**, because they have no clear habit yet.

## Limits

- One year only, so I cannot separate a seasonal dip from a lasting one.
- Income and age are known for 801 shoppers only.
- The coupon result is a link, not a cause.
