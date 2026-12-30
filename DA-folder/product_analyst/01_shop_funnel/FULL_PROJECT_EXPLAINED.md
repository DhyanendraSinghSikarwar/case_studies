# Shop funnel: the full project explained

Everything about this project from start to end, in the order it was done, with the reason for each step. Read it with the code open beside it.

## Contents

1. The question
2. The data, column by column
3. How I planned it
4. Step by step through the SQL
5. Step by step through the Python
6. The Power BI model
7. Results, and how to read each one
8. Mistakes I avoided
9. Interview questions with answers
10. Words to know
11. One real visit, followed through the code
12. The main numbers, worked out by hand
13. Every table and column
14. Every output file
15. Every Power BI measure
16. How the numbers were checked
17. More questions people ask

---

## 1. The question

A shop owner sees revenue double and asks: "Our site is finally working, right?" A product analyst must answer three things:

- **What** changed? Visits, the share of people who buy, or the money per order?
- **Where** did it change? Everywhere, or in one corner?
- **What now?** Which step of the shop is worth fixing, and how would we know that a fix worked?

I chose this question because a doubled number looks like good news, and nobody checks good news. That is where an analyst adds the most.

## 2. The data, column by column

885,129 rows, 24 September 2020 to 28 February 2021. One row = one action by one person.

| Column | Meaning | Example | Watch out |
|---|---|---|---|
| `event_time` | When it happened, UTC | 2020-09-24 11:57:06 UTC | Comes as text with " UTC" at the end |
| `event_type` | `view`, `cart` or `purchase` | view | There is no "checkout" or "payment" event |
| `product_id` | The product | 1996170 | |
| `category_code` | Product type, from wide to narrow | computers.components.videocards | Empty in 236,219 rows (27%) |
| `brand` | Brand | msi | Often empty |
| `price` | Price in US dollars | 31.90 | Price of one item. There is no quantity |
| `user_id` | The person (really: the browser or account) | 1515915625519388267 | One person with two phones can be two ids |
| `user_session` | The visit | LJuJVLEjPT | 214 ids are shared by two or more people |

**Events, visits, people.** These are three levels. 885,129 events make 490,633 visits by 407,237 people. Most mistakes in funnel work come from mixing the levels, for example dividing purchase events by visits.

## 3. How I planned it

1. Write the question and the levels first. The main table must be **one row per visit**, because "did this visit end in a purchase?" is a question about visits.
2. Count problems before fixing them, and write down each decision.
3. Do the cleaning **once**, in one place. Every later query reads the clean table.
4. Answer from wide to narrow: whole funnel, then groups, then change over time, then carts.
5. Put a range on every rate that I compare.
6. End with what to do, what it is worth and how to test it.

**Why DuckDB?** It is a small database that installs with `pip` and needs no server. The SQL is almost the same as PostgreSQL and BigQuery: CTEs, window functions, FILTER, DATE_TRUNC.

## 4. Step by step through the SQL

### 01_load.sql: give every column its type

Everything arrives as text. I set the types here and nowhere else. `NULLIF(category_code, '')` turns an empty text into NULL, because `COUNT(category)` skips NULL but counts an empty text.

### 02_quality_checks.sql: know the problems

| Check | Result | What I did | Why |
|---|---|---|---|
| Exact copies of a row | 655 | Kept one of each | 649 are views, 3 are carts, 3 are purchases. A page that loads twice in one second is not two views |
| Rows with no visit id | 165 | Left out | They cannot be placed in a visit. 0.02% of rows |
| Visit ids shared by 2+ people | 214 | Made a new id from person + visit | Otherwise one person's view and another person's purchase look like one visit |
| Rows with no product type | 236,219 | Kept as "Not labelled" | Dropping 27% of the data would change every total |
| Prices of zero or less | 0 | Nothing | Good to know |
| Products whose price ever changes | 0 | Wrote it down as a limit | In five months, no product changes price even once. Real shops do change prices, so the file most likely stores one fixed price per product |

### 03_clean_events.sql: apply the decisions once

