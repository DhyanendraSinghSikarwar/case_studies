# SQL sessions

From basic to advanced. Your book is [Book 3](../../interviews/Book3_SQL). On LeetCode, choose PostgreSQL. The answers linked here are for PostgreSQL too.

[How to use these sessions, and the order to follow](README.md)

| Session | Topic | Length | When |
| --- | --- | --- | --- |
| [1](#sql-session-1-filters-order-and-missing-values) | Filters, order and missing values | 60 min | Must do before you apply |
| [2](#sql-session-2-group-count-and-having) | Group, count and HAVING | 60 min | Must do before you apply |
| [3](#sql-session-3-case-and-rates) | CASE and rates | 60 min | Must do before you apply |
| [4](#sql-session-4-joins-1-inner-left-and-missing-rows) | Joins 1: inner, left and missing rows | 60 min | Must do before you apply |
| [5](#sql-session-5-joins-2-self-joins-zeros-and-double-counting) | Joins 2: self joins, zeros and double counting | 60 min | Must do before you apply |
| [6](#sql-session-6-joins-3-pairs-and-bought-everything-questions) | Joins 3: pairs and bought-everything questions | 75 min | Must do before you apply |
| [7](#sql-session-7-subqueries-and-ctes) | Subqueries and CTEs | 60 min | Must do before you apply |
| [8](#sql-session-8-window-functions-1-ranking) | Window functions 1: ranking | 60 min | Must do before you apply |
| [9](#sql-session-9-window-functions-2-top-n-per-group-and-medians) | Window functions 2: top N per group and medians | 60 min | Must do before you apply |
| [10](#sql-session-10-running-totals-and-moving-averages) | Running totals and moving averages | 60 min | Must do before you apply |
| [11](#sql-session-11-lag-lead-and-growth) | LAG, LEAD and growth | 60 min | Must do before you apply |
| [12](#sql-session-12-dates-retention-and-cohorts) | Dates, retention and cohorts | 75 min | Must do before you apply |
| [13](#sql-session-13-streaks-and-gaps) | Streaks and gaps | 45 min | Must do before you apply |
| [14](#sql-session-14-visits-overlaps-and-time-gaps) | Visits, overlaps and time gaps | 75 min | Must do before you apply |
| [15](#sql-session-15-funnels-and-product-metrics) | Funnels and product metrics | 60 min | Must do before you apply |
| [16](#sql-session-16-text-cleaning-and-pivots) | Text, cleaning and pivots | 60 min | Must do before you apply |
| [17](#sql-session-17-timed-set-payments-and-fintech) | Timed set: payments and fintech | 75 min | Must do before you apply |
| [18](#sql-session-18-trees-managers-and-generated-numbers) | Trees, managers and generated numbers | 45 min | For the long-term plan |
| [19](#sql-session-19-slow-queries-and-indexes) | Slow queries and indexes | 45 min | For the long-term plan |
| [20](#sql-session-20-timed-set-e-commerce) | Timed set: e-commerce | 75 min | For the long-term plan |
| [21](#sql-session-21-timed-set-large-product-companies) | Timed set: large product companies | 75 min | For the long-term plan |

## SQL session 1: Filters, order and missing values

**Length:** 60 min · **When:** must do before you apply

**Topics:** How a query runs, step by step; AND and OR together; NULL in comparisons; COALESCE and NULLIF.

**1. Your book first**

- **[Book 3, Part 1](../../interviews/Book3_SQL/Book3_SQL_Part01.md), questions 7, 4, 14, 15**
  - Q7: Explain the logical order of execution of a SELECT statement
  - Q4: How does NULL behave in comparisons
  - Q14: AND/OR precedence and the filters IN, BETWEEN and LIKE
  - Q15: What do COALESCE and NULLIF do

**2. Then on the sites**

1. **LeetCode 584:** [Find Customer Referee](https://leetcode.com/problems/find-customer-referee/) · easy · NULL in a comparison
2. **HackerRank:** [Weather Observation Station 12](https://www.hackerrank.com/challenges/weather-observation-station-12/problem) · easy · text patterns, and repeats removed
3. **HackerRank:** [Higher Than 75 Marks](https://www.hackerrank.com/challenges/more-than-75-marks/problem) · easy · sorting by the last letters of a name
4. **DataLemur:** [Unfinished Parts](https://datalemur.com/questions/tesla-unfinished-parts) · easy · list parts that started assembly but have no finish date · Company: Tesla (DataLemur's label) · [answer 3](../interview_practice/02_SQL.md#tesla-unfinished-parts)

**If time is left**

- **StrataScratch 2168:** [Users Missing Phone Numbers](https://platform.stratascratch.com/coding/2168-users-missing-phone-numbers) · easy · finding blanks · Company: Meta and others (StrataScratch's label)

## SQL session 2: Group, count and HAVING

**Length:** 60 min · **When:** must do before you apply

**Topics:** GROUP BY; COUNT of rows, values and distinct values; WHERE against HAVING; empty results.

**1. Your book first**

- **[Book 3, Part 1](../../interviews/Book3_SQL/Book3_SQL_Part01.md), questions 1, 3, 8, 25**
  - Q1: What is the difference between WHERE and HAVING
  - Q3: Explain COUNT
  - Q8: Find all customers who placed more than 2 orders in 2025 and show their order …
  - Q25: Aggregates over an empty set

**2. Then on the sites**

1. **DataLemur:** [Histogram of Tweets](https://datalemur.com/questions/sql-histogram-tweets) · easy · count how many users posted 1 tweet, 2 tweets and so on in 2022 · Company: Twitter (DataLemur's label) · [answer 4](../interview_practice/02_SQL.md#sql-histogram-tweets)
2. **DataLemur:** [Data Science Skills](https://datalemur.com/questions/matching-skills) · easy · find candidates who have all three listed skills · Company: LinkedIn (DataLemur's label) · [answer 7](../interview_practice/02_SQL.md#matching-skills)
3. **DataLemur:** [Duplicate Job Listings](https://datalemur.com/questions/duplicate-job-listings) · easy · count companies that posted the same job twice · Company: LinkedIn (DataLemur's label) · [answer 11](../interview_practice/02_SQL.md#duplicate-job-listings)
4. **DataLemur:** [Average Review Ratings](https://datalemur.com/questions/sql-avg-review-ratings) · easy · average stars for each product and month · Company: Amazon (DataLemur's label) · [answer 5](../interview_practice/02_SQL.md#sql-avg-review-ratings)
5. **DataLemur:** [Teams Power Users](https://datalemur.com/questions/teams-power-users) · easy · find the two people who sent the most messages in August 2022 · Company: Microsoft (DataLemur's label) · [answer 6](../interview_practice/02_SQL.md#teams-power-users)

**If time is left**

- **HackerRank:** [The Blunder](https://www.hackerrank.com/challenges/the-blunder/problem) · easy · rounding, and changing text to a number

## SQL session 3: CASE and rates

**Length:** 60 min · **When:** must do before you apply

**Topics:** CASE inside SUM and COUNT; shares and percentages; division by zero; buckets.

**1. Your book first**

- **[Book 3, Part 1](../../interviews/Book3_SQL/Book3_SQL_Part01.md), questions 2, 18, 23**
  - Q2: Conditional aggregation
  - Q18: Group by a CASE bucket
  - Q23: Three ways to count a condition
- **[Book 3, Part 10](../../interviews/Book3_SQL/Book3_SQL_Part10.md), question 2**
  - Q2: NULL inside CASE

**2. Then on the sites**

1. **DataLemur:** [Final Account Balance](https://datalemur.com/questions/final-account-balance) · easy · deposits add money, withdrawals remove it. Give each account's balance · Company: PayPal (DataLemur's label) · [answer 14](../interview_practice/02_SQL.md#final-account-balance)
2. **DataLemur:** [App Click-through Rate (CTR)](https://datalemur.com/questions/click-through-rate) · easy · clicks divided by impressions for each app in 2022 · Company: Facebook (DataLemur's label) · [answer 16](../interview_practice/02_SQL.md#click-through-rate)
3. **LeetCode 1193:** [Monthly Transactions I](https://leetcode.com/problems/monthly-transactions-i/) · medium · count and total of all and of approved transactions, per month and country · [answer 18](../interview_practice/02_SQL.md#monthly-transactions-i)

**If time is left**

- **StrataScratch 9781:** [Processed Ticket Rate By Type](https://platform.stratascratch.com/coding/9781-find-the-rate-of-processed-tickets-for-each-type) · medium · a rate for each type · Company: Meta (StrataScratch's label)
- **LeetCode 1907:** [Count Salary Categories](https://leetcode.com/problems/count-salary-categories/) · medium · count accounts in three income bands, showing 0 for an empty band · [answer 19](../interview_practice/02_SQL.md#count-salary-categories)

## SQL session 4: Joins 1: inner, left and missing rows

**Length:** 60 min · **When:** must do before you apply

**Topics:** Join types; ON against WHERE in a left join; rows with no match; UNION against UNION ALL.

**1. Your book first**

- **[Book 3, Part 2](../../interviews/Book3_SQL/Book3_SQL_Part02.md), questions 4, 1, 3, 8**
  - Q4: Explain INNER, LEFT, RIGHT, FULL OUTER and CROSS joins
  - Q1: ON versus WHERE with a LEFT JOIN
  - Q3: Anti-join, the everyday case
  - Q8: UNION versus UNION ALL versus JOIN

**2. Then on the sites**

1. **DataLemur:** [Page With No Likes](https://datalemur.com/questions/sql-page-with-no-likes) · easy · find pages nobody liked · Company: Facebook (DataLemur's label); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (asked as customers who bought A but not B); [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions) (asked as customers who did not buy) · [answer 21](../interview_practice/02_SQL.md#sql-page-with-no-likes)
2. **LeetCode 577:** [Employee Bonus](https://leetcode.com/problems/employee-bonus/) · easy · list employees with a bonus below 1000, including those with none · [answer 24](../interview_practice/02_SQL.md#employee-bonus)
3. **LeetCode 197:** [Rising Temperature](https://leetcode.com/problems/rising-temperature/) · easy · find days warmer than the day before · [answer 25](../interview_practice/02_SQL.md#rising-temperature)
4. **DataLemur:** [Cities With Completed Trades](https://datalemur.com/questions/completed-trades) · easy · top three cities by completed orders · Company: Robinhood (DataLemur's label); [Optum](https://dataford.io/interview-guides/optum/data-scientist) (asked as average claim cost by supplier) · [answer 27](../interview_practice/02_SQL.md#completed-trades)

**If time is left**

- **DataLemur:** [Second Day Confirmation](https://datalemur.com/questions/second-day-confirmation) · easy · find users who confirmed exactly one day after signing up · Company: TikTok (DataLemur's label) · [answer 28](../interview_practice/02_SQL.md#second-day-confirmation)

## SQL session 5: Joins 2: self joins, zeros and double counting

**Length:** 60 min · **When:** must do before you apply

**Topics:** Joining a table to itself; keeping zeros; why a join inflates a sum; checking row counts.

**1. Your book first**

- **[Book 3, Part 2](../../interviews/Book3_SQL/Book3_SQL_Part02.md), questions 9, 10, 2, 5**
  - Q9: Self join, the Employees Earning More Than Their Managers problem
  - Q10: Left join to build a complete list with zeros
  - Q2: Fan-out inflates SUM
  - Q5: Row count changed after adding a join

**2. Then on the sites**

1. **DataLemur:** [Well Paid Employees](https://datalemur.com/questions/sql-well-paid-employees) · easy · find employees who earn more than their manager · Company: FAANG (DataLemur's label); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (self join) · [answer 26](../interview_practice/02_SQL.md#sql-well-paid-employees)
2. **LeetCode 1251:** [Average Selling Price](https://leetcode.com/problems/average-selling-price/) · easy · average price per product when the price changes by date range · [answer 30](../interview_practice/02_SQL.md#average-selling-price)
3. **LeetCode 570:** [Managers with at Least 5 Direct Reports](https://leetcode.com/problems/managers-with-at-least-5-direct-reports/) · medium · find managers with five or more people under them · [answer 31](../interview_practice/02_SQL.md#managers-with-at-least-5-direct-reports)
4. **LeetCode 1934:** [Confirmation Rate](https://leetcode.com/problems/confirmation-rate/) · medium · share of confirmed messages per user, 0 for users with no messages · [answer 32](../interview_practice/02_SQL.md#confirmation-rate)

**If time is left**

- **LeetCode 1280:** [Students and Examinations](https://leetcode.com/problems/students-and-examinations/) · easy · show every student with every subject, and how often they sat the exam · [answer 29](../interview_practice/02_SQL.md#students-and-examinations)

## SQL session 6: Joins 3: pairs and bought-everything questions

**Length:** 75 min · **When:** must do before you apply

**Topics:** Pairs without repeats; A and B but not C; everyone who did all of a list; two child tables.

**1. Your book first**

- **[Book 3, Part 2](../../interviews/Book3_SQL/Book3_SQL_Part02.md), questions 15, 41, 6**
  - Q15: Customers who bought A and B but not C
  - Q41: Market-basket pairs with a self join
  - Q6: Two child tables, one parent
- **[Book 3, Part 3](../../interviews/Book3_SQL/Book3_SQL_Part03.md), question 22**
  - Q22: Customers who bought every product

**2. Then on the sites**

1. **LeetCode 1045:** [Customers Who Bought All Products](https://leetcode.com/problems/customers-who-bought-all-products/) · medium · find customers who bought every product in the catalogue · [answer 35](../interview_practice/02_SQL.md#customers-who-bought-all-products)
2. **PracHub:** [Find Most Co-Purchased Product Pairs](https://prachub.com/coding-questions/find-most-copurchased-product-pairs-in-sql) · medium · find which two products are most often bought in the same order · Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/data-manipulation-sql-python) · [answer 38](../interview_practice/02_SQL.md#find-most-copurchased-product-pairs-in-sql)
3. **LeetCode 262:** [Trips and Users](https://leetcode.com/problems/trips-and-users/) · hard · two joins to one table, then a rate

**If time is left**

- **HackerRank:** [Symmetric Pairs](https://www.hackerrank.com/challenges/symmetric-pairs/problem) · medium · pairs that mirror each other

## SQL session 7: Subqueries and CTEs

**Length:** 60 min · **When:** must do before you apply

**Topics:** Scalar and correlated subqueries; EXISTS against IN; the NOT IN trap with NULL; CTEs; deleting duplicates.

**1. Your book first**

- **[Book 3, Part 3](../../interviews/Book3_SQL/Book3_SQL_Part03.md), questions 7, 3, 4, 1**
  - Q7: CTE basics: write WITH syntax with a name, an optional column list and a body
  - Q3: Correlated subquery
  - Q4: EXISTS versus IN
  - Q1: The NOT IN NULL trap

**2. Then on the sites**

1. **LeetCode 176:** [Second Highest Salary](https://leetcode.com/problems/second-highest-salary/) · medium · find the second highest salary, or NULL if there is none · Reported: [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions); several analytics-firm and service-company reports, in [the interview notes in this repo](../../Interview_DA/research/interview_processes.md) · [answer 40](../interview_practice/02_SQL.md#second-highest-salary)
2. **LeetCode 184:** [Department Highest Salary](https://leetcode.com/problems/department-highest-salary/) · medium · find the best paid people in each department, ties included · Reported: service-company report, in [the interview notes in this repo](../../Interview_DA/research/interview_processes.md) · [answer 42](../interview_practice/02_SQL.md#department-highest-salary)
3. **LeetCode 196:** [Delete Duplicate Emails](https://leetcode.com/problems/delete-duplicate-emails/) · easy · delete repeats and keep the smallest id · Reported: [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (removing duplicates with ROW_NUMBER); [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions) · [answer 83](../interview_practice/02_SQL.md#delete-duplicate-emails)

**If time is left**

- **LeetCode 585:** [Investments in 2016](https://leetcode.com/problems/investments-in-2016/) · medium · add up policies that share a 2015 value but have a unique location · [answer 46](../interview_practice/02_SQL.md#investments-in-2016)
- **DataLemur:** [Swapped Food Delivery](https://datalemur.com/questions/sql-swapped-food-delivery) · medium · swap each pair of neighbouring rows. An odd last row stays · Company: Zomato (DataLemur's label) · [answer 48](../interview_practice/02_SQL.md#sql-swapped-food-delivery)

## SQL session 8: Window functions 1: ranking

**Length:** 60 min · **When:** must do before you apply

**Topics:** What a window is; ROW_NUMBER, RANK and DENSE_RANK; latest row per customer; Nth value.

**1. Your book first**

- **[Book 3, Part 4](../../interviews/Book3_SQL/Book3_SQL_Part04.md), questions 8, 2, 3, 14**
  - Q8: What is a window function
  - Q2: ROW_NUMBER versus RANK versus DENSE_RANK on ties
  - Q3: Deduplicate keeping the latest row per key
  - Q14: The Nth transaction per user

**2. Then on the sites**

1. **DataLemur:** [User's Third Transaction](https://datalemur.com/questions/sql-third-transaction) · medium · show each user's third transaction · Company: Uber (DataLemur's label) · [answer 49](../interview_practice/02_SQL.md#sql-third-transaction)
2. **LeetCode 177:** [Nth Highest Salary](https://leetcode.com/problems/nth-highest-salary/) · medium · the same for any N · Reported: [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions); Swiggy, fifth highest, in [the interview notes in this repo](../../Interview_DA/research/interview_processes.md) · [answer 41](../interview_practice/02_SQL.md#nth-highest-salary)
3. **DataLemur:** [Highest-Grossing Items](https://datalemur.com/questions/sql-highest-grossing) · medium · top two products by spend in each category in 2022 · Company: Amazon (DataLemur's label); [Pinterest, top 3 categories and top 3 users in each](https://prachub.com/coding-questions/top-3-pin-categories-by-engagement-and-the-top-3-users-in-each) · [answer 51](../interview_practice/02_SQL.md#sql-highest-grossing)

**If time is left**

- **StrataScratch 10159:** [Ranking Most Active Guests](https://platform.stratascratch.com/coding/10159-ranking-most-active-guests) · medium · ranking with ties · Company: Airbnb (StrataScratch's label)

## SQL session 9: Window functions 2: top N per group and medians

**Length:** 60 min · **When:** must do before you apply

**Topics:** Top N with ties; filtering on a window; best item per month; median per group.

**1. Your book first**

- **[Book 3, Part 4](../../interviews/Book3_SQL/Book3_SQL_Part04.md), questions 1, 7, 12, 30**
  - Q1: Top 3 salaries per department as rows
  - Q7: Why can't you use a window function in WHERE
  - Q12: Top product per category per month
  - Q30: Median per group using ROW_NUMBER and COUNT

**2. Then on the sites**

1. **LeetCode 185:** [Department Top Three Salaries](https://leetcode.com/problems/department-top-three-salaries/) · hard · everyone whose salary is in their department's top three values · Company: FAANG (DataLemur's label); Amazon Bengaluru, third highest salary per department, in [the interview notes in this repo](../../Interview_DA/research/interview_processes.md) · [answer 57](../interview_practice/02_SQL.md#department-top-three-salaries)
2. **StrataScratch 10172:** [Best Selling Item](https://platform.stratascratch.com/coding/10172-best-selling-item) · hard · best item in each month · Company: Best Buy and others (StrataScratch's label)

**If time is left**

- **PracHub:** [Median Salary Row for Each Company](https://prachub.com/coding-questions/return-the-median-salary-row-or-rows-for-each-company) · medium · return the middle salary row, or the two middle rows, per company · Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/data-manipulation-sql-python) · [answer 56](../interview_practice/02_SQL.md#return-the-median-salary-row-or-rows-for-each-company)
- **DataLemur:** [Histogram of Users and Purchases](https://datalemur.com/questions/histogram-users-purchases) · medium · how many products each user bought on their latest day · Company: Walmart (DataLemur's label) · [answer 54](../interview_practice/02_SQL.md#histogram-users-purchases)

## SQL session 10: Running totals and moving averages

**Length:** 60 min · **When:** must do before you apply

**Topics:** Frames; ROWS against RANGE; ties on the same date; balances; 3-day and 7-day averages.

**1. Your book first**

- **[Book 3, Part 5](../../interviews/Book3_SQL/Book3_SQL_Part05.md), questions 1, 3, 6, 9**
  - Q1: Running total basics
  - Q3: My running total is wrong with two orders on the same date
  - Q6: 3-day and 7-day moving average
  - Q9: Running balance for a bank account

**2. Then on the sites**

1. **DataLemur:** [Tweets' Rolling Averages](https://datalemur.com/questions/rolling-average-tweets) · medium · A 3-day moving average per user · Company: Twitter (DataLemur's label); [Optum](https://dataford.io/interview-guides/optum/data-scientist) (asked as a running 30-day average of claims) · [answer 58](../interview_practice/02_SQL.md#rolling-average-tweets)
2. **LeetCode 1204:** [Last Person to Fit in the Bus](https://leetcode.com/problems/last-person-to-fit-in-the-bus/) · medium · people board in order until the weight limit. Who is last? · Reported: [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions) (running totals); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (running totals) · [answer 59](../interview_practice/02_SQL.md#last-person-to-fit-in-the-bus)
3. **LeetCode 1321:** [Restaurant Growth](https://leetcode.com/problems/restaurant-growth/) · medium · A 7-day moving total and average of daily sales · [answer 60](../interview_practice/02_SQL.md#restaurant-growth)

**If time is left**

- **DataLemur:** [Spotify Streaming History](https://datalemur.com/questions/spotify-streaming-history) · medium · add this week's plays to the all-time counts · Company: Spotify (DataLemur's label) · [answer 61](../interview_practice/02_SQL.md#spotify-streaming-history)

## SQL session 11: LAG, LEAD and growth

**Length:** 60 min · **When:** must do before you apply

**Topics:** Previous row; month-on-month and year-on-year change; months with no rows.

**1. Your book first**

- **[Book 3, Part 5](../../interviews/Book3_SQL/Book3_SQL_Part05.md), questions 4, 7**
  - Q4: LAG and LEAD with offset and default
  - Q7: Month-over-month change with a missing month
- **[Book 3, Part 6](../../interviews/Book3_SQL/Book3_SQL_Part06.md), questions 5, 12**
  - Q5: Month-over-month growth
  - Q12: Year-over-year growth with missing months

**2. Then on the sites**

1. **DataLemur:** [Y-on-Y Growth Rate](https://datalemur.com/questions/yoy-growth-rate) · hard · yearly growth of spend per product · Company: Wayfair (DataLemur's label); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (month-on-month growth by region); [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions) (month-on-month comparison) · [answer 63](../interview_practice/02_SQL.md#yoy-growth-rate)
2. **StrataScratch 10319:** [Monthly Percentage Difference](https://platform.stratascratch.com/coding/10319-monthly-percentage-difference) · hard · growth from month to month · Company: Amazon (StrataScratch's label)

**If time is left**

- **DataLemur:** [FAANG Stock Min-Max (Part 1)](https://datalemur.com/questions/sql-bloomberg-stock-min-max-1) · medium · for each stock, the month with the highest open price and the month with the lowest · Company: Bloomberg (DataLemur's label) · [answer 62](../interview_practice/02_SQL.md#sql-bloomberg-stock-min-max-1)
- **DataLemur:** [Patient Support Analysis (Part 4)](https://datalemur.com/questions/long-calls-growth) · hard · growth, with a time filter · Company: UnitedHealth (DataLemur's label)

## SQL session 12: Dates, retention and cohorts

**Length:** 75 min · **When:** must do before you apply

**Topics:** Date ranges that miss a day; day-1 and day-7 retention; cohort tables; price on a given date.

**1. Your book first**

- **[Book 3, Part 6](../../interviews/Book3_SQL/Book3_SQL_Part06.md), questions 11, 3, 6, 1**
  - Q11: The BETWEEN trap with timestamps
  - Q3: Day-1 retention
  - Q6: Day-N retention definitions
  - Q1: Cohort retention percentage and the triangle

**2. Then on the sites**

1. **LeetCode 1141:** [User Activity for the Past 30 Days I](https://leetcode.com/problems/user-activity-for-the-past-30-days-i/) · easy · daily active users in a 30-day window · [answer 66](../interview_practice/02_SQL.md#user-activity-for-the-past-30-days-i)
2. **LeetCode 550:** [Game Play Analysis IV](https://leetcode.com/problems/game-play-analysis-iv/) · medium · share of players who came back the day after their first login · [answer 67](../interview_practice/02_SQL.md#game-play-analysis-iv)
3. **LeetCode 1164:** [Product Price at a Given Date](https://leetcode.com/problems/product-price-at-a-given-date/) · medium · each product's price on one day, from a list of price changes · [answer 69](../interview_practice/02_SQL.md#product-price-at-a-given-date)
4. **DataLemur:** [Active User Retention](https://datalemur.com/questions/user-retention) · hard · users active in July 2022 who were also active in June 2022 · Company: Facebook (DataLemur's label) · [answer 70](../interview_practice/02_SQL.md#user-retention)

**If time is left**

- **DataLemur:** [Reactivated Users](https://datalemur.com/questions/reactivated-users) · hard · per month, users who came back after skipping the month before · Company: Facebook (DataLemur's label) · [answer 71](../interview_practice/02_SQL.md#reactivated-users)

## SQL session 13: Streaks and gaps

**Length:** 45 min · **When:** must do before you apply

**Topics:** Date minus row number; longest streak; missing numbers; three in a row.

**1. Your book first**

- **[Book 3, Part 7](../../interviews/Book3_SQL/Book3_SQL_Part07.md), questions 1, 3, 7, 9**
  - Q1: Why does date minus ROW_NUMBER identify islands
  - Q3: Longest streak per user
  - Q7: Consecutive Numbers
  - Q9: Missing ids and gaps between consecutive values

**2. Then on the sites**

1. **LeetCode 180:** [Consecutive Numbers](https://leetcode.com/problems/consecutive-numbers/) · medium · numbers that appear at least three times in a row · [answer 74](../interview_practice/02_SQL.md#consecutive-numbers)
2. **DataLemur:** [User Shopping Sprees](https://datalemur.com/questions/amazon-shopping-spree) · medium · users who bought on three or more days in a row · Company: Amazon (DataLemur's label); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (consecutive-day streaks) · [answer 75](../interview_practice/02_SQL.md#amazon-shopping-spree)

**If time is left**

- **LeetCode 601:** [Human Traffic of Stadium](https://leetcode.com/problems/human-traffic-of-stadium/) · hard · rows that belong to a run of three or more busy days · Reported: [Wells Fargo](https://dataford.io/interview-guides/wells-fargo/data-scientist) (asked as consecutive days with transactions above a limit) · [answer 78](../interview_practice/02_SQL.md#human-traffic-of-stadium)
- **PracHub:** [Find Gaps in Sequential IDs](https://prachub.com/coding-questions/find-gaps-in-sequential-ids) · medium · find the missing ranges in a list of ids · Reported: [BCG](https://prachub.com/coding-questions/find-gaps-in-sequential-ids) · [answer 76](../interview_practice/02_SQL.md#find-gaps-in-sequential-ids)

## SQL session 14: Visits, overlaps and time gaps

**Length:** 75 min · **When:** must do before you apply

**Topics:** Splitting events into visits; busiest moment; merging date ranges; time between events.

**1. Your book first**

- **[Book 3, Part 7](../../interviews/Book3_SQL/Book3_SQL_Part07.md), questions 4, 14, 10, 18**
  - Q4: Sessionization with a 30 minute timeout
  - Q14: Maximum concurrent users
  - Q10: Merge overlapping date ranges
  - Q18: Session boundary and ties

**2. Then on the sites**

1. **PracHub:** [Sessionize User Events (30-minute gap)](https://prachub.com/coding-questions/sessionize-user-events-with-a-30-minute-inactivity-gap-in-sql) · medium · split a user's events into visits. A pause of more than 30 minutes starts a new one · Reported: [OneMain Financial, asked in pandas](https://prachub.com/interview-questions/transform-clickstream-with-pandas-sessionization) · [answer 77](../interview_practice/02_SQL.md#sessionize-user-events-with-a-30-minute-inactivity-gap-in-sql)
2. **DataLemur:** [Repeated Payments](https://datalemur.com/questions/repeated-payments) · hard · count likely double charges: same card, shop and amount within 10 minutes · Company: Stripe (DataLemur's label) · [answer 80](../interview_practice/02_SQL.md#repeated-payments)
3. **StrataScratch 10352:** [Users By Average Session Time](https://platform.stratascratch.com/coding/10352-users-by-avg-session-time) · medium · pairing the last load with the first exit · Company: Meta (StrataScratch's label)

**If time is left**

- **HackerRank:** [SQL Project Planning](https://www.hackerrank.com/challenges/sql-projects/problem) · medium · joining dates into one run
- **DataLemur:** [Server Utilization Time](https://datalemur.com/questions/total-utilization-time) · hard · total running time of all servers, in full days, from start and stop events · Company: Amazon (DataLemur's label) · [answer 73](../interview_practice/02_SQL.md#total-utilization-time)

## SQL session 15: Funnels and product metrics

**Length:** 60 min · **When:** must do before you apply

**Topics:** Funnel steps in order; daily and monthly active users; revenue after refunds; conversion by test group.

**1. Your book first**

- **[Book 3, Part 8](../../interviews/Book3_SQL/Book3_SQL_Part08.md), questions 2, 1, 3, 12**
  - Q2: Strictly ordered funnel with MIN
  - Q1: My funnel step 3 is bigger than step 2
  - Q3: DAU, WAU and MAU with fixed as-of dates
  - Q12: Conversion rate by experiment arm

**2. Then on the sites**

1. **StrataScratch 10583:** [AI Feature Adoption Funnel](https://platform.stratascratch.com/coding/10583-ai-feature-adoption-funnel) · medium · funnel counts and rates · Company: Cohere and others (StrataScratch's label)
2. **StrataScratch 2005:** [Share of Active Users](https://platform.stratascratch.com/coding/2005-share-of-active-users) · medium · share of one group · Company: Meta (StrataScratch's label)
3. **StrataScratch 10285:** [Acceptance Rate By Date](https://platform.stratascratch.com/coding/10285-acceptance-rate-by-date) · medium · matching a request with its answer · Company: Meta (StrataScratch's label)

**If time is left**

- **StrataScratch 10090:** [Find the percentage of shippable orders](https://platform.stratascratch.com/coding/10090-find-the-percentage-of-shipable-orders) · medium · share with a missing address · Company: Google and others (StrataScratch's label)
- **DataLemur:** [Signup Activation Rate](https://datalemur.com/questions/signup-confirmation-rate) · medium · share of sign-ups that were confirmed · Company: TikTok (DataLemur's label) · [answer 33](../interview_practice/02_SQL.md#signup-confirmation-rate)

## SQL session 16: Text, cleaning and pivots

**Length:** 60 min · **When:** must do before you apply

**Topics:** Rows to columns; splitting text; messy names; JSON in a column.

**1. Your book first**

- **[Book 3, Part 10](../../interviews/Book3_SQL/Book3_SQL_Part10.md), questions 1, 6, 8, 13**
  - Q1: Pivot with conditional aggregation
  - Q6: Split a delimited column into rows
  - Q8: Clean messy customer names
  - Q13: A JSON column in SQL

**2. Then on the sites**

1. **HackerRank:** [Occupations](https://www.hackerrank.com/challenges/occupations/problem) · medium · rows to columns without PIVOT
2. **LeetCode 1484:** [Group Sold Products By The Date](https://leetcode.com/problems/group-sold-products-by-the-date/) · easy · per day, list the different products sold in one text cell · [answer 84](../interview_practice/02_SQL.md#group-sold-products-by-the-date)
3. **LeetCode 1527:** [Patients With a Condition](https://leetcode.com/problems/patients-with-a-condition/) · easy · find a code that starts any word in a text column · [answer 82](../interview_practice/02_SQL.md#patients-with-a-condition)

**If time is left**

- **StrataScratch 9817:** [Count Occurrences Of Words In Drafts](https://platform.stratascratch.com/coding/9817-find-the-number-of-times-each-word-appears-in-drafts) · medium · counting words in text · Company: Google (StrataScratch's label)

## SQL session 17: Timed set: payments and fintech

**Length:** 75 min · **When:** must do before you apply

**Topics:** Five questions in 45 minutes, talking aloud, then 20 minutes to compare.

**1. Your book first**

- **[Book 3, Part 12](../../interviews/Book3_SQL/Book3_SQL_Part12.md), questions 36, 27, 6, 11, 13**
  - Q36: Set T1, 5 min: Payment success rate by merchant
  - Q27: Set T1, 8 min: Duplicate payment detector
  - Q6: Set T1, 8 min: Latest transaction per user with the balance after it
  - Q11: Set T1, 12 min: Ledger versus bank settlement file
  - Q13: Set T1, 12 min: Velocity check

**If time is left**

- **StrataScratch 10304:** [Risky Projects](https://platform.stratascratch.com/coding/10304-risky-projects) · medium · cost for part of a year, compared with a budget · Company: LinkedIn (StrataScratch's label)

## SQL session 18: Trees, managers and generated numbers

**Length:** 45 min · **When:** for the long-term plan

**Topics:** Recursive CTEs; everyone under a manager; calendars; when to stop a loop.

**1. Your book first**

- **[Book 3, Part 9](../../interviews/Book3_SQL/Book3_SQL_Part09.md), questions 2, 1, 3, 8**
  - Q2: How a recursive CTE executes
  - Q1: All reports under a manager
  - Q3: Number series and calendar spine
  - Q8: Level, path and leaf or root flags

**2. Then on the sites**

1. **LeetCode 608:** [Tree Node](https://leetcode.com/problems/tree-node/) · medium · label each node of a tree as root, inner or leaf · [answer 47](../interview_practice/02_SQL.md#tree-node)
2. **HackerRank:** [Print Prime Numbers](https://www.hackerrank.com/challenges/print-prime-numbers/problem) · medium · making your own list of numbers

**If time is left**

- **HackerRank:** [New Companies](https://www.hackerrank.com/challenges/the-company/problem) · medium · counting down five levels

## SQL session 19: Slow queries and indexes

**Length:** 45 min · **When:** for the long-term plan

**Topics:** Reading a query plan; what an index costs; column order in an index; filters that can't use one.

**1. Your book first**

- **[Book 3, Part 11](../../interviews/Book3_SQL/Book3_SQL_Part11.md), questions 3, 8, 7, 6, 1**
  - Q3: What does an index buy you and what does it cost
  - Q8: Read EXPLAIN QUERY PLAN
  - Q7: Composite indexes and the leftmost-prefix rule
  - Q6: Sargability: events
  - Q1: Diagnose a slow report end to end

**2. Then on the sites**

1. **Use The Index, Luke:** [The 3-Minute SQL Indexing Quiz](https://use-the-index-luke.com/3-minute-quiz) · five questions; say why before you look

## SQL session 20: Timed set: e-commerce

**Length:** 75 min · **When:** for the long-term plan

**Topics:** Five questions in 45 minutes, talking aloud, then 20 minutes to compare.

**1. Your book first**

- **[Book 3, Part 12](../../interviews/Book3_SQL/Book3_SQL_Part12.md), questions 39, 23, 22, 2, 1**
  - Q39: Set E1, 5 min: Orders and revenue by status
  - Q23: Set E1, 8 min: GMV, AOV and cancelled share
  - Q22: Set E1, 8 min: Repeat purchase and days to second order
  - Q2: Set E1, 12 min: Net revenue after returns without fan-out
  - Q1: Set E1, 12 min: Checkout funnel with order

**If time is left**

- **HackerRank:** [15 Days of Learning SQL](https://www.hackerrank.com/challenges/15-days-of-learning-sql/problem) · hard · hard: people active every day so far

## SQL session 21: Timed set: large product companies

**Length:** 75 min · **When:** for the long-term plan

**Topics:** Five questions in 45 minutes, talking aloud, then 20 minutes to compare.

**1. Your book first**

- **[Book 3, Part 12](../../interviews/Book3_SQL/Book3_SQL_Part12.md), questions 34, 4, 7, 8, 15**
  - Q34: Set F1, 5 min: Daily active users excluding test accounts
  - Q4: Set F1, 8 min: Day-1 retention by signup date
  - Q7: Set F1, 8 min: Top 2 posters per country with ties
  - Q8: Set F1, 10 min: Seven-day rolling active users
  - Q15: Set F1, 10 min: Friend suggestions

**If time is left**

- **DataLemur:** [Marketing Touch Streak](https://datalemur.com/questions/marketing-touch-streak) · hard · hard: weeks in a row, with a condition · Company: Snowflake (DataLemur's label)
