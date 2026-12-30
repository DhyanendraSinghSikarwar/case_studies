# Grocery loyalty: the full project explained

This file explains the whole project from the first question to the last chart. It covers the data, every step, every rule, every result, and the reason for each choice. The README is the short version. This is the long one.

**How to read it:** go through parts 1 to 4 first. Then open each SQL file beside parts 7 to 14 and follow along. Parts 17 to 20 are for revision.

## Contents

1. [The project in one minute](#1-the-project-in-one-minute)
2. [What has been run and what has not](#2-what-has-been-run-and-what-has-not)
3. [How the problem was approached](#3-how-the-problem-was-approached)
4. [Words to know](#4-words-to-know)
5. [The data, table by table](#5-the-data-table-by-table)
6. [Every file in the folder](#6-every-file-in-the-folder)
7. [Steps 1 and 2: create and load the tables](#7-steps-1-and-2-create-and-load-the-tables)
8. [Step 3: check the data](#8-step-3-check-the-data)
9. [Step 4: clean the data](#9-step-4-clean-the-data)
10. [Step 5: ten business questions](#10-step-5-ten-business-questions)
11. [Step 6: shopper groups](#11-step-6-shopper-groups)
12. [Step 7: find the shoppers who are buying less](#12-step-7-find-the-shoppers-who-are-buying-less)
13. [Step 8: do coupons bring them back?](#13-step-8-do-coupons-bring-them-back)
14. [Step 9: export for Power BI](#14-step-9-export-for-power-bi)
15. [The Power BI model, measures and page](#15-the-power-bi-model-measures-and-page)
16. [How the numbers were checked](#16-how-the-numbers-were-checked)
17. [What the business should do](#17-what-the-business-should-do)
18. [Limits, and what could come next](#18-limits-and-what-could-come-next)
19. [Questions people ask about this project](#19-questions-people-ask-about-this-project)
20. [Numbers to remember](#20-numbers-to-remember)

---

## 1. The project in one minute

**The question:** Which regular shoppers of a grocery chain are buying less than before, and do coupons bring them back?

**Why a business cares:** Keeping a shopper costs less than finding a new one. If the store can see early that a good shopper is slipping away, it can act before that shopper is gone.

**The data:** One year (2017) of real loyalty card purchases: 1,469,307 purchase lines from 2,469 households.

**The answer:**

- On 31 December 2017, 395 of 1,479 regular shoppers (26.7%) were at risk. They spent $77,540 less in the last 8 weeks than in the 8 weeks before.
- The rule that finds them was tested on three earlier dates. High-risk shoppers really did go on to spend only 53% to 58% of their earlier level.
- At-risk shoppers who were mailed coupons kept 68.2% of their earlier spend. Those who were not mailed kept 61.4%. This is a link, not proof.

**The flow of the whole project:**

```
7 CSV files
   |  sql/01, sql/02     create tables, load
   v
PostgreSQL raw tables
   |  sql/03             14 data checks
   v
   |  sql/04             clean: tables "sales" and "visits"
   v
   |  sql/05             ten business questions
   |  sql/06             shopper groups (RFM)
   |  sql/07             at-risk rule, tested on past dates
   |  sql/08 + Python    coupon comparison, with a 95% range
   v
   |  sql/09             5 small CSV files (star schema)
   v
Power BI page
```

## 2. What has been run and what has not

This matters. Never claim something that has not been done.

| Part | State |
|---|---|
| All nine SQL files | Run on PostgreSQL 16. Run a second time from a clean copy, with exactly the same results |
| `python/coupon_uncertainty.py` | Run. Same result both times |
| Power BI model (tables, relationships, measures) | Written as text files. Microsoft's own model library reads it without errors |
| Power BI report page | Written as text files. The format matches Microsoft's published rules |
| **Opening the report in Power BI Desktop** | **Not done yet.** The measures have never been calculated by Power BI |
| `powerbi/dashboard_preview.png` | A picture drawn in Python from the same data. It is not a Power BI screenshot |

To finish it, follow `powerbi/OPEN_IN_POWER_BI.md` and compare the page with `powerbi/expected_values.csv`.

## 3. How the problem was approached

The work followed seven thoughts, in this order.

1. **Turn the vague question into something measurable.** "Buying less" needs a period, a comparison and a limit. The choice: compare the last 8 weeks with the 8 weeks before, and call it "less" when the drop is 30% or more.
2. **Compare each shopper with themselves.** One shopper comes twice a week, another once a month. A single rule such as "no visit in 30 days" is too slow for the first and too strict for the second.
3. **Look only at regular shoppers.** A person with three visits in a year has no habit, so nobody can say that the habit changed.
4. **Check the data before trusting it.** 14 checks run before any analysis.
5. **Test the rule on the past.** It is easy to invent a rule that sounds clever. The test is whether flagged shoppers really spent less afterwards.
6. **Be careful with cause and effect.** The store chose who got coupons, so a simple comparison is not fair. The project compares shoppers of similar size, measures how unsure the result is, and says plainly what it does not prove.
7. **End with an action.** A list of shoppers to contact and a fair test to run next.

### Main choices, and what was not done

| Choice | Why | What was not done, and why |
|---|---|---|
| PostgreSQL for the main work | The data is seven related tables, and SQL is the most asked skill for analysts | pandas could do it too, but would hide the SQL |
| 8-week windows | Long enough to smooth out one missed week, short enough to act in time | 4 weeks jumps around too much. 6 months is too late to act |
| 30% drop | Large enough to matter | 10% happens by chance all the time |
| A simple rule, not machine learning | Anyone in the loyalty team can understand it and check a single shopper by hand | A model might be a little more accurate, but it would be harder to explain, and the simple rule already works |
| Groceries only | Petrol is a different habit, and its quantity is not in items | Mixing them would let petrol hide a drop in grocery spend |

## 4. Words to know

| Word | Meaning |
|---|---|
| Household / shopper | One loyalty card. The data calls it `household_id` |
| Basket | One checkout, one receipt |
| Visit day | A day on which the shopper bought something. Two baskets on one day are one visit day |
| Usual gap | The average number of days between a shopper's visit days |
| Regular shopper | 10 or more visit days, usual gap of 14 days or less, and at least $50 spent in the earlier 8 weeks |
| At risk | A regular shopper whose spend fell by 30% or more. "High" or "medium" risk |
| Campaign | One coupon mailing to a chosen list of households |
| Primary key | The column (or columns) that identify exactly one row |
| CTE (`WITH ... AS`) | A named step inside a query. It makes a long query readable |
| Window function | A calculation over a group of rows that keeps every row (`LAG`, `NTILE`, `SUM() OVER`). `GROUP BY` would squash the rows into one |
| `LAG` | The value from the row before |
| `NTILE(4)` | Splits rows into 4 equal groups in the order given |
| `FILTER (WHERE ...)` | Adds up only the rows that match, inside a normal `SUM` or `COUNT` |
| `COALESCE(a, b)` | Takes a, or b when a is empty |
| `LEFT JOIN` | Keeps every row of the left table, even without a match |
| `LATERAL` | Lets a query on the right side of a join use values from the left side, row by row |
| RFM | Recency, frequency, monetary: how recently, how often and how much a person buys |
| Star schema | Fact tables (events, numbers) in the middle, dimension tables (who, when, what) around them |
| Bootstrap | Draw the data again at random many times, to see how much a result moves by chance |
| 95% range | If the study were repeated many times, a range made this way would hold the true value about 95% of the time |

## 5. The data, table by table

**Where it comes from.** The data set is called *Complete Journey*. It was published by 84.51°, the data science company of the US grocer Kroger. The original R package `completejourney` shares it under CC0, which means free to use. The files here were read from the Python package `completejourney_py` on GitHub, where they are stored as parquet files, and saved as CSV.

**What it covers.** Households that shop often at the chain, from 1 January 2017 to 1 January 2018. It is a sample of loyal households, not of all shoppers.

**One table is not used.** `promotions` has 20,940,529 rows about shelf displays and leaflets. It does not help answer the question, and it would make the project slow.

### transactions: 1,469,307 rows

One row for each product in a basket. This is the heart of the data.

| Column | Meaning | Example |
|---|---|---|
| household_id | The shopper | 900 |
| store_id | The store | 330 |
| basket_id | The receipt | 31198570044 |
| product_id | The product | 1095275 |
| quantity | Number of items. For petrol it is not items | 1 |
| sales_value | Dollars the store received for this line | 0.50 |
| retail_disc | Discount for having the loyalty card | 0.00 |
| coupon_disc | Discount from a maker's coupon | 0.00 |
| coupon_match_disc | Extra discount when the store matched that coupon | 0.00 |
| week | Week number, 1 to 53 | 1 |
| transaction_timestamp | Date and time | 2017-01-01 11:53:26 |

`sales_value` is already after the loyalty discount. The shelf price would be about `sales_value + retail_disc`.

### products: 92,331 rows

| Column | Meaning | Example |
|---|---|---|
| product_id | Key | 25671 |
| manufacturer_id | The maker | 2 |
| department | Big group, 32 in all | GROCERY |
| brand | National (78,516 products) or Private, the store's own brand (13,815) | National |
| product_category | Middle group | FRZN ICE |
| product_type | Small group | ICE - CRUSHED/CUBED |
| package_size | Text, not a clean number | 22 LB |

### demographics: 801 rows

Age group, income group, home ownership, marital status, household size, household type and number of children. **Only 801 of 2,469 households** have a row, about one in three. So any result by age or income is only about those 801.

### campaign_descriptions: 27 rows

One row per mailing: `campaign_id`, `campaign_type` (Type A, B or C), `start_date`, `end_date`. Some mailings started in 2016 or ended in 2018.

### campaigns: 6,589 rows

Which household was sent which mailing: `campaign_id`, `household_id`. One household can appear many times.

### coupons: 116,204 rows

Which product each coupon works for: `coupon_upc`, `product_id`, `campaign_id`. 4,872 rows are repeats.

### coupon_redemptions: 2,102 rows

A row for each coupon used: `household_id`, `coupon_upc`, `campaign_id`, `redemption_date`.

### How the tables connect

```
demographics --household_id--+
                             |
products --product_id-- transactions
                             |
                        household_id
                             |
campaign_descriptions --campaign_id-- campaigns
           |
           +--campaign_id-- coupon_redemptions (also has household_id)
           +--campaign_id-- coupons (also has product_id)
```

## 6. Every file in the folder

| File | What it is |
|---|---|
| `README.md` | Short summary |
| `FULL_PROJECT_EXPLAINED.md` | This file |
| `run_all.py` | Unpacks the big CSV, then runs every step in order |
| `data/raw/*.csv`, `transactions.zip` | The source files. The biggest one is zipped (about 14 MB instead of 103 MB) |
| `sql/01_create_tables.sql` | Seven empty tables |
| `sql/02_load_data.sql` | Loads the CSV files |
| `sql/03_quality_checks.sql` | 14 checks |
| `sql/04_clean_tables.sql` | Builds `sales` and `visits`, and proves that no money went missing |
| `sql/05_business_questions.sql` | Ten questions |
| `sql/06_shopper_groups.sql` | RFM groups |
| `sql/07_at_risk_shoppers.sql` | The at-risk rule and its test |
| `sql/08_coupons_and_at_risk.sql` | Mailed against not mailed |
| `sql/09_export_for_power_bi.sql` | Five CSV files for Power BI |
| `python/coupon_uncertainty.py` | The 95% range for the coupon result |
| `outputs/*.csv` | Every result, one small file each |
| `docs/findings_note.md` | Half a page for the head of loyalty |
| `powerbi/Grocery Loyalty.pbip` | The file to open in Power BI Desktop |
| `powerbi/Grocery Loyalty.SemanticModel` | The model as text: tables, relationships, measures |
| `powerbi/Grocery Loyalty.Report` | The page as text |
| `powerbi/data/*.csv` | The five files that the model reads |
| `powerbi/expected_values.csv` | What the measures should show |
| `powerbi/OPEN_IN_POWER_BI.md` | Steps to open and check it |

## 7. Steps 1 and 2: create and load the tables

**File:** `sql/01_create_tables.sql`. **Goal:** one table per CSV, same names, nothing changed.

```sql
DROP SCHEMA IF EXISTS grocery CASCADE;
CREATE SCHEMA grocery;
SET search_path = grocery;
```

- A **schema** is a folder inside the database. Everything goes into `grocery`, so the project can be deleted and rebuilt without touching anything else.
- `DROP SCHEMA IF EXISTS ... CASCADE` clears the old version. That is why the whole project can be run again and again.
- `SET search_path` means that `sales` is understood as `grocery.sales`.

```sql
CREATE TABLE transactions (          -- one row per product in a basket
    household_id           INT,
    store_id               INT,
    basket_id              BIGINT,
    product_id             BIGINT,
    quantity               INT,
    sales_value            NUMERIC(10,2),   -- dollars the store received
    retail_disc            NUMERIC(10,2),   -- loyalty card discount
    coupon_disc            NUMERIC(10,2),   -- manufacturer coupon discount
    coupon_match_disc      NUMERIC(10,2),   -- store matching a manufacturer coupon
    week                   INT,
    transaction_timestamp  TIMESTAMP
);
```

**Why these types?**

- `BIGINT` for `basket_id` and `product_id`, because `INT` stops at about 2.1 billion and basket numbers are over 31 billion.
- `NUMERIC(10,2)` for money, because it stores exact cents. `FLOAT` can turn 0.10 into 0.1000000001, and small errors add up over a million rows.
- `TIMESTAMP` for date and time.

`transactions` has no primary key on purpose. Basket plus product should be unique, but that has to be **checked** first (check 3 in the next step), not assumed.

**File:** `sql/02_load_data.sql`.

```sql
\copy transactions          FROM 'data/raw/transactions.csv'          WITH (FORMAT csv, HEADER true)
```

- `\copy` is a psql command. It reads the file from your own computer. Plain `COPY` reads from the database server's computer.
- After loading, two **indexes** are made on `transactions`: household with time, and product. An index works like the index of a book. The later queries look up rows by household and by product.
- `ANALYZE` lets PostgreSQL count what is in the tables, so that it plans queries well.

Loading 1.47 million rows took a few seconds.

## 8. Step 3: check the data

**File:** `sql/03_quality_checks.sql`. **Goal:** find problems before they turn into wrong answers.

All 14 checks sit in one query. Each is a `SELECT` that gives one row, and `UNION ALL` stacks them. The result reads like a checklist.

| no | check_name | found | what_it_means |
|---:|---|---:|---|
| 1 | Rows in transactions | 1469307 | Expected 1,469,307 (stated by the data package) |
| 2 | Shoppers with at least one purchase | 2469 | All loyalty card holders |
| 3 | Same product twice in one basket | 0 | Zero means basket + product is a safe key |
| 4 | Baskets that belong to two shoppers | 0 | Zero is correct |
| 5 | Lines with no quantity and no sale value | 8840 | Empty lines. Removed in step 4 |
| 6 | Lines whose product is not in the product file | 4836 | Shown as Unknown product |
| 7 | Petrol lines | 14697 | Quantity is not in items (thousands per line). Kept apart from groceries |
| 8 | Largest quantity on one petrol line | 89638 | Shows why quantity cannot be summed blindly |
| 9 | Largest quantity on one other line | 144 | Reasonable for a shop |
| 10 | Lines dated after 31 Dec 2017 | 534 | A few hours of 1 Jan 2018. Removed so that the year has 12 full months |
| 11 | Repeated rows in coupons | 4872 | Would double count in a join, so coupons is never joined to sales |
| 12 | Redemptions by a shopper who was not sent the campaign | 0 | Zero is correct |
| 13 | Redemptions outside the campaign dates | 0 | Zero is correct |
| 14 | Shoppers with age and income details | 801 | About a third, so no result here is split by age for all shoppers |

**What each group of checks is for:**

- **1 and 2, completeness.** Did everything load? The row count matches the number that the package states.
- **3 and 4, keys.** If the same product appeared twice in one basket, sales could be double counted. Zero is good. A basket that belongs to two shoppers would also be a mistake. Zero again.
- **5, empty lines.** 8,840 lines have no quantity and no money. They carry no information.
- **6, missing products.** 4,836 lines have a product number that is not in the product file. Their sales value is $0, but they carry coupon discounts. They are kept and called "Unknown product". Dropping them silently would be worse.
- **7, 8 and 9, petrol.** The largest petrol "quantity" is 89,638 on one line. The largest other quantity is 144. So for petrol the number is not items. Anyone who sums `quantity` gets nonsense.
- **10, dates.** 534 lines fall on 1 January 2018, a few hours only. Kept in, they would make a false 13th month.
- **11, repeated coupons.** 4,872 repeats. If `coupons` were joined to `transactions`, each repeat would copy sales rows. So the project never joins those two.
- **12 and 13, campaign logic.** Nobody used a coupon they were not sent, and nobody used one outside its dates. This part of the data can be trusted.
- **14, coverage.** Details are known for 801 households only.

**How a missing match is found** (used in checks 6 and 12):

```sql
SELECT COUNT(*)
FROM transactions t LEFT JOIN products p USING (product_id)
WHERE p.product_id IS NULL
```

The `LEFT JOIN` keeps every sale. Where no product matches, the product side is empty, and `IS NULL` finds those rows.

## 9. Step 4: clean the data

**File:** `sql/04_clean_tables.sql`. **Goal:** two clean tables that every later query uses.

**The four decisions:**

1. Drop lines with no quantity and no money.
2. Drop 1 January 2018.
3. Leave petrol out.
4. Never use `quantity` in a result.

```sql
CREATE TABLE sales AS                 -- one row per product in a basket, groceries only
SELECT  t.household_id,
        t.basket_id,
        t.transaction_timestamp::DATE                 AS sale_date,
        COALESCE(p.department, 'Unknown product')     AS department,
        COALESCE(p.brand, 'Unknown product')          AS brand,
        t.sales_value,
        t.retail_disc,
        t.coupon_disc
FROM transactions t
LEFT JOIN products p USING (product_id)
WHERE t.transaction_timestamp < '2018-01-01'
  AND NOT (t.quantity = 0 AND t.sales_value = 0)
  AND COALESCE(p.product_type, '') NOT LIKE 'GASOLINE%';
```

Reading it line by line:

- `transaction_timestamp::DATE` cuts the time off, because the analysis works by day.
- `COALESCE(p.department, 'Unknown product')` gives a name to the lines without a product.
- `LEFT JOIN` keeps lines without a match. An `INNER JOIN` would drop 4,836 lines without a word.
- `COALESCE(p.product_type, '') NOT LIKE 'GASOLINE%'`: without `COALESCE`, a missing type gives `NULL NOT LIKE ...`, which is neither true nor false, and the row would vanish. This is a common SQL trap.

**Result:** 1,445,249 rows in `sales`, from 2,467 households. Two households have no grocery purchases left after the cleaning.

```sql
CREATE TABLE visits AS                -- one row per shopper per day they bought something
SELECT  household_id,
        sale_date                  AS visit_date,
        COUNT(DISTINCT basket_id)  AS baskets,
        SUM(sales_value)           AS sales,
        SUM(retail_disc)           AS loyalty_discount,
        SUM(coupon_disc)           AS coupon_discount
FROM sales
GROUP BY household_id, sale_date
HAVING SUM(sales_value) > 0;
```

`visits` has **one row per shopper per day**: 119,383 rows. All questions about habits use this table. `HAVING` works like `WHERE`, but after the grouping. It drops days on which the shopper paid nothing.

**The money check.** Cleaning should never lose money without a reason.

| raw_total | groceries_kept | petrol_left_out | jan_2018_left_out | unexplained |
|---:|---:|---:|---:|---:|
| 4596039.58 | 4210212.21 | 383934.11 | 1893.26 | 0.00 |

$4,596,039.58 (raw) = $4,210,212.21 (kept) + $383,934.11 (petrol) + $1,893.26 (1 January 2018) + $0.00 unexplained.

## 10. Step 5: ten business questions

**File:** `sql/05_business_questions.sql`. **Goal:** know the business before looking for problems. Each question also practises one SQL skill.

### Q1. How do sales move month by month? (`LAG`)

```sql
WITH m AS (
    SELECT DATE_TRUNC('month', visit_date)::DATE AS month,
           SUM(sales) AS sales, COUNT(DISTINCT household_id) AS shoppers, SUM(baskets) AS baskets
    FROM visits GROUP BY 1
)
SELECT  month, ROUND(sales) AS sales, shoppers, baskets,
        ROUND(sales / shoppers, 2) AS spend_per_shopper,
        ROUND(sales / baskets, 2)  AS spend_per_basket,
        ROUND(100.0 * (sales / LAG(sales) OVER (ORDER BY month) - 1), 1) AS sales_change_pct
FROM m ORDER BY month
```

- `DATE_TRUNC('month', ...)` turns every date into the first of its month.
- The CTE `m` gives one row per month. The outer query then compares each month with the one before.
- `LAG(sales) OVER (ORDER BY month)` fetches last month's sales. January has no month before it, so the change is empty.
- `COUNT(DISTINCT household_id)` counts each shopper once a month, however often they came.

| month | sales | shoppers | baskets | spend_per_shopper | spend_per_basket | sales_change_pct |
|---|---:|---:|---:|---:|---:|---:|
| 2017-01-01 | 344309 | 1969 | 11634 | 174.86 | 29.60 |  |
| 2017-02-01 | 326618 | 1935 | 10808 | 168.79 | 30.22 | -5.1 |
| 2017-03-01 | 350157 | 2010 | 11795 | 174.21 | 29.69 | 7.2 |
| 2017-04-01 | 339819 | 1986 | 11505 | 171.11 | 29.54 | -3.0 |
| 2017-05-01 | 364394 | 2066 | 12397 | 176.38 | 29.39 | 7.2 |
| 2017-06-01 | 338385 | 2009 | 11793 | 168.43 | 28.69 | -7.1 |
| 2017-07-01 | 357231 | 2070 | 12429 | 172.58 | 28.74 | 5.6 |
| 2017-08-01 | 345138 | 2013 | 12050 | 171.45 | 28.64 | -3.4 |
| 2017-09-01 | 338053 | 2007 | 11407 | 168.44 | 29.64 | -2.1 |
| 2017-10-01 | 356338 | 2035 | 11950 | 175.10 | 29.82 | 5.4 |
| 2017-11-01 | 356630 | 2049 | 11549 | 174.05 | 30.88 | 0.1 |
| 2017-12-01 | 393140 | 2045 | 11923 | 192.24 | 32.97 | 10.2 |

**What it says:** Sales are steady, between $326,618 and $393,140 a month. December is the best month, 10.2% above November. The number of shoppers hardly changed that month (2,049 to 2,045), so December grew because each shopper spent more.

### Q2. Which departments bring in the money? (share of total)

`SUM(SUM(sales_value)) OVER ()` looks odd. The inner `SUM` belongs to `GROUP BY` and gives each department's sales. The outer `SUM ... OVER ()` adds those up over all departments. So the share needs no second query.

| department | sales | share_pct | shoppers |
|---|---:|---:|---:|
| GROCERY | 2315299 | 55.0 | 2458 |
| DRUG GM | 596583 | 14.2 | 2403 |
| PRODUCE | 322770 | 7.7 | 2350 |
| MEAT | 308487 | 7.3 | 2175 |
| MEAT-PCKGD | 232207 | 5.5 | 2227 |
| DELI | 148266 | 3.5 | 2018 |
| PASTRY | 69077 | 1.6 | 2049 |
| NUTRITION | 57250 | 1.4 | 1414 |
| SEAFOOD-PCKGD | 35955 | 0.9 | 1335 |
| MISCELLANEOUS | 24409 | 0.6 | 1198 |

**What it says:** The GROCERY department is 55.0% of sales. "DRUG GM" means drugstore and general goods.

### Q3. How much comes from the top fifth of shoppers? (`NTILE`)

First add up sales per shopper. Then `NTILE(5) OVER (ORDER BY sales DESC)` cuts the list into five equal groups.

| shopper_fifth_1_is_top | shoppers | sales | share_pct | avg_yearly_spend | avg_visit_days |
|---:|---:|---:|---:|---:|---:|
| 1 | 494 | 2258474 | 53.6 | 4572 | 98.1 |
| 2 | 494 | 1017784 | 24.2 | 2060 | 64.2 |
| 3 | 493 | 569597 | 13.5 | 1155 | 43.3 |
| 4 | 493 | 282992 | 6.7 | 574 | 26.0 |
| 5 | 493 | 81365 | 1.9 | 165 | 10.2 |

**What it says:** The top fifth brings 53.6% of sales. Losing one top shopper costs as much as losing about 28 from the bottom fifth ($4,572 a year against $165). This is why the project looks at regular shoppers.

### Q4. How many days pass between visits? (`LAG` per shopper)

`LAG(visit_date) OVER (PARTITION BY household_id ORDER BY visit_date)` gets the date of the same shopper's visit before. `PARTITION BY` starts again for each shopper, so one shopper's first visit is never compared with another's last. In PostgreSQL, date minus date gives a number of days.

| usual_gap_between_visits | shoppers | share_pct |
|---|---:|---:|
| 1. Up to 4 days | 349 | 14.3 |
| 2. 4 to 7 days | 587 | 24.1 |
| 3. 7 to 14 days | 730 | 30.0 |
| 4. 14 to 30 days | 500 | 20.6 |
| 5. More than 30 days | 267 | 11.0 |

**What it says:** About two thirds of shoppers come at least every 14 days (14.3% + 24.1% + 30.0%). That is why "14 days or less" is the limit for a regular shopper.

### Q5. Do shoppers stay from one quarter to the next? (self join)

The list of shoppers per quarter is joined to itself with `b.quarter = a.quarter + 1`. A `LEFT JOIN` keeps shoppers who did not come back, and `COUNT(b.household_id)` counts only those who did, because `COUNT` skips empty values.

| from_quarter | to_quarter | shoppers | came_back | kept_pct |
|---:|---:|---:|---:|---:|
| 1 | 2 | 2269 | 2174 | 95.8 |
| 2 | 3 | 2293 | 2192 | 95.6 |
| 3 | 4 | 2314 | 2223 | 96.1 |

**What it says:** Between 95.6% and 96.1% come back in the next quarter. So shoppers here rarely vanish. **They slip slowly.** This is the most important finding for the approach: the project has to look for falling spend, not for people who have left.

### Q6. Where is the store's own brand strongest? (`FILTER`)

`SUM(sales_value) FILTER (WHERE brand = 'Private') / SUM(sales_value)` puts part and whole in one line.

| department | sales | own_brand_share_pct |
|---|---:|---:|
| MISCELLANEOUS | 24409 | 64.8 |
| SEAFOOD-PCKGD | 35955 | 62.2 |
| PASTRY | 69077 | 51.0 |
| GROCERY | 2315299 | 27.1 |
| MEAT-PCKGD | 232207 | 23.8 |
| DELI | 148266 | 23.0 |
| PRODUCE | 322770 | 13.4 |
| DRUG GM | 596583 | 9.7 |
| NUTRITION | 57250 | 8.4 |
| FLORAL | 22295 | 7.7 |
| MEAT | 308487 | 4.9 |

**What it says:** Own brand is strong in packaged seafood (62.2%) and pastry (51.0%), and weak in fresh meat (4.9%).

### Q7. Which days are busiest?

| day_no | weekday | baskets | spend_per_basket | sales_share_pct |
|---:|---|---:|---:|---:|
| 1 | Monday | 19403 | 29.42 | 13.6 |
| 2 | Tuesday | 19009 | 28.59 | 12.9 |
| 3 | Wednesday | 18418 | 27.60 | 12.1 |
| 4 | Thursday | 18912 | 27.53 | 12.4 |
| 5 | Friday | 18846 | 29.63 | 13.3 |
| 6 | Saturday | 22613 | 32.17 | 17.3 |
| 7 | Sunday | 24039 | 32.48 | 18.5 |

**What it says:** Saturday and Sunday bring 35.8% of sales, and baskets are bigger ($32.17 and $32.48).

### Q8. How much discount is given?

| sales | loyalty_discount | coupon_discount | loyalty_discount_pct_of_shelf_price | shoppers_who_used_a_coupon | all_shoppers |
|---:|---:|---:|---:|---:|---:|
| 4210212 | 779195 | 19812 | 15.6 | 1456 | 2467 |

**What it says:** The loyalty discount is 15.6% of the shelf price. Coupons are tiny in money ($19,812 against $779,195), but 1,456 of 2,467 shoppers used at least one in the year.

### Q9. Which income groups spend most?

| income | shoppers | avg_yearly_spend |
|---|---:|---:|
| 150-174K | 30 | 4484 |
| 125-149K | 38 | 4027 |
| 75-99K | 96 | 3160 |
| 50-74K | 192 | 2999 |
| 100-124K | 34 | 2954 |
| Under 15K | 61 | 2871 |
| 25-34K | 77 | 2645 |
| 35-49K | 172 | 2580 |
| 15-24K | 74 | 2242 |

**Careful:** This covers only households that gave details, and some groups have just 30 to 40 households. Groups with fewer than 20 are left out with `HAVING`. It is a hint, not a finding.

### Q10. How many mailings are used?

`EXISTS (SELECT 1 ...)` asks "is there at least one redemption?". A join would create one row per redemption, and a household that used five coupons would count five times.

| campaign_type | campaigns | mailings | mailings_used | used_pct |
|---|---:|---:|---:|---:|
| Type A | 4 | 3647 | 604 | 16.6 |
| Type B | 17 | 2368 | 154 | 6.5 |
| Type C | 6 | 574 | 34 | 5.9 |

**What it says:** Type A mailings are the big ones, and they are used most (16.6%). That is why step 8 uses Type A.

## 11. Step 6: shopper groups

**File:** `sql/06_shopper_groups.sql`. **Goal:** a simple picture of all 2,467 shoppers on 31 December 2017.

RFM gives each shopper three scores from 1 (weakest quarter) to 4 (best quarter):

- **R, recency:** days since the last visit. Fewer is better, so it is ordered with `DESC`.
- **F, frequency:** number of visit days.
- **M, monetary:** money spent in the year.

```sql
SELECT *, NTILE(4) OVER (ORDER BY days_since_visit DESC, household_id) AS r,
          NTILE(4) OVER (ORDER BY visit_days, household_id)            AS f,
          NTILE(4) OVER (ORDER BY yearly_spend, household_id)          AS m
FROM base
```

`household_id` is added to each `ORDER BY` to break ties. Without it, two equal shoppers could swap groups each time the query runs, and the result would change.

**The rules for the groups** (F + M runs from 2 to 8):

```sql
SELECT *, CASE
        WHEN f + m >= 7 AND r >= 3 THEN '1. Best shoppers'
        WHEN f + m >= 7            THEN '2. Best shoppers, not seen lately'
        WHEN f + m >= 5 AND r >= 2 THEN '3. Steady shoppers'
        WHEN f + m >= 5            THEN '4. Steady shoppers, not seen lately'
        WHEN r >= 3                THEN '5. Light shoppers, seen lately'
        ELSE                            '6. Light shoppers, drifting away' END AS shopper_group
```

`CASE` checks from top to bottom and stops at the first match.

| shopper_group | shoppers | shoppers_pct | sales | sales_pct | avg_spend | avg_visit_days | avg_days_since_visit |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1. Best shoppers | 586 | 23.8 | 2218161 | 52.7 | 3785 | 100.6 | 1.4 |
| 2. Best shoppers, not seen lately | 153 | 6.2 | 521850 | 12.4 | 3411 | 81.2 | 15.5 |
| 3. Steady shoppers | 579 | 23.5 | 869234 | 20.6 | 1501 | 46.7 | 4.8 |
| 4. Steady shoppers, not seen lately | 93 | 3.8 | 136546 | 3.2 | 1468 | 39.9 | 40.7 |
| 5. Light shoppers, seen lately | 266 | 10.8 | 144694 | 3.4 | 544 | 21.5 | 2.1 |
| 6. Light shoppers, drifting away | 790 | 32.0 | 319727 | 7.6 | 405 | 14.6 | 54.5 |

**What it says:** 586 best shoppers (23.8% of people) bring 52.7% of sales. 153 more are just as valuable but have not been seen for 15.5 days on average, although such shoppers usually come about every four or five days. The biggest group, 790 light shoppers drifting away, brings only 7.6% of sales.

**RFM or the at-risk rule?** RFM compares shoppers **with each other**, on one day. The at-risk rule in the next step compares a shopper **with their own past**. RFM is good for a picture of everyone. The at-risk rule is better for finding a change.

## 12. Step 7: find the shoppers who are buying less

**File:** `sql/07_at_risk_shoppers.sql`. This is the main part of the project.

### The rule in plain words

First, is the shopper **regular** on the chosen date?

- 10 or more visit days so far, **and**
- usual gap of 14 days or less, **and**
- at least $50 spent in the earlier 8 weeks. Below that, a 30% drop is only a few dollars.

Then two yes-or-no questions:

- **Spending less?** Last 8 weeks at 70% or less of the 8 weeks before.
- **Overdue?** Days since the last visit are more than twice the usual gap.

| | Overdue: yes | Overdue: no |
|---|---|---|
| **Spending less: yes** | 1. High risk | 2. Medium risk |
| **Spending less: no** | 3. Watch | 4. Healthy |

"At risk" in this project means high plus medium.

### The timeline

```
|<------ 8 weeks (56 days) ------>|<------ 8 weeks (56 days) ------>|<---- next 8 weeks ---->|
        spend_before                      spend_last_8w          as_of      spend_next_8w
                                                                (today)   (only to test the rule)
```

### The function

The rule is written as a **function** with a date as input. So the same rule runs on any date without copying the code. That is what makes the test on the past possible.

```sql
WITH habit AS (
    SELECT v.household_id, COUNT(*) AS visit_days,
           (MAX(v.visit_date) - MIN(v.visit_date))::NUMERIC / NULLIF(COUNT(*) - 1, 0) AS usual_gap,
           as_of - MAX(v.visit_date) AS days_since_visit,
           COALESCE(SUM(v.sales) FILTER (WHERE v.visit_date >  as_of - 112 AND v.visit_date <= as_of - 56), 0) AS spend_before,
           COALESCE(SUM(v.sales) FILTER (WHERE v.visit_date >  as_of - 56), 0) AS spend_last_8w
    FROM grocery.visits v WHERE v.visit_date <= as_of GROUP BY v.household_id
), later AS (                     -- what happened next: used only to test the rule
```

- `usual_gap` = (last visit minus first visit) / (number of visit days minus 1). Ten visit days have nine gaps between them, which explains the minus 1.
- `NULLIF(COUNT(*) - 1, 0)` turns 0 into empty, so a shopper with one visit does not cause a "divide by zero" error.
- `as_of - 112` to `as_of - 56` is the earlier window (16 weeks to 8 weeks ago), and after `as_of - 56` is the last window.
- `WHERE v.visit_date <= as_of` is very important. On a past date the rule must not see the future. Using later information by mistake is called **leakage**, and it makes a rule look better than it is.

The second CTE, `later`, adds up what each shopper spent in the **next** 8 weeks. It is never used to flag anyone. It is only used to check.

### Test of the rule on the past (step 7a)

| as_of | status | shoppers | last_8w_pct_of_before | next_8w_pct_of_before | bought_nothing_next_pct |
|---|---|---:|---:|---:|---:|
| 2017-06-30 | 1. High risk | 114 | 35.6 | 58.3 | 13.2 |
| 2017-06-30 | 2. Medium risk | 277 | 49.0 | 62.3 | 0.7 |
| 2017-06-30 | 3. Watch | 96 | 106.6 | 91.3 | 2.1 |
| 2017-06-30 | 4. Healthy | 987 | 118.9 | 107.6 | 0.1 |
| 2017-08-31 | 1. High risk | 129 | 34.1 | 54.6 | 7.8 |
| 2017-08-31 | 2. Medium risk | 339 | 49.3 | 66.6 | 1.2 |
| 2017-08-31 | 3. Watch | 74 | 106.9 | 98.9 | 5.4 |
| 2017-08-31 | 4. Healthy | 962 | 113.5 | 105.7 | 0.8 |
| 2017-10-31 | 1. High risk | 109 | 32.3 | 53.1 | 18.3 |
| 2017-10-31 | 2. Medium risk | 299 | 50.5 | 72.8 | 2.3 |
| 2017-10-31 | 3. Watch | 74 | 106.3 | 119.8 | 2.7 |
| 2017-10-31 | 4. Healthy | 981 | 115.9 | 115.2 | 0.3 |

How to read the first row: on 30 June 2017, 114 shoppers were high risk. In the last 8 weeks they had spent 35.6% of their earlier level. In the **next** 8 weeks they spent 58.3% of it, and 13.2% of them bought nothing at all.

**What it proves:** On all three dates the order is the same. High risk stays lowest (53.1% to 58.3%), then medium (62.3% to 72.8%), and healthy shoppers keep their level (105.7% to 115.2%). Of the high-risk shoppers, 7.8% to 18.3% stopped completely in the next 8 weeks. Of the healthy ones, less than 1%.

**Something honest to notice:** High-risk shoppers were at 35.6% and then rose to 58.3%. So part of the drop recovers by itself. After a very bad period, a more normal one usually follows. This is called **regression to the mean**. It is the reason why the coupon result needs a comparison group: "they spent more after the coupon" would be true even if the coupon did nothing.

"Watch" shoppers (overdue, but spend has not dropped) kept 91.3% to 119.8%. Being late alone is a weak signal. That is why "watch" is not counted as at risk.

### Worked example: household 387

- Usual gap: 5.5 days. Last visit: 28 days ago. 28 is more than 2 × 5.5 = 11, so **overdue: yes**.
- Earlier 8 weeks: $926.59. Last 8 weeks: $291.08. That is 31.4% of the earlier level, below 70%, so **spending less: yes**.
- Both are yes: **high risk**. Drop in spend: $635.51.

Now household 19: usual gap 2.2 days, last visit today, $1,643.94 before and $577.95 now (35.2%). The shopper still comes, but spends far less. **Medium risk.** They may now do their main shopping somewhere else.

### The position on 31 December 2017 (step 7b)

| status | shoppers | shoppers_pct | spend_before | spend_last_8w | change_in_spend |
|---|---:|---:|---:|---:|---:|
| 1. High risk | 119 | 8.0 | 38952 | 15936 | -23016 |
| 2. Medium risk | 276 | 18.7 | 109936 | 55411 | -54524 |
| 3. Watch | 77 | 5.2 | 29953 | 32245 | 2293 |
| 4. Healthy | 1007 | 68.1 | 399255 | 496336 | 97082 |

- Regular shoppers: 119 + 276 + 77 + 1,007 = **1,479**.
- At risk: 119 + 276 = **395**, which is 26.7%.
- Drop in spend: $23,016 + $54,524 = **$77,540** in 8 weeks.

The healthy group spent $97,082 more, so total sales look fine. **The average hides the problem.** This is why the split by shopper matters.

### The list to act on (step 7c)

`outputs/07c_at_risk_list.csv` has all 395 shoppers, high risk first, biggest drop first. The first five:

| household_id | status | usual_gap | days_since_visit | spend_before | spend_last_8w | drop_in_spend |
|---:|---|---:|---:|---:|---:|---:|
| 1864 | 1. High risk | 5.0 | 15 | 1855.20 | 1182.36 | 672.84 |
| 387 | 1. High risk | 5.5 | 28 | 926.59 | 291.08 | 635.51 |
| 942 | 1. High risk | 2.5 | 13 | 987.24 | 384.51 | 602.73 |
| 2203 | 1. High risk | 7.9 | 33 | 616.46 | 63.79 | 552.67 |
| 1139 | 1. High risk | 8.1 | 34 | 701.78 | 158.70 | 543.08 |

## 13. Step 8: do coupons bring them back?

**Files:** `sql/08_coupons_and_at_risk.sql` and `python/coupon_uncertainty.py`.

### The idea

Take shoppers who were **already at risk on the day before** a mailing started. Some were mailed, some were not. Compare what both groups spent in the next 8 weeks.

### Which mailings

Only Type A, because those are the large ones. There are four. The first (8 February 2017) is left out, because 16 weeks of history are needed before the start, and the data begins on 1 January. Three remain: they started on 8 May, 8 August and 30 October 2017.

```sql
SELECT  d.campaign_id, s.household_id, s.spend_before, s.spend_last_8w, s.spend_next_8w,
        (c.household_id IS NOT NULL) AS mailed,
        EXISTS (SELECT 1 FROM coupon_redemptions r WHERE r.campaign_id = d.campaign_id AND r.household_id = s.household_id) AS used_coupon,
        NTILE(4) OVER (ORDER BY s.spend_before, s.household_id, d.campaign_id) AS spend_band
FROM campaign_descriptions d
CROSS JOIN LATERAL shopper_status(d.start_date - 1) s
LEFT JOIN campaigns c ON c.campaign_id = d.campaign_id AND c.household_id = s.household_id
WHERE d.campaign_type = 'Type A' AND d.start_date BETWEEN '2017-04-22' AND '2017-11-05'  -- 16 weeks of history before, 8 weeks after
  AND s.status < '3';
```

- `CROSS JOIN LATERAL shopper_status(d.start_date - 1)` runs the at-risk rule once for each mailing, on the day before it starts.
- `LEFT JOIN campaigns`: if there is a match, the shopper was mailed.
- `s.status < '3'` keeps "1. High risk" and "2. Medium risk", because the text starts with the number.
- The result has 1,203 rows: 782 mailed, 421 not mailed. It covers 969 different shoppers, because one shopper can be at risk before more than one mailing.

### First look

| mailed | shoppers | avg_spend_before | avg_spend_last_8w | avg_spend_next_8w | next_pct_of_before | used_coupon_pct |
|---|---:|---:|---:|---:|---:|---:|
| f | 421 | 305.66 | 135.17 | 187.53 | 61.4 | 0.0 |
| t | 782 | 470.48 | 230.10 | 320.77 | 68.2 | 11.3 |

Mailed shoppers kept 68.2%, the others 61.4%. But look at `avg_spend_before`: $470.48 against $305.66. **The store mailed bigger shoppers.** So the two groups were different from the start. That is **selection bias**.

### A fairer look: spend bands

Shoppers are split into four equal bands by earlier spend, and compared only inside the same band.

| spend_band | mailed | shoppers | avg_spend_before | next_pct_of_before |
|---:|---|---:|---:|---:|
| 1 | f | 177 | 121.98 | 78.8 |
| 1 | t | 124 | 135.44 | 83.3 |
| 2 | f | 114 | 255.35 | 70.2 |
| 2 | t | 187 | 258.82 | 75.2 |
| 3 | f | 77 | 420.10 | 56.1 |
| 3 | t | 224 | 426.13 | 67.5 |
| 4 | f | 53 | 861.01 | 51.2 |
| 4 | t | 247 | 839.14 | 65.6 |

In every band the mailed shoppers kept more. The gap is small for small spenders (83.3% against 78.8%) and larger for big ones (65.6% against 51.2%). Band 1 covers $51 to $190 in 8 weeks, and band 4 starts at $535.

### How sure is it? (Python)

SQL gives one number. How much could it move by chance? The script answers with a **bootstrap**:

1. Work out the gap inside each band, then take the average of the four gaps, weighted by the money in each band.
2. Draw 969 shoppers at random from the 969, with repeats allowed. Some come twice, some not at all. Work out the gap again.
3. Do this 2,000 times.
4. The middle 95% of the 2,000 results is the range.

Whole **shoppers** are drawn, not rows, because rows of the same person are not independent.

`np.random.default_rng(42)` fixes the random numbers, so anyone who runs it gets the same result.

| period | gap_points | low_95 | high_95 |
|---|---:|---:|---:|
| 8 weeks after the mailing | 11.4 | 5.5 | 17.7 |
| 8 weeks before the mailing | 3.1 | -0.2 | 6.6 |

- **After the mailing:** mailed shoppers kept 11.4 points more, with a range of 5.5 to 17.7. Zero is outside the range, so chance alone is an unlikely reason.
- **Before the mailing:** the same gap was already 3.1 points (range -0.2 to 6.6). In a perfectly fair comparison it would be about zero. So part of the 11.4 was there before any coupon arrived.

This second line is a **check of the method itself**. It is honest to show it.

### The conclusion

The mailing and better spending go together. The project **does not prove** that the mailing caused it. The store may have chosen shoppers for reasons that are not in the data. Only a random test can prove it: pick at-risk shoppers, mail a random half (or leave out a random fifth), and compare after 8 weeks.

Also note that only 11.3% of the mailed at-risk shoppers used a coupon. So even if mailings work, most people ignore them.

## 14. Step 9: export for Power BI

**File:** `sql/09_export_for_power_bi.sql`. It writes five CSV files.

| File | One row is | Rows |
|---|---|---:|
| dim_date.csv | one day of 2017 | 365 |
| dim_shopper.csv | one shopper, with group, risk status and details | 2,467 |
| fact_visits.csv | one shopper on one day | 119,383 |
| fact_department_month.csv | one shopper, one department, one month | 131,929 |
| fact_coupon_test.csv | one at-risk shopper at one mailing | 1,203 |

**Why not load all 1.4 million lines?** The page never shows single products. Smaller tables make the report faster, and the files are only 7.8 MB together.

`generate_series` builds one row for each day of the year. A date table must have **every** day, even days without sales, or the time functions in Power BI give wrong results.

Shoppers who are not regular get the status "5. Not a regular", so that they stay in the totals.

## 15. The Power BI model, measures and page

> Reminder: this part has been written and checked as files. It has not been opened in Power BI Desktop yet.

### Relationships

```
dim_date    1 ---- * fact_visits             (date)
dim_date    1 ---- * fact_department_month   (date)
dim_shopper 1 ---- * fact_visits             (household_id)
dim_shopper 1 ---- * fact_department_month   (household_id)
dim_shopper 1 ---- * fact_coupon_test        (household_id)
```

All are one-to-many, and filters flow from the dimension to the fact. Choose a shopper group on the page, and visits, departments and the coupon table all follow.

### How the files are read (Power Query)

Each table has a short query with three steps: read the CSV (`Csv.Document`), use the first row as headers (`Table.PromoteHeaders`), and set the type of each column (`Table.TransformColumnTypes`). The folder is a **parameter** called `DataFolder`, so on another computer only one value has to change.

### Settings that are easy to miss

- `dim_date` is marked as the date table. `DATEADD` needs that.
- Month names are sorted by month number. Without this, April would come first.
- Number columns in the fact tables are hidden. Report users should use the measures and not drag a raw column.

### Every measure

**In dim_shopper**

```dax
Regular shoppers = CALCULATE(COUNTROWS(dim_shopper), dim_shopper[risk_status] <> "5. Not a regular")
```
Counts the rows of the shopper table, but only those with a regular status. `<>` means "not equal". Expected: 1,479.

```dax
At-risk shoppers = CALCULATE(COUNTROWS(dim_shopper), dim_shopper[risk_status] IN {"1. High risk", "2. Medium risk"})
```
The same count for two statuses. `IN {...}` is a short way to write "this or that". Expected: 395.

```dax
At-risk % = DIVIDE([At-risk shoppers], [Regular shoppers])
```
`DIVIDE` returns empty when the bottom is zero. A plain `/` would show an error. Expected: 26.7%.

```dax
Drop in spend = CALCULATE(SUM(dim_shopper[spend_before]) - SUM(dim_shopper[spend_last_8w]), dim_shopper[risk_status] IN {"1. High risk", "2. Medium risk"})
```
Money before minus money now, only for at-risk shoppers. Expected: $77,540.

**In fact_visits**

```dax
Sales = SUM(fact_visits[sales])
```
```dax
Shoppers = DISTINCTCOUNT(fact_visits[household_id])
```
`DISTINCTCOUNT` counts each shopper once. `COUNTROWS` would count visit days. Expected for the year: 2,467.

```dax
Baskets = SUM(fact_visits[baskets])
```
```dax
Spend per basket = DIVIDE([Sales], [Baskets])
```
Total money divided by total baskets. It does **not** average the baskets of each day, because a quiet day would then count as much as a busy one. Expected: $29.81.

```dax
Spend per shopper = DIVIDE([Sales], [Shoppers])
```
```dax
Sales last month = CALCULATE([Sales], DATEADD(dim_date[date], -1, MONTH))
```
`CALCULATE` works out a measure with a changed filter. `DATEADD` moves the dates back one month.

```dax
Sales change % = DIVIDE([Sales] - [Sales last month], [Sales last month])
```
Use it with month on the axis. Expected for December: 10.2%.

```dax
Sales share % = DIVIDE([Sales], CALCULATE([Sales], ALLSELECTED(dim_shopper)))
```
`ALLSELECTED` removes the filter of a single bar but keeps the filters that the reader chose. So the bars always add up to 100%.

**In fact_department_month**

```dax
Department sales = SUM(fact_department_month[sales])
```
The same money as Sales, but it can be split by department. Expected total: $4,210,212, equal to Sales. That is a good check of the model. This measure is in the model for further pages. The current page does not show it.

**In fact_coupon_test**

```dax
Spend kept % = DIVIDE(SUM(fact_coupon_test[spend_next_8w]), SUM(fact_coupon_test[spend_before]))
```
Sum divided by sum. If you averaged each shopper's percentage, a $50 shopper would count as much as a $2,800 one.

```dax
Used the coupon % = DIVIDE(SUM(fact_coupon_test[used_coupon]), COUNTROWS(fact_coupon_test))
```
`used_coupon` is 0 or 1, so the sum is the number of users. This one is also not on the page yet.

### The page

| Part | What it shows | Why this kind of chart |
|---|---|---|
| Two lists on top | Choose a shopper group or a month | Lets the reader ask their own question |
| Five cards | Sales, spend per basket, regular shoppers, % at risk, drop in spend | The answer in five seconds |
| Columns | Sales by month | Time goes from left to right |
| Bars | Shoppers by risk status | Long labels read best on horizontal bars |
| Bars | Share of sales by shopper group | Compares sizes. A pie with six slices is hard to read |
| Pairs of columns | Spend kept, mailed against not mailed, by band | Two groups side by side. The subtitle warns that it is not proof |
| Table | Whom to contact first | Turns the page into an action |

**Note on filters:** risk status is fixed at 31 December 2017. The month list changes sales, not the risk status.

## 16. How the numbers were checked

1. **Money check:** raw total = kept + left out, to the cent.
2. **Row count** against the number that the package states.
3. **Second method:** the at-risk counts for 30 June 2017 (114 and 277) were first worked out in Python with separate code. SQL gave the same numbers.
4. **Same money, two tables:** visits and department months both add up to $4,210,212.
5. **Rerun from zero:** everything was run again in a new, empty database from the zipped files. All output files came out identical.
6. **Expected values:** 16 values for Power BI were worked out in Python from the exported files.

## 17. What the business should do

1. Contact the 119 high-risk shoppers first, starting with the biggest drop.
2. In the next mailing, choose a random fifth of at-risk shoppers and send them nothing. Compare after 8 weeks.
3. Decide the coupon budget from that result.

**Why leave some people out on purpose?** Without a group that gets nothing, nobody can tell what would have happened anyway.

## 18. Limits, and what could come next

**Limits**

- One year only. A dip that comes back each year cannot be told apart from a real one.
- 31 December is a special date. The last 8 weeks include the holidays, when people usually spend more.
- The households are frequent shoppers of one US chain. The numbers do not describe all shoppers, or Indian stores.
- The limits (30%, 8 weeks, 10 visits, twice the gap) are choices. Other sensible values would give other counts.
- What shoppers buy at other stores is not in the data.

**Next steps that would improve it**

- Try 20% and 40% in place of 30%, and see which splits future spending better.
- Look at which departments an at-risk shopper stops buying first.
- With two years of data, compare with the same weeks a year earlier.

## 19. Questions people ask about this project

**What was the hardest part?** Deciding what "buying less" means, and being fair about the coupons. The SQL was easier than those two choices.

**Why 10 visits?** With fewer visits the usual gap is not reliable. Ten visit days give nine gaps.

**Why twice the usual gap?** People are often a few days late. Twice the gap is clearly unusual for that person. Being overdue alone is not counted as at risk, because the test showed that it is a weak signal.

**Is the average gap a good choice?** It is simple. One long holiday can stretch it. The median would be steadier, and would be a fair improvement.

**What is the difference between WHERE and HAVING?** `WHERE` filters rows before grouping. `HAVING` filters groups after it.

**What is the difference between a window function and GROUP BY?** `GROUP BY` returns one row per group. A window function keeps all rows and adds the group result to each.

**Why EXISTS and not a join for coupon use?** A join would repeat a household for each coupon used and count it several times.

**Why not say that coupons work?** Because the store picked the people. Bigger spenders were mailed more, and the mailed group was already ahead by about 3 points before the mailing.

**What does the 95% range tell you?** That the gap is probably between 5.5 and 17.7 points if the comparison is fair. It covers chance only. It does not cover the unfair choice of people.

**How would this run in a real company?** Schedule the SQL every week with today's date in the function, refresh the report, and give the list to the loyalty team.

**What would you do with more data?** Use two or three years, add online orders, and run the random test.

**Could a machine learning model do better?** Perhaps a little. The rule is already tested, and everybody can understand it. A model would have to beat the rule on the same past dates to be worth it.

**How long does it take to run?** Under a minute when it was run for this project. A slower laptop may need a few minutes.

**Can the names of the shoppers be seen?** No. The data has only numbers for households.

## 20. Numbers to remember

| Number | What it is |
|---:|---|
| 1,469,307 | purchase lines |
| 2,469 / 2,467 | households in the data / households that bought groceries |
| $4.21 million | grocery sales in 2017 |
| 53.6% | share of sales from the top fifth of shoppers |
| about 96% | shoppers who come back in the next quarter |
| 1,479 | regular shoppers on 31 December 2017 |
| 395 (26.7%) | at risk: 119 high, 276 medium |
| $77,540 | drop in their spend in 8 weeks |
| 53% to 58% | what high-risk shoppers spent later, compared with their earlier level |
| 68.2% / 61.4% | spend kept, mailed / not mailed |
| 11.4 points (5.5 to 17.7) | gap inside equal spend bands |
| 3.1 points | gap that existed before the mailing |