`SELECT DISTINCT` removes the copies. `user_id || '-' || user_session` builds the new visit id. `COALESCE(category, 'Not labelled')` gives the empty ones a name, so they show up in reports instead of vanishing.

### 04_visits.sql: from clicks to visits

This is the heart of the project. `GROUP BY visit_id` squeezes many actions into one row. The useful trick is `FILTER`:

```sql
MIN(event_time) FILTER (event_type = 'cart') AS first_cart
```

It means "the earliest time, looking only at cart rows". If there was no cart, the answer is NULL, and `first_cart IS NOT NULL` becomes "did they add to cart?".

- **Open steps** (`did_cart`): it happened at some point.
- **Strict steps** (`cart_after_view`): it happened after the step before. A purchase that comes before the cart in the log does not count as "cart, then purchase".
- **First product:** `ARG_MIN(category, ROW(event_time, product_id))` gives the category of the earliest row. The `product_id` breaks ties when two actions share a second. Without it, a few rows would land in a different group on each run, and the numbers would move.
- **Visit number:** `ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY started_at)` counts each person's visits.

### 05_funnel.sql: where people stop

**5a. Whole funnel.** 488,586 visits with a view, 41,257 then add to cart (8.44%), 20,708 then buy (4.24% of views, 50.19% of carts). `LAG` reads the step before, `FIRST_VALUE` reads the top step.

**5b. Per person.** 9.07% of people add to cart and 5.23% buy. These are higher than per visit, because one person can visit many times and needs to buy only once. Always say which one you mean.

**5c. Groups.** Same funnel by price, visit number and product type, for groups with at least 2,000 visits. Small groups jump around by chance.

### 06_what_changed.sql: why revenue doubled

Revenue = visits x buying rate x money per buying visit. `GROUPING SETS` gives the whole shop and each product group in one query.

| | Visits | Buying rate | Money per buying visit | Revenue |
|---|---|---|---|---|
| Whole shop, before | 203,218 | 4.45% | $150 | $1,358,810 |
| Whole shop, after | 185,551 | 5.54% | $276 | $2,842,343 |

Visits fell. The rate rose. The money per buying visit almost doubled. The last one is the clue: did prices rise, or did people buy other things? This file has one fixed price per product, so here the rise can only come from people buying **other things**. The split by product shows which: video cards. (If real prices rose too, this file cannot show it.)

**6b. Mix or rate.** The buying rate rose 1.10 points. Is that because each product sells better, or because more visits are for products that always sold well?

- **Mix part:** (new share of visits - old share) x old rate, added over the groups = **0.76 points**.
- **Rate part:** new share x (new rate - old rate), added over the groups = **0.34 points**.

So about 70% is mix. This split comes up in many product analyst interviews. Practise it by hand with two groups.

### 07_carts.sql: carts, tracking and money

- **7a. Time.** Half of the people who buy do it within 1.6 minutes of the cart. Most decisions are quick, so a reminder a day later reaches people who have already decided.
- **7b. Lost carts.** 22.2% visit again within 7 days, 10.3% buy. I left out carts from the last week of data, because they had not had 7 days yet. Counting them would make the rate look too low.
- **7c. Tracking gap.** 14% to 16% of buying visits have no cart event. Either there is a "buy now" button or events get lost. I report it and do not hide it: the cart-to-purchase rate only uses visits that have a cart event.
- **7d. Size of the prize.** 2% of 17,886 cart visits = 358 more orders, about $102,000 in two months. This assumes that the extra orders are as large as the usual ones, which may be too kind.

## 5. Step by step through the Python

**rates_and_test_plan.py**

- `rate_difference` puts a 95% range on the change of a rate. Example: for everything except video cards, the buying rate rose 0.15 points, range 0.01 to 0.29. That is barely clear of zero, so I call it "almost the same".
- `people_per_group` gives the visits a test needs. The formula: (1.96 + 0.84)^2 x (p0(1-p0) + p1(1-p1)) / lift^2. 1.96 stands for a 5% false alarm rate, 0.84 for an 80% chance to notice a real rise. Halve the lift and you need four times the visits.

