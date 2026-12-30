# Did the shop really get better?

A personal product analysis project on 885,129 real clicks from an online electronics shop. Tools: SQL (DuckDB), Python, Power BI.

## What I found

| Question | Answer |
|---|---|
| Did revenue grow? | Yes, a lot. It went from **$1.36M** in October and November to **$2.84M** in January and February (+109%). |
| Did the shop get better? | Mostly no. **Video cards made all the growth** ($0.30M to $1.91M). Everything else fell 12%, because 22% fewer visits came for it. |
| Did people buy more often? | The buying rate rose from 4.45% to 5.54% of visits. About **70% of that rise is mix**: more visits were for video cards, which always sold better. |
| Where do people stop? | Only **8.4%** of visits add something to the cart. Half of those carts are bought. |
| Which carts get lost? | Expensive ones. Carts that start with a product of $300 or more are bought **42.8%** of the time, against 54.9% under $25. |
| Do lost carts come back? | Rarely. **10%** of people who left a cart bought within 7 days. |

![Dashboard preview](powerbi/dashboard_preview.png)

*The picture is a preview drawn in Python. The Power BI file is in `powerbi`.*

## What I would tell the product team

1. **Do not call January a success of the site.** Report video cards on their own line from now on. If their supply or price changes, revenue can fall as fast as it rose.
2. **Find out why other visits fell by 22%.** The data has no traffic source, so the marketing team has to answer this one.
3. **Work on expensive carts first.** A 2 point better cart-to-purchase rate was worth about **$100,000** in January and February together.
4. **Fix the tracking.** 16% of buying visits in February have no "add to cart" event. See `docs/tracking_plan.md`.

## The data

- 24 September 2020 to 28 February 2021. One row is one action: a view, a cart or a purchase.
- Collected by REES46 and shared on Kaggle by Michael Kechinov as "eCommerce events history in electronics store". I read a copy from the GitHub project `everyinfra/ecommerce-electronics-user-events-dataset`.
- **The raw file is not in this folder**, because I could not find an open licence for it. `get_data.py` downloads it for you (17 MB).

## How it works

| Step | File | What it does |
|---|---|---|
| 1 to 2 | `sql/01_load.sql`, `sql/02_quality_checks.sql` | Sets the types, then counts what is wrong |
| 3 to 4 | `sql/03_clean_events.sql`, `sql/04_visits.sql` | Removes copies, turns clicks into one row per visit |
| 5 | `sql/05_funnel.sql` | Funnel, open and strict, by visit and by person, by group |
| 6 | `sql/06_what_changed.sql` | Why revenue doubled: parts, mix and rate |
| 7 | `sql/07_carts.sql` | Time to buy, lost carts, tracking gap, size of the prize |
| 8 | `python/rates_and_test_plan.py` | Ranges for each rate, and how long a test would take |
| 9 | `python/charts.py`, `python/power_bi_files.py` | Pictures, and tables for Power BI |

Read `FULL_PROJECT_EXPLAINED.md` for every step with its reason.

## Run it

1. `pip install -r requirements.txt`
2. `python get_data.py`
3. `python run_all.py` (about 20 seconds)
4. Open the dashboard with `powerbi/OPEN_IN_POWER_BI.md`.

If the download stops working, get `events.csv` from the Kaggle page above and save it as `data/raw/events.csv`. The code reads it too.

## What has and has not been run

- **Run on the real data:** all SQL, all Python, all outputs.
- **Checked but not opened:** the Power BI model loads without errors in Microsoft's own model library, and the report files match Microsoft's format. It has not been opened in Power BI Desktop.
- **Not run:** the BigQuery extra in `bigquery`. It needs your own Google account.

## Limits

- A visit belongs to the **first product seen**. Someone who starts on a printer and buys a video card counts under "Everything else".
- No product ever changes its price in the file, so it most likely stores one fixed price per product. Real price rises would not show.
- Quantity is not in the data. One purchase row is counted as one item.
- There is no device, city, traffic source, stock level or discount. So I can say **what** changed, but not fully **why**.
- Everything here is a comparison over time, not an experiment.