**charts.py** draws three pictures. Each has one message in the title, and no second axis.

**power_bi_files.py** writes one fact table with counts and sums per day and group, two small tables, and a list of expected values to compare with.

## 6. The Power BI model

- `fact_daily`: one row per day, product group, product type, price band and visit type. 11,531 rows instead of 885,129, so it is fast.
- `dim_date`: the calendar, with month and period. Linked to the fact table by date.
- `dim_step`: three rows, not linked, used only to draw the funnel.

I store counts and sums, never rates. You can add counts over days. You cannot average rates over days.

## 7. Results, and how to read each one

| Result | Say it like this | Do not say |
|---|---|---|
| Video cards +547%, everything else -12% | "All growth came from one product type" | "The new site doubled sales" |
| 0.76 of 1.10 points is mix | "Most of the better rate is a different mix of visits" | "People buy more often now" |
| Carts from $300: 42.8% bought | "Expensive carts are lost more often" | "High prices make people leave". People who start on expensive products differ in many ways |
| Second visits buy 12% of the time, first visits 3.8% | "People who come back buy more often" | "If we make people come back, they will buy". Those who come back were already interested |

## 8. Mistakes I avoided

1. **Averaging rates.** The average of daily rates is not the total rate.
2. **Counting events as orders.** One order with three products is three purchase rows.
3. **Comparing unequal periods without care.** 61 days against 59 days. Per day, everything else fell 9%, not 12%. I say "12% less revenue in the period" and know the per-day number.
4. **Trusting the last week** for things that need 7 days to happen.
5. **Stopping at the first good story.** "The buying rate rose" was true and misleading.

## 9. Interview questions with answers

**Walk me through the project in one minute.**
"An electronics shop doubled its revenue in two months and I asked if the shop itself got better. I turned 885,000 clicks into 490,000 visits in SQL and built the funnel. Then I split the growth. All of it came from video cards. Everything else fell 12%, because fewer people came for it. The buying rate rose too, but 70% of that was mix. I suggested to report video cards separately, to work on expensive carts and to fix a tracking gap, and I worked out that a test there needs about four weeks to see a 3 point gain."

**Why one row per visit?**
"The question is whether a visit ends in a purchase, so the visit is the unit. I also show it per person, which gives higher rates."

**What is the difference between an open and a strict funnel?**
"Open counts a step whenever it happened. Strict needs the right order. Here the gap is small for carts, 41,278 against 41,257. For purchases it is larger, 24,348 against 20,708, because many purchases have no cart event."

**How do you know that prices did not simply go up?**
"In this data I cannot rule it out. I checked, and no product ever changes its price in five months, so the file seems to store one fixed price. What I can say is that inside this data the growth comes from which products people bought, not from price changes."

**Why did video cards take off?**
"The data cannot tell me. There is no stock, campaign or traffic source. From outside we know that video cards were hard to get in that winter, so I would check that first."

**What would you do with one more week?**
"Get traffic source and device. Then I could say why other visits fell 22%."

**What did not work?**
"I wanted to see where in the checkout people leave. The shop does not record those steps. So I wrote a tracking plan instead."

## 10. Words to know

| Word | Meaning |
|---|---|
| Funnel | The steps to a goal, and how many people reach each one |
| Conversion rate | Reached the step divided by started |
| Session or visit | One stay on the site |
| Mix shift | The total changes because the groups change size, not because any group behaves differently |
| Guardrail | A number that must not get worse while you improve the main one |
| Instrumentation | Building the events into the app |

---

## 11. One real visit, followed through the code

This visit is in the data. It shows why the rules are needed.

| Time | Action | Product | Price |
|---|---|---|---|
| 11:18:35 | view | 1163885 | $43.57 |
| 11:19:05 | cart | 1163885 | $43.57 |
| 11:30:47 | view | 1163885 | $43.57 |
| 11:31:14 | view | 1250472 | $43.71 |
| 11:31:44 | view | 1163885 | $43.57 |
| 11:34:06 | cart | 1163885 | $43.57 |
| 11:35:00 | purchase | 1163885 | $43.57 |
| 11:41:51 | view | 1163885 | $43.57 |

What `04_visits.sql` makes of these eight rows:

| Column | Value | Why |
|---|---|---|
| `first_view` | 11:18:35 | Earliest view |
| `first_cart` | 11:19:05 | Earliest cart, though there are two |
| `first_purchase` | 11:35:00 | |
| `cart_after_view` | true | 11:19:05 is later than 11:18:35 |
| `buy_after_cart` | true | 11:35:00 is later than 11:19:05 |
| `products_viewed` | 2 | Two different products, though there are five view rows |
| `revenue` | 43.57 | Sum of purchase rows |
| `price_band` | 2. $25 to $99 | From the first product |

The person put the product in the cart, went away for 11 minutes, looked at another one, came back and bought. A funnel hides this. If you want to see such paths, look at single visits from time to time. It is a good habit.

## 12. The main numbers, worked out by hand

**Mix and rate.** Start with these counts:

| | Visits before | Buying visits before | Visits after | Buying visits after |
|---|---|---|---|---|
| Video cards | 5,480 | 535 | 30,766 | 3,397 |
| Everything else | 197,738 | 8,499 | 154,785 | 6,885 |
| Total | 203,218 | 9,034 | 185,551 | 10,282 |

1. Buying rates. Video cards: 535 / 5,480 = 9.76%, then 3,397 / 30,766 = 11.04%. Everything else: 4.30%, then 4.45%. Total: 4.445%, then 5.541%.
2. Share of visits. Video cards: 5,480 / 203,218 = 2.70%, then 30,766 / 185,551 = 16.58%. The share grew by 13.88 points, and the share of everything else fell by the same 13.88 points.
3. Mix part: 0.1388 x 9.76 - 0.1388 x 4.30 = 0.1388 x 5.46 = **0.76 points**.
4. Rate part: 0.1658 x (11.04 - 9.76) + 0.8342 x (4.45 - 4.30) = 0.212 + 0.125 = **0.34 points**.
5. Check: 0.76 + 0.34 = 1.10 = 5.541 - 4.445. The two parts must add up to the whole change. If they do not, there is a mistake.

**The range of a change.** Buying rate of everything else: 4.298% to 4.448%, a rise of 0.150 points.

1. Noise of the first rate: 0.04298 x 0.95702 / 197,738 = 0.000000208
2. Noise of the second: 0.04448 x 0.95552 / 154,785 = 0.000000275
3. Add them and take the square root: 0.000695
4. Times 1.96: 0.00136, which is 0.136 points
5. Range: 0.150 - 0.136 = **0.01** to 0.150 + 0.136 = **0.29** points

The range does not touch zero, but almost. The rise is probably real, and too small to matter.

**The size of the test.** Cart-to-purchase is 48.6%, and we want to notice 51.6%.

1. 0.486 x 0.514 = 0.2498 and 0.516 x 0.484 = 0.2497. Together 0.4995.
2. (1.96 + 0.84)^2 = 7.85
3. 7.85 x 0.4995 / 0.03^2 = about **4,357** cart visits per group
4. Two groups: 8,714. At 2,158 a week that is **4 weeks**.

## 13. Every table and column

**`visits`**, one row per visit, 490,633 rows:

| Column | Meaning |
|---|---|
| `visit_id`, `user_id` | Who and which visit |
| `started_at` | Time of the first action |
| `first_view`, `first_cart`, `first_purchase`, `last_purchase` | Times. Empty if it did not happen |
| `products_viewed` | Number of different products looked at |
| `revenue` | Sum of the prices of purchase rows. Empty if nothing was bought |
| `first_category`, `first_price` | Of the first product in the visit |
| `did_view`, `did_cart`, `did_buy` | Open steps |
| `cart_after_view`, `buy_after_cart` | Strict steps |
| `visit_no` | 1 = first visit of this person in the file |
| `period` | Sep (part month), Oct to Nov, Dec, Jan to Feb |
| `product_group` | Video cards or Everything else |
| `price_band` | Four bands by the price of the first product |

"First visit" means first visit **in this file**. Someone who shopped there in August looks new in September. So the numbers for new people are a little mixed at the start.

## 14. Every output file

| File | What it answers |
|---|---|
| `quality_checks.csv` | What is wrong with the data, and what I did about it |
| `q05a_funnel.csv` | Whole funnel, open and strict |
| `q05b_funnel_per_person.csv` | The same per person |
| `q05c_segments.csv` | Funnel by price band, visit number, product type |
| `q06a_drivers.csv` | Visits, rates, money, before and after |
| `q06b_mix_or_rate.csv` | How much of the better rate is mix |
| `q06c_weekly.csv` | Each week, for the line chart |
| `q07a_time.csv` | Minutes between the steps |
| `q07b_left_carts.csv` | What people do in the 7 days after they leave a cart |
| `q07c_tracking_gap.csv` | Purchases with no cart event, by month |
| `q07d_size_of_prize.csv` | What 2 more points would bring |
| `q08a_rate_changes.csv` | Each change with its range |
| `q08b_test_length.csv` | Weeks needed for a test |

## 15. Every Power BI measure

| Measure | How it is built | Why like this |
|---|---|---|
| Visits, Cart visits, Buying visits, Revenue | `SUM` of a column | The base for everything else |
| Cart rate | Cart visits / Visits, with `DIVIDE` | `DIVIDE` returns blank and not an error when the bottom is zero |
| Buy rate | Buying visits / Visits | |
| Cart to buy rate | Visits with cart and purchase / Cart visits | Purchases with no cart event are left out, or the rate would be too high |
| Revenue per buying visit | Revenue / Buying visits | |
| Revenue Oct to Nov, Revenue Jan to Feb | `CALCULATE` with `REMOVEFILTERS(dim_date)` | The comparison stays fixed when someone picks a month |
| Revenue change % | (Jan to Feb - Oct to Nov) / Oct to Nov | |
| Buy rate Oct to Nov, Buy rate Jan to Feb | The same idea for the rate | |
| Visits at step | `SWITCH` on the step number | One chart shows three measures |
| Step as % of visits | Visits at step / Visits | |

The page has a title, two slicers (product group, month), five cards, revenue by month, the funnel, cart-to-purchase by price, and a table with before and after.

## 16. How the numbers were checked

1. The whole project was run again in an empty folder, with a fresh download and an older version of DuckDB. All output files were identical.
2. The two product groups add up to the whole shop, and mix plus rate add up to the total change.
3. The totals in the Power BI tables are the same as in the SQL results (`powerbi/expected_values.csv`).
4. The Power BI model was loaded by Microsoft's own model library without errors. **It was not opened in Power BI Desktop.**

## 17. More questions people ask

**What is a CTE, and where did you use one?**
"A named step at the top of a query, written with WITH. In `04_visits.sql` the first step squeezes clicks into visits, and the second adds flags. It reads from top to bottom, and I can test each step alone."

**What is the difference between ROW_NUMBER, RANK and DENSE_RANK?**
"ROW_NUMBER gives 1, 2, 3 even for ties. RANK gives 1, 1, 3. DENSE_RANK gives 1, 1, 2. For the visit number I need ROW_NUMBER, because every visit needs its own number."

**WHERE or HAVING?**
"WHERE filters rows before grouping. HAVING filters groups after it. I use HAVING COUNT(*) >= 2000 to hide small groups."

**Why did you not just remove rows with no category?**
"They are 27% of the rows and bring about 10% of the revenue. Removing them would hide a tenth of the business. I show them as 'Not labelled'."

**Someone says the funnel should start with 'home page visits'. What do you say?**
"I agree that it would be better. The data starts at the product page, so my first step is already a deep one. I say this in the limits."

**How would you automate this?**
"Run the SQL files every morning in order, stop if a quality check is outside its usual range, and refresh Power BI after that. The steps are already separate files, so they fit a scheduler or dbt."
