# SQL questions

84 questions: 33 easy, 40 medium, 11 hard. 36 are marked **Must do**, so start with those.

Ordered easy, medium, hard inside each topic. Hard questions are here because companies ask them.

**How to use this file**

1. Take the topics in order. Joins and window functions matter most.
2. Before you type, say what one row of the result means, and which rows a join would drop.
3. Write the query on the linked site. Aim for 15 minutes on a medium one.
4. Tick it in the [tracker](tracker.html).

**About the answers:** they are written for PostgreSQL, and each was run on a small sample table. On LeetCode, choose PostgreSQL in the language list. If a table or column name on the page differs from the answer, use the page's name, because I had to choose a name where a page didn't show one to me.

**Reported** means a candidate report or a question site says the company asked it, with the source linked. 55 questions have that. The other 29 are ones I added to cover the topic. Reports are not confirmed by the companies.

## Topics

| Topic | Questions | Must do | Levels |
| --- | --- | --- | --- |
| [Filter, group and count](#filter-group-and-count) | 13 | 5 | 13 easy |
| [CASE and rates](#case-and-rates) | 7 | 3 | 4 easy, 3 medium |
| [Joins](#joins) | 19 | 10 | 10 easy, 8 medium, 1 hard |
| [Subqueries and Nth highest](#subqueries-and-nth-highest) | 9 | 3 | 9 medium |
| [Window functions: ranking and top N](#window-functions-ranking-and-top-n) | 9 | 3 | 8 medium, 1 hard |
| [Running totals, LAG and moving averages](#running-totals-lag-and-moving-averages) | 7 | 4 | 5 medium, 2 hard |
| [Dates, retention and returning users](#dates-retention-and-returning-users) | 9 | 4 | 2 easy, 3 medium, 4 hard |
| [Streaks, gaps and sessions](#streaks-gaps-and-sessions) | 7 | 3 | 4 medium, 3 hard |
| [Text and data cleaning](#text-and-data-cleaning) | 4 | 1 | 4 easy |

## Filter, group and count

Every SQL round starts here. Be able to write GROUP BY with HAVING without thinking.

Learn it first in [Book 3, Part 1](../../interviews/Book3_SQL/Book3_SQL_Part01.md).

<a id="article-views-i"></a>

### 1. [Article Views I](https://leetcode.com/problems/article-views-i/)

Easy · All companies · LeetCode

Find authors who viewed their own article.

<details><summary>Hint</summary>

Compare two columns of the same row, and use DISTINCT.

</details>

<details><summary>Answer</summary>

```sql
SELECT DISTINCT author_id AS id
FROM Views
WHERE author_id = viewer_id
ORDER BY id;
```

</details>

<a id="recyclable-and-low-fat-products"></a>

### 2. [Recyclable and Low Fat Products](https://leetcode.com/problems/recyclable-and-low-fat-products/)

Easy · All companies · LeetCode

List products that are both low fat and recyclable.

<details><summary>Hint</summary>

Two conditions joined with AND.

</details>

<details><summary>Answer</summary>

```sql
SELECT product_id
FROM Products
WHERE low_fats = 'Y' AND recyclable = 'Y';
```

</details>

<a id="tesla-unfinished-parts"></a>

### 3. [Unfinished Parts](https://datalemur.com/questions/tesla-unfinished-parts)

Easy · All companies · DataLemur

List parts that started assembly but have no finish date.

Reported: Tesla, says [DataLemur](https://datalemur.com/questions/tesla-unfinished-parts).

<details><summary>Hint</summary>

NULL never equals anything, so use IS NULL and not = NULL.

</details>

<details><summary>Answer</summary>

```sql
SELECT part, assembly_step
FROM parts_assembly
WHERE finish_date IS NULL;
```

</details>

<a id="sql-histogram-tweets"></a>

### 4. [Histogram of Tweets](https://datalemur.com/questions/sql-histogram-tweets)

Easy · **Must do** · All companies · DataLemur

Count how many users posted 1 tweet, 2 tweets and so on in 2022.

Reported: Twitter, says [DataLemur](https://datalemur.com/questions/sql-histogram-tweets).

<details><summary>Hint</summary>

Group twice: first tweets per user, then users per tweet count.

</details>

<details><summary>Answer</summary>

```sql
WITH per_user AS (
    SELECT user_id, COUNT(*) AS tweet_bucket
    FROM tweets
    WHERE tweet_date >= '2022-01-01' AND tweet_date < '2023-01-01'
    GROUP BY user_id
)
SELECT tweet_bucket, COUNT(*) AS users_num
FROM per_user
GROUP BY tweet_bucket;
```

</details>

<a id="sql-avg-review-ratings"></a>

### 5. [Average Review Ratings](https://datalemur.com/questions/sql-avg-review-ratings)

Easy · **Must do** · All companies · DataLemur

Average stars for each product and month.

Reported: Amazon, says [DataLemur](https://datalemur.com/questions/sql-avg-review-ratings).

<details><summary>Hint</summary>

Take the month out of the date, then group by month and product.

</details>

<details><summary>Answer</summary>

```sql
SELECT EXTRACT(MONTH FROM submit_date) AS mth,
       product_id AS product,
       ROUND(AVG(stars), 2) AS avg_stars
FROM reviews
GROUP BY mth, product
ORDER BY mth, product;
```

</details>

<a id="teams-power-users"></a>

### 6. [Teams Power Users](https://datalemur.com/questions/teams-power-users)

Easy · **Must do** · All companies · DataLemur

Find the two people who sent the most messages in August 2022.

Reported: Microsoft, says [DataLemur](https://datalemur.com/questions/teams-power-users).

<details><summary>Hint</summary>

Filter the month, count per sender, sort, take two.

</details>

<details><summary>Answer</summary>

```sql
SELECT sender_id, COUNT(*) AS message_count
FROM messages
WHERE sent_date >= '2022-08-01' AND sent_date < '2022-09-01'
GROUP BY sender_id
ORDER BY message_count DESC
LIMIT 2;
```

</details>

<a id="matching-skills"></a>

### 7. [Data Science Skills](https://datalemur.com/questions/matching-skills)

Easy · **Must do** · All companies · DataLemur

Find candidates who have all three listed skills.

Reported: LinkedIn, says [DataLemur](https://datalemur.com/questions/matching-skills).

<details><summary>Hint</summary>

Keep only the wanted skills, then ask for a count of 3 with HAVING.

</details>

<details><summary>Answer</summary>

```sql
SELECT candidate_id
FROM candidates
WHERE skill IN ('Python', 'Tableau', 'PostgreSQL')
GROUP BY candidate_id
HAVING COUNT(DISTINCT skill) = 3
ORDER BY candidate_id;
```

</details>

<a id="classes-with-at-least-5-students"></a>

### 8. [Classes With at Least 5 Students](https://leetcode.com/problems/classes-with-at-least-5-students/)

Easy · All companies · LeetCode

Find classes with five or more students.

<details><summary>Hint</summary>

HAVING filters groups. WHERE filters rows.

</details>

<details><summary>Answer</summary>

```sql
SELECT class
FROM Courses
GROUP BY class
HAVING COUNT(student) >= 5;
```

</details>

<a id="number-of-unique-subjects-taught-by-each-teacher"></a>

### 9. [Number of Unique Subjects Taught by Each Teacher](https://leetcode.com/problems/number-of-unique-subjects-taught-by-each-teacher/)

Easy · All companies · LeetCode

Count different subjects per teacher.

<details><summary>Hint</summary>

COUNT(DISTINCT ...) ignores repeats.

</details>

<details><summary>Answer</summary>

```sql
SELECT teacher_id, COUNT(DISTINCT subject_id) AS cnt
FROM Teacher
GROUP BY teacher_id;
```

</details>

<a id="cards-issued-difference"></a>

### 10. [Cards Issued Difference](https://datalemur.com/questions/cards-issued-difference)

Easy · All companies · DataLemur

For each card, the gap between its best and worst month.

Reported: JPMorgan, says [DataLemur](https://datalemur.com/questions/cards-issued-difference).

<details><summary>Hint</summary>

MAX minus MIN inside one group.

</details>

<details><summary>Answer</summary>

```sql
SELECT card_name, MAX(issued_amount) - MIN(issued_amount) AS difference
FROM monthly_cards_issued
GROUP BY card_name
ORDER BY difference DESC;
```

</details>

<a id="duplicate-job-listings"></a>

### 11. [Duplicate Job Listings](https://datalemur.com/questions/duplicate-job-listings)

Easy · **Must do** · All companies · DataLemur

Count companies that posted the same job twice.

Reported: LinkedIn, says [DataLemur](https://datalemur.com/questions/duplicate-job-listings).

<details><summary>Hint</summary>

Group by everything that makes a row 'the same', then keep groups larger than one.

</details>

<details><summary>Answer</summary>

```sql
WITH repeated AS (
    SELECT company_id
    FROM job_listings
    GROUP BY company_id, title, description
    HAVING COUNT(*) > 1
)
SELECT COUNT(DISTINCT company_id) AS duplicate_companies
FROM repeated;
```

</details>

<a id="frequent-callers"></a>

### 12. [Patient Support Analysis (Part 1)](https://datalemur.com/questions/frequent-callers)

Easy · All companies · DataLemur

Count policy holders who made three or more calls.

Reported: UnitedHealth, says [DataLemur](https://datalemur.com/questions/frequent-callers).

<details><summary>Hint</summary>

Group first, then count the groups in an outer query.

</details>

<details><summary>Answer</summary>

```sql
WITH frequent AS (
    SELECT policy_holder_id
    FROM callers
    GROUP BY policy_holder_id
    HAVING COUNT(case_id) >= 3
)
SELECT COUNT(*) AS policy_holder_count
FROM frequent;
```

</details>

<a id="alibaba-compressed-mean"></a>

### 13. [Compressed Mean](https://datalemur.com/questions/alibaba-compressed-mean)

Easy · All companies · DataLemur

Average items per order, when rows are already counts.

Reported: Alibaba, says [DataLemur](https://datalemur.com/questions/alibaba-compressed-mean).

<details><summary>Hint</summary>

Weighted average: total items divided by total orders. Multiply by 1.0 to avoid whole-number division.

</details>

<details><summary>Answer</summary>

```sql
SELECT ROUND(SUM(item_count * order_occurrences) * 1.0
             / SUM(order_occurrences), 1) AS mean
FROM items_per_order;
```

</details>

## CASE and rates

Turn rows into yes/no numbers with CASE, then add them up. Every click rate, cancel rate and approval rate works this way.

Learn it first in [Book 3, Part 10](../../interviews/Book3_SQL/Book3_SQL_Part10.md).

<a id="final-account-balance"></a>

### 14. [Final Account Balance](https://datalemur.com/questions/final-account-balance)

Easy · **Must do** · All companies · DataLemur

Deposits add money, withdrawals remove it. Give each account's balance.

Reported: PayPal, says [DataLemur](https://datalemur.com/questions/final-account-balance).

<details><summary>Hint</summary>

Make withdrawals negative with CASE, then SUM.

</details>

<details><summary>Answer</summary>

```sql
SELECT account_id,
       SUM(CASE WHEN transaction_type = 'Deposit' THEN amount ELSE -amount END) AS final_balance
FROM transactions
GROUP BY account_id;
```

</details>

<a id="laptop-mobile-viewership"></a>

### 15. [Laptop vs. Mobile Viewership](https://datalemur.com/questions/laptop-mobile-viewership)

Easy · All companies · DataLemur

Count laptop views and mobile views side by side.

Reported: NY Times, says [DataLemur](https://datalemur.com/questions/laptop-mobile-viewership).

<details><summary>Hint</summary>

One counted condition per output column.

</details>

<details><summary>Answer</summary>

```sql
SELECT COUNT(*) FILTER (WHERE device_type = 'laptop') AS laptop_views,
       COUNT(*) FILTER (WHERE device_type IN ('tablet', 'phone')) AS mobile_views
FROM viewership;
```

</details>

<a id="click-through-rate"></a>

### 16. [App Click-through Rate (CTR)](https://datalemur.com/questions/click-through-rate)

Easy · **Must do** · All companies · DataLemur

Clicks divided by impressions for each app in 2022.

Reported: Facebook, says [DataLemur](https://datalemur.com/questions/click-through-rate).

<details><summary>Hint</summary>

Write 100.0 and not 100, otherwise whole-number division gives 0.

</details>

<details><summary>Answer</summary>

```sql
SELECT app_id,
       ROUND(100.0 * SUM(CASE WHEN event_type = 'click' THEN 1 ELSE 0 END)
             / SUM(CASE WHEN event_type = 'impression' THEN 1 ELSE 0 END), 2) AS ctr
FROM events
WHERE timestamp >= '2022-01-01' AND timestamp < '2023-01-01'
GROUP BY app_id;
```

</details>

<a id="queries-quality-and-percentage"></a>

### 17. [Queries Quality and Percentage](https://leetcode.com/problems/queries-quality-and-percentage/)

Easy · All companies · LeetCode

Two rates per query name: average quality and share of poor ratings.

<details><summary>Hint</summary>

Averaging a 0/1 CASE gives a percentage directly.

</details>

<details><summary>Answer</summary>

```sql
SELECT query_name,
       ROUND(AVG(rating * 1.0 / position), 2) AS quality,
       ROUND(100.0 * AVG(CASE WHEN rating < 3 THEN 1 ELSE 0 END), 2) AS poor_query_percentage
FROM Queries
WHERE query_name IS NOT NULL
GROUP BY query_name;
```

</details>

<a id="monthly-transactions-i"></a>

### 18. [Monthly Transactions I](https://leetcode.com/problems/monthly-transactions-i/)

Medium · **Must do** · All companies · LeetCode

Count and total of all and of approved transactions, per month and country.

<details><summary>Hint</summary>

The same CASE idea twice: once counting 1, once adding the amount.

</details>

<details><summary>Answer</summary>

```sql
SELECT TO_CHAR(trans_date, 'YYYY-MM') AS month,
       country,
       COUNT(*) AS trans_count,
       SUM(CASE WHEN state = 'approved' THEN 1 ELSE 0 END) AS approved_count,
       SUM(amount) AS trans_total_amount,
       SUM(CASE WHEN state = 'approved' THEN amount ELSE 0 END) AS approved_total_amount
FROM Transactions
GROUP BY month, country;
```

</details>

<a id="count-salary-categories"></a>

### 19. [Count Salary Categories](https://leetcode.com/problems/count-salary-categories/)

Medium · All companies · LeetCode

Count accounts in three income bands, showing 0 for an empty band.

<details><summary>Hint</summary>

A plain GROUP BY loses empty bands, so count each band on its own and stack them with UNION ALL.

</details>

<details><summary>Answer</summary>

```sql
SELECT 'Low Salary' AS category, COUNT(*) AS accounts_count
FROM Accounts WHERE income < 20000
UNION ALL
SELECT 'Average Salary', COUNT(*)
FROM Accounts WHERE income BETWEEN 20000 AND 50000
UNION ALL
SELECT 'High Salary', COUNT(*)
FROM Accounts WHERE income > 50000;
```

</details>

<a id="uncategorized-calls-percentage"></a>

### 20. [Patient Support Analysis (Part 2)](https://datalemur.com/questions/uncategorized-calls-percentage)

Medium · All companies · DataLemur

Share of calls with no category.

Reported: UnitedHealth, says [DataLemur](https://datalemur.com/questions/uncategorized-calls-percentage).

<details><summary>Hint</summary>

Missing can mean NULL or the text 'n/a'. Handle both.

</details>

<details><summary>Answer</summary>

```sql
SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE call_category IS NULL OR call_category = 'n/a')
             / COUNT(*), 1) AS uncategorised_call_pct
FROM callers;
```

</details>

## Joins

The topic that came up most in the SQL reports I read, at every kind of company. For each question, say out loud which rows are lost.

Learn it first in [Book 3, Part 2](../../interviews/Book3_SQL/Book3_SQL_Part02.md).

<a id="sql-page-with-no-likes"></a>

### 21. [Page With No Likes](https://datalemur.com/questions/sql-page-with-no-likes)

Easy · **Must do** · All companies · DataLemur

Find pages nobody liked.

Reported: Facebook, says [DataLemur](https://datalemur.com/questions/sql-page-with-no-likes); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (asked as customers who bought A but not B); [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions) (asked as customers who did not buy).

<details><summary>Hint</summary>

LEFT JOIN keeps every page. Pages without a match show NULL on the right.

</details>

<details><summary>Answer</summary>

```sql
SELECT p.page_id
FROM pages p
LEFT JOIN page_likes l ON l.page_id = p.page_id
WHERE l.page_id IS NULL
ORDER BY p.page_id;
```

</details>

<a id="customers-who-never-order"></a>

### 22. [Customers Who Never Order](https://leetcode.com/problems/customers-who-never-order/)

Easy · All companies · LeetCode

Find customers with no orders.

<details><summary>Hint</summary>

Same pattern as above, written with NOT EXISTS. Avoid NOT IN when the list can hold NULL.

</details>

<details><summary>Answer</summary>

```sql
SELECT c.name AS "Customers"
FROM Customers c
WHERE NOT EXISTS (SELECT 1 FROM Orders o WHERE o.customerId = c.id);
```

</details>

<a id="replace-employee-id-with-the-unique-identifier"></a>

### 23. [Replace Employee ID With The Unique Identifier](https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/)

Easy · All companies · LeetCode

Show each employee's new ID, or NULL when there is none.

<details><summary>Hint</summary>

A basic LEFT JOIN.

</details>

<details><summary>Answer</summary>

```sql
SELECT u.unique_id, e.name
FROM Employees e
LEFT JOIN EmployeeUNI u ON u.id = e.id;
```

</details>

<a id="employee-bonus"></a>

### 24. [Employee Bonus](https://leetcode.com/problems/employee-bonus/)

Easy · **Must do** · All companies · LeetCode

List employees with a bonus below 1000, including those with none.

<details><summary>Hint</summary>

NULL < 1000 is not true, so the missing bonus needs its own condition.

</details>

<details><summary>Answer</summary>

```sql
SELECT e.name, b.bonus
FROM Employee e
LEFT JOIN Bonus b ON b.empId = e.empId
WHERE b.bonus < 1000 OR b.bonus IS NULL;
```

</details>

<a id="rising-temperature"></a>

### 25. [Rising Temperature](https://leetcode.com/problems/rising-temperature/)

Easy · **Must do** · All companies · LeetCode

Find days warmer than the day before.

<details><summary>Hint</summary>

Join the table to itself on 'one day later'. Dates can have gaps, so do not trust row order.

</details>

<details><summary>Answer</summary>

```sql
SELECT today.id
FROM Weather today
JOIN Weather yesterday ON yesterday.recordDate = today.recordDate - 1
WHERE today.temperature > yesterday.temperature;
```

</details>

<a id="sql-well-paid-employees"></a>

### 26. [Well Paid Employees](https://datalemur.com/questions/sql-well-paid-employees)

Easy · **Must do** · All companies · DataLemur

Find employees who earn more than their manager.

Reported: FAANG, says [DataLemur](https://datalemur.com/questions/sql-well-paid-employees); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (self join).

<details><summary>Hint</summary>

Self join: one copy of the table is the employee, the other is the manager.

</details>

<details><summary>Answer</summary>

```sql
SELECT e.employee_id, e.name AS employee_name
FROM employee e
JOIN employee m ON m.employee_id = e.manager_id
WHERE e.salary > m.salary;
```

</details>

<a id="completed-trades"></a>

### 27. [Cities With Completed Trades](https://datalemur.com/questions/completed-trades)

Easy · **Must do** · All companies · DataLemur

Top three cities by completed orders.

Reported: Robinhood, says [DataLemur](https://datalemur.com/questions/completed-trades); [Optum](https://dataford.io/interview-guides/optum/data-scientist) (asked as average claim cost by supplier).

<details><summary>Hint</summary>

Join, filter, group, sort, limit: the most common interview query of all.

</details>

<details><summary>Answer</summary>

```sql
SELECT u.city, COUNT(*) AS total_orders
FROM trades t
JOIN users u ON u.user_id = t.user_id
WHERE t.status = 'Completed'
GROUP BY u.city
ORDER BY total_orders DESC
LIMIT 3;
```

</details>

<a id="second-day-confirmation"></a>

### 28. [Second Day Confirmation](https://datalemur.com/questions/second-day-confirmation)

Easy · Product companies and startups · DataLemur

Find users who confirmed exactly one day after signing up.

Reported: TikTok, says [DataLemur](https://datalemur.com/questions/second-day-confirmation).

<details><summary>Hint</summary>

Join sign-ups with texts and compare the two dates.

</details>

<details><summary>Answer</summary>

```sql
SELECT DISTINCT e.user_id
FROM emails e
JOIN texts t ON t.email_id = e.email_id
WHERE t.signup_action = 'Confirmed'
  AND t.action_date = e.signup_date + INTERVAL '1 day';
```

</details>

<a id="students-and-examinations"></a>

### 29. [Students and Examinations](https://leetcode.com/problems/students-and-examinations/)

Easy · All companies · LeetCode

Show every student with every subject, and how often they sat the exam.

<details><summary>Hint</summary>

CROSS JOIN builds all pairs. LEFT JOIN then adds the counts, with 0 for no match.

</details>

<details><summary>Answer</summary>

```sql
SELECT s.student_id, s.student_name, b.subject_name,
       COUNT(e.subject_name) AS attended_exams
FROM Students s
CROSS JOIN Subjects b
LEFT JOIN Examinations e
       ON e.student_id = s.student_id AND e.subject_name = b.subject_name
GROUP BY s.student_id, s.student_name, b.subject_name
ORDER BY s.student_id, b.subject_name;
```

</details>

<a id="average-selling-price"></a>

### 30. [Average Selling Price](https://leetcode.com/problems/average-selling-price/)

Easy · **Must do** · All companies · LeetCode

Average price per product when the price changes by date range.

<details><summary>Hint</summary>

Join on the date range, not only on the product. Products never sold need 0.

</details>

<details><summary>Answer</summary>

```sql
SELECT p.product_id,
       COALESCE(ROUND(SUM(p.price * u.units) * 1.0 / SUM(u.units), 2), 0) AS average_price
FROM Prices p
LEFT JOIN UnitsSold u
       ON u.product_id = p.product_id
      AND u.purchase_date BETWEEN p.start_date AND p.end_date
GROUP BY p.product_id;
```

</details>

<a id="managers-with-at-least-5-direct-reports"></a>

### 31. [Managers with at Least 5 Direct Reports](https://leetcode.com/problems/managers-with-at-least-5-direct-reports/)

Medium · **Must do** · All companies · LeetCode

Find managers with five or more people under them.

<details><summary>Hint</summary>

Count reports per managerId first, then join to get the name.

</details>

<details><summary>Answer</summary>

```sql
SELECT m.name
FROM Employee m
JOIN (
    SELECT managerId
    FROM Employee
    GROUP BY managerId
    HAVING COUNT(*) >= 5
) big ON big.managerId = m.id;
```

</details>

<a id="confirmation-rate"></a>

### 32. [Confirmation Rate](https://leetcode.com/problems/confirmation-rate/)

Medium · **Must do** · Product companies and startups · LeetCode

Share of confirmed messages per user, 0 for users with no messages.

<details><summary>Hint</summary>

LEFT JOIN, average a 0/1 CASE, and the ELSE 0 covers the users with none.

</details>

<details><summary>Answer</summary>

```sql
SELECT s.user_id,
       ROUND(AVG(CASE WHEN c.action = 'confirmed' THEN 1.0 ELSE 0 END), 2) AS confirmation_rate
FROM Signups s
LEFT JOIN Confirmations c ON c.user_id = s.user_id
GROUP BY s.user_id;
```

</details>

<a id="signup-confirmation-rate"></a>

### 33. [Signup Activation Rate](https://datalemur.com/questions/signup-confirmation-rate)

Medium · Product companies and startups · DataLemur

Share of sign-ups that were confirmed.

Reported: TikTok, says [DataLemur](https://datalemur.com/questions/signup-confirmation-rate).

<details><summary>Hint</summary>

Divide confirmed texts by all sign-ups. Start from the sign-up table so nobody is lost.

</details>

<details><summary>Answer</summary>

```sql
SELECT ROUND(COUNT(t.email_id)::DECIMAL / COUNT(DISTINCT e.email_id), 2) AS confirm_rate
FROM emails e
LEFT JOIN texts t ON t.email_id = e.email_id AND t.signup_action = 'Confirmed';
```

</details>

<a id="international-call-percentage"></a>

### 34. [International Call Percentage](https://datalemur.com/questions/international-call-percentage)

Medium · All companies · DataLemur

Share of calls between two different countries.

Reported: Verizon, says [DataLemur](https://datalemur.com/questions/international-call-percentage).

<details><summary>Hint</summary>

Join the phone table twice: once for the caller, once for the receiver.

</details>

<details><summary>Answer</summary>

```sql
SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE a.country_id <> b.country_id)
             / COUNT(*), 1) AS international_calls_pct
FROM phone_calls c
LEFT JOIN phone_info a ON a.caller_id = c.caller_id
LEFT JOIN phone_info b ON b.caller_id = c.receiver_id;
```

</details>

<a id="customers-who-bought-all-products"></a>

### 35. [Customers Who Bought All Products](https://leetcode.com/problems/customers-who-bought-all-products/)

Medium · **Must do** · All companies · LeetCode

Find customers who bought every product in the catalogue.

<details><summary>Hint</summary>

Compare each customer's number of different products with the size of the product table.

</details>

<details><summary>Answer</summary>

```sql
SELECT customer_id
FROM Customer
GROUP BY customer_id
HAVING COUNT(DISTINCT product_key) = (SELECT COUNT(*) FROM Product);
```

</details>

<a id="supercloud-customer"></a>

### 36. [Supercloud Customer](https://datalemur.com/questions/supercloud-customer)

Medium · Product companies and startups · DataLemur

Find customers who bought from every product category.

Reported: Microsoft, says [DataLemur](https://datalemur.com/questions/supercloud-customer).

<details><summary>Hint</summary>

The same 'all of them' pattern, with a join to reach the category.

</details>

<details><summary>Answer</summary>

```sql
SELECT c.customer_id
FROM customer_contracts c
JOIN products p ON p.product_id = c.product_id
GROUP BY c.customer_id
HAVING COUNT(DISTINCT p.product_category)
       = (SELECT COUNT(DISTINCT product_category) FROM products);
```

</details>

<a id="time-spent-snaps"></a>

### 37. [Sending vs. Opening Snaps](https://datalemur.com/questions/time-spent-snaps)

Medium · Product companies and startups · DataLemur

For each age group, split the time between sending and opening.

Reported: Snapchat, says [DataLemur](https://datalemur.com/questions/time-spent-snaps).

<details><summary>Hint</summary>

Join for the age group, then two conditional sums over the same total.

</details>

<details><summary>Answer</summary>

```sql
SELECT b.age_bucket,
       ROUND(100.0 * SUM(a.time_spent) FILTER (WHERE a.activity_type = 'send')
             / SUM(a.time_spent), 2) AS send_perc,
       ROUND(100.0 * SUM(a.time_spent) FILTER (WHERE a.activity_type = 'open')
             / SUM(a.time_spent), 2) AS open_perc
FROM activities a
JOIN age_breakdown b ON b.user_id = a.user_id
WHERE a.activity_type IN ('send', 'open')
GROUP BY b.age_bucket;
```

</details>

<a id="find-most-copurchased-product-pairs-in-sql"></a>

### 38. [Find Most Co-Purchased Product Pairs](https://prachub.com/coding-questions/find-most-copurchased-product-pairs-in-sql)

Medium · **Must do** · Product companies and startups · PracHub

Find which two products are most often bought in the same order.

Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/data-manipulation-sql-python).

<details><summary>Hint</summary>

Join order items to themselves on the order. Use p1 < p2 so each pair appears once.

</details>

<details><summary>Answer</summary>

```sql
SELECT a.product_id AS p1_id, b.product_id AS p2_id,
       COUNT(DISTINCT a.order_id) AS pair_count
FROM order_items a
JOIN order_items b ON b.order_id = a.order_id AND a.product_id < b.product_id
GROUP BY a.product_id, b.product_id
ORDER BY pair_count DESC, p1_id, p2_id;
```

</details>

<a id="updated-status"></a>

### 39. [Advertiser Status](https://datalemur.com/questions/updated-status)

Hard · Senior rounds · DataLemur

Update each advertiser's status from today's payments.

Reported: Facebook, says [DataLemur](https://datalemur.com/questions/updated-status).

<details><summary>Hint</summary>

FULL OUTER JOIN keeps advertisers without payment and payments without an advertiser.

</details>

<details><summary>Answer</summary>

```sql
SELECT COALESCE(a.user_id, p.user_id) AS user_id,
       CASE
           WHEN p.paid IS NULL THEN 'CHURN'
           WHEN a.status = 'CHURN' THEN 'RESURRECT'
           WHEN a.status IS NULL THEN 'NEW'
           ELSE 'EXISTING'
       END AS new_status
FROM advertiser a
FULL OUTER JOIN daily_pay p ON p.user_id = a.user_id
ORDER BY 1;
```

</details>

## Subqueries and Nth highest

'Second highest salary' kept coming up in the Indian reports I read. Know two ways to write it.

Learn it first in [Book 3, Part 3](../../interviews/Book3_SQL/Book3_SQL_Part03.md).

<a id="second-highest-salary"></a>

### 40. [Second Highest Salary](https://leetcode.com/problems/second-highest-salary/)

Medium · **Must do** · All companies · LeetCode

Find the second highest salary, or NULL if there is none.

Reported: [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions); several analytics-firm and service-company reports, in [the interview notes in this repo](../../Interview_DA/research/interview_processes.md).

<details><summary>Hint</summary>

The largest salary below the largest one. MAX returns NULL by itself when nothing is left.

</details>

<details><summary>Answer</summary>

```sql
SELECT MAX(salary) AS "SecondHighestSalary"
FROM Employee
WHERE salary < (SELECT MAX(salary) FROM Employee);
```

</details>

<a id="nth-highest-salary"></a>

### 41. [Nth Highest Salary](https://leetcode.com/problems/nth-highest-salary/)

Medium · **Must do** · All companies · LeetCode

The same for any N.

Reported: [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions); Swiggy, fifth highest, in [the interview notes in this repo](../../Interview_DA/research/interview_processes.md).

<details><summary>Hint</summary>

DENSE_RANK gives equal salaries the same rank and leaves no gaps. On LeetCode, put this query in the function it shows and replace 2 with N.

</details>

<details><summary>Answer</summary>

```sql
SELECT DISTINCT salary
FROM (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS place
    FROM Employee
) ranked
WHERE place = 2;
```

</details>

<a id="department-highest-salary"></a>

### 42. [Department Highest Salary](https://leetcode.com/problems/department-highest-salary/)

Medium · **Must do** · All companies · LeetCode

Find the best paid people in each department, ties included.

Reported: service-company report, in [the interview notes in this repo](../../Interview_DA/research/interview_processes.md).

<details><summary>Hint</summary>

RANK inside each department and keep rank 1.

</details>

<details><summary>Answer</summary>

```sql
SELECT d.name AS "Department", e.name AS "Employee", e.salary AS "Salary"
FROM (
    SELECT *, RANK() OVER (PARTITION BY departmentId ORDER BY salary DESC) AS place
    FROM Employee
) e
JOIN Department d ON d.id = e.departmentId
WHERE e.place = 1;
```

</details>

<a id="product-sales-analysis-iii"></a>

### 43. [Product Sales Analysis III](https://leetcode.com/problems/product-sales-analysis-iii/)

Medium · All companies · LeetCode

All sales from each product's first year.

<details><summary>Hint</summary>

Find the first year per product, then match on product and year together.

</details>

<details><summary>Answer</summary>

```sql
SELECT product_id, year AS first_year, quantity, price
FROM Sales
WHERE (product_id, year) IN (
    SELECT product_id, MIN(year) FROM Sales GROUP BY product_id
);
```

</details>

<a id="movie-rating"></a>

### 44. [Movie Rating](https://leetcode.com/problems/movie-rating/)

Medium · All companies · LeetCode

Two answers in one column: the busiest user and the best rated film of a month.

<details><summary>Hint</summary>

Solve each part on its own with ORDER BY and LIMIT 1, then stack them. The brackets are needed.

</details>

<details><summary>Answer</summary>

```sql
(SELECT u.name AS results
 FROM MovieRating r JOIN Users u ON u.user_id = r.user_id
 GROUP BY u.name
 ORDER BY COUNT(*) DESC, u.name
 LIMIT 1)
UNION ALL
(SELECT m.title
 FROM MovieRating r JOIN Movies m ON m.movie_id = r.movie_id
 WHERE r.created_at >= '2020-02-01' AND r.created_at < '2020-03-01'
 GROUP BY m.title
 ORDER BY AVG(r.rating) DESC, m.title
 LIMIT 1);
```

</details>

<a id="friend-requests-ii-who-has-the-most-friends"></a>

### 45. [Friend Requests II: Who Has the Most Friends](https://leetcode.com/problems/friend-requests-ii-who-has-the-most-friends/)

Medium · Product companies and startups · LeetCode

Find the person with the most friends.

Reported: [Meta](https://prachub.com/coding-questions/rank-a-users-friends-by-their-own-outgoing-friendship-count) (asked as ranking friends by their friend count).

<details><summary>Hint</summary>

A friendship counts for both people, so stack both columns with UNION ALL first.

</details>

<details><summary>Answer</summary>

```sql
SELECT id, COUNT(*) AS num
FROM (
    SELECT requester_id AS id FROM RequestAccepted
    UNION ALL
    SELECT accepter_id FROM RequestAccepted
) everyone
GROUP BY id
ORDER BY num DESC
LIMIT 1;
```

</details>

<a id="investments-in-2016"></a>

### 46. [Investments in 2016](https://leetcode.com/problems/investments-in-2016/)

Medium · All companies · LeetCode

Add up policies that share a 2015 value but have a unique location.

<details><summary>Hint</summary>

Two window counts, one per rule, then filter on both.

</details>

<details><summary>Answer</summary>

```sql
SELECT ROUND(SUM(tiv_2016)::NUMERIC, 2) AS tiv_2016
FROM (
    SELECT tiv_2016,
           COUNT(*) OVER (PARTITION BY tiv_2015) AS same_value,
           COUNT(*) OVER (PARTITION BY lat, lon) AS same_place
    FROM Insurance
) t
WHERE same_value > 1 AND same_place = 1;
```

</details>

<a id="tree-node"></a>

### 47. [Tree Node](https://leetcode.com/problems/tree-node/)

Medium · All companies · LeetCode

Label each node of a tree as root, inner or leaf.

<details><summary>Hint</summary>

No parent means root. Being someone's parent means inner. Everything else is a leaf.

</details>

<details><summary>Answer</summary>

```sql
SELECT id,
       CASE
           WHEN p_id IS NULL THEN 'Root'
           WHEN id IN (SELECT p_id FROM Tree WHERE p_id IS NOT NULL) THEN 'Inner'
           ELSE 'Leaf'
       END AS type
FROM Tree;
```

</details>

<a id="sql-swapped-food-delivery"></a>

### 48. [Swapped Food Delivery](https://datalemur.com/questions/sql-swapped-food-delivery)

Medium · Product companies and startups · DataLemur

Swap each pair of neighbouring rows. An odd last row stays.

Reported: Zomato, says [DataLemur](https://datalemur.com/questions/sql-swapped-food-delivery).

<details><summary>Hint</summary>

Change the id, not the item: odd goes up by one, even goes down by one.

</details>

<details><summary>Answer</summary>

```sql
SELECT CASE
           WHEN order_id % 2 = 0 THEN order_id - 1
           WHEN order_id = (SELECT MAX(order_id) FROM orders) THEN order_id
           ELSE order_id + 1
       END AS corrected_order_id,
       item
FROM orders
ORDER BY corrected_order_id;
```

</details>

## Window functions: ranking and top N

Say the difference between ROW_NUMBER, RANK and DENSE_RANK before you write anything. Interviewers ask it.

Learn it first in [Book 3, Part 4](../../interviews/Book3_SQL/Book3_SQL_Part04.md).

<a id="sql-third-transaction"></a>

### 49. [User's Third Transaction](https://datalemur.com/questions/sql-third-transaction)

Medium · **Must do** · All companies · DataLemur

Show each user's third transaction.

Reported: Uber, says [DataLemur](https://datalemur.com/questions/sql-third-transaction).

<details><summary>Hint</summary>

Number the rows per user by date, then keep number 3 in an outer query.

</details>

<details><summary>Answer</summary>

```sql
SELECT user_id, spend, transaction_date
FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY transaction_date) AS n
    FROM transactions
) t
WHERE n = 3;
```

</details>

<a id="rank-scores"></a>

### 50. [Rank Scores](https://leetcode.com/problems/rank-scores/)

Medium · All companies · LeetCode

Rank scores with ties and no gaps.

Reported: RANK against DENSE_RANK, Wells Fargo Hyderabad, in [the interview notes in this repo](../../Interview_DA/research/interview_processes.md).

<details><summary>Hint</summary>

This is exactly DENSE_RANK.

</details>

<details><summary>Answer</summary>

```sql
SELECT score, DENSE_RANK() OVER (ORDER BY score DESC) AS rank
FROM Scores
ORDER BY score DESC;
```

</details>

<a id="sql-highest-grossing"></a>

### 51. [Highest-Grossing Items](https://datalemur.com/questions/sql-highest-grossing)

Medium · **Must do** · All companies · DataLemur

Top two products by spend in each category in 2022.

Reported: Amazon, says [DataLemur](https://datalemur.com/questions/sql-highest-grossing); [Pinterest, top 3 categories and top 3 users in each](https://prachub.com/coding-questions/top-3-pin-categories-by-engagement-and-the-top-3-users-in-each).

<details><summary>Hint</summary>

Total first in a CTE, rank inside each category second, filter last.

</details>

<details><summary>Answer</summary>

```sql
WITH totals AS (
    SELECT category, product, SUM(spend) AS total_spend
    FROM product_spend
    WHERE transaction_date >= '2022-01-01' AND transaction_date < '2023-01-01'
    GROUP BY category, product
), ranked AS (
    SELECT *, RANK() OVER (PARTITION BY category ORDER BY total_spend DESC) AS place
    FROM totals
)
SELECT category, product, total_spend
FROM ranked
WHERE place <= 2
ORDER BY category, place;
```

</details>

<a id="card-launch-success"></a>

### 52. [Card Launch Success](https://datalemur.com/questions/card-launch-success)

Medium · All companies · DataLemur

Cards issued in each card's launch month.

Reported: JPMorgan, says [DataLemur](https://datalemur.com/questions/card-launch-success).

<details><summary>Hint</summary>

The first row per card. MAKE_DATE turns year and month into something you can sort.

</details>

<details><summary>Answer</summary>

```sql
SELECT card_name, issued_amount
FROM (
    SELECT card_name, issued_amount,
           ROW_NUMBER() OVER (PARTITION BY card_name
                              ORDER BY MAKE_DATE(issue_year, issue_month, 1)) AS n
    FROM monthly_cards_issued
) t
WHERE n = 1
ORDER BY issued_amount DESC;
```

</details>

<a id="best-selling-products"></a>

### 53. [Best-Selling Product](https://datalemur.com/questions/best-selling-products)

Medium · All companies · DataLemur

Best selling product per category, with rating as the tie-breaker.

Reported: Amazon, says [DataLemur](https://datalemur.com/questions/best-selling-products).

<details><summary>Hint</summary>

ROW_NUMBER with two sort columns.

</details>

<details><summary>Answer</summary>

```sql
SELECT category_name, product_name
FROM (
    SELECT p.category_name, p.product_name,
           ROW_NUMBER() OVER (PARTITION BY p.category_name
                              ORDER BY s.sales_quantity DESC, s.rating DESC) AS n
    FROM products p
    JOIN product_sales s ON s.product_id = p.product_id
) t
WHERE n = 1
ORDER BY category_name;
```

</details>

<a id="histogram-users-purchases"></a>

### 54. [Histogram of Users and Purchases](https://datalemur.com/questions/histogram-users-purchases)

Medium · All companies · DataLemur

How many products each user bought on their latest day.

Reported: Walmart, says [DataLemur](https://datalemur.com/questions/histogram-users-purchases).

<details><summary>Hint</summary>

RANK by date descending gives every row of the latest day the value 1.

</details>

<details><summary>Answer</summary>

```sql
SELECT transaction_date, user_id, COUNT(*) AS purchase_count
FROM (
    SELECT *, RANK() OVER (PARTITION BY user_id ORDER BY transaction_date DESC) AS place
    FROM user_transactions
) t
WHERE place = 1
GROUP BY transaction_date, user_id
ORDER BY transaction_date;
```

</details>

<a id="odd-even-measurements"></a>

### 55. [Odd and Even Measurements](https://datalemur.com/questions/odd-even-measurements)

Medium · Product companies and startups · DataLemur

For each day, add the 1st, 3rd, 5th readings and the 2nd, 4th, 6th separately.

Reported: Google, says [DataLemur](https://datalemur.com/questions/odd-even-measurements).

<details><summary>Hint</summary>

Number the readings per day, then two conditional sums on odd and even.

</details>

<details><summary>Answer</summary>

```sql
SELECT measurement_day,
       SUM(measurement_value) FILTER (WHERE n % 2 = 1) AS odd_sum,
       SUM(measurement_value) FILTER (WHERE n % 2 = 0) AS even_sum
FROM (
    SELECT DATE_TRUNC('day', measurement_time) AS measurement_day,
           measurement_value,
           ROW_NUMBER() OVER (PARTITION BY DATE_TRUNC('day', measurement_time)
                              ORDER BY measurement_time) AS n
    FROM measurements
) t
GROUP BY measurement_day
ORDER BY measurement_day;
```

</details>

<a id="return-the-median-salary-row-or-rows-for-each-company"></a>

### 56. [Median Salary Row for Each Company](https://prachub.com/coding-questions/return-the-median-salary-row-or-rows-for-each-company)

Medium · Product companies and startups · PracHub

Return the middle salary row, or the two middle rows, per company.

Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/data-manipulation-sql-python).

<details><summary>Hint</summary>

Number the rows and count them. The middle is where the number lies between n/2 and n/2 + 1.

</details>

<details><summary>Answer</summary>

```sql
SELECT id, company, salary
FROM (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY company ORDER BY salary, id) AS n,
           COUNT(*) OVER (PARTITION BY company) AS total
    FROM employee
) t
WHERE n BETWEEN total / 2.0 AND total / 2.0 + 1
ORDER BY company, salary, id;
```

</details>

<a id="department-top-three-salaries"></a>

### 57. [Department Top Three Salaries](https://leetcode.com/problems/department-top-three-salaries/)

Hard · **Must do** · All companies · LeetCode

Everyone whose salary is in their department's top three values.

Reported: FAANG, says [DataLemur](https://datalemur.com/questions); Amazon Bengaluru, third highest salary per department, in [the interview notes in this repo](../../Interview_DA/research/interview_processes.md).

<details><summary>Hint</summary>

DENSE_RANK, because ties must not use up a place. DataLemur has the same question as 'Top Three Salaries', marked medium.

</details>

<details><summary>Answer</summary>

```sql
SELECT d.name AS "Department", e.name AS "Employee", e.salary AS "Salary"
FROM (
    SELECT *, DENSE_RANK() OVER (PARTITION BY departmentId ORDER BY salary DESC) AS place
    FROM Employee
) e
JOIN Department d ON d.id = e.departmentId
WHERE e.place <= 3;
```

</details>

## Running totals, LAG and moving averages

Month-on-month growth and rolling averages are often the second question of a round.

Learn it first in [Book 3, Part 5](../../interviews/Book3_SQL/Book3_SQL_Part05.md).

<a id="rolling-average-tweets"></a>

### 58. [Tweets' Rolling Averages](https://datalemur.com/questions/rolling-average-tweets)

Medium · **Must do** · All companies · DataLemur

A 3-day moving average per user.

Reported: Twitter, says [DataLemur](https://datalemur.com/questions/rolling-average-tweets); [Optum](https://dataford.io/interview-guides/optum/data-scientist) (asked as a running 30-day average of claims).

<details><summary>Hint</summary>

A window frame: the current row and the two before it.

</details>

<details><summary>Answer</summary>

```sql
SELECT user_id, tweet_date,
       ROUND(AVG(tweet_count) OVER (
           PARTITION BY user_id
           ORDER BY tweet_date
           ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS rolling_avg_3d
FROM tweets;
```

</details>

<a id="last-person-to-fit-in-the-bus"></a>

### 59. [Last Person to Fit in the Bus](https://leetcode.com/problems/last-person-to-fit-in-the-bus/)

Medium · **Must do** · All companies · LeetCode

People board in order until the weight limit. Who is last?

Reported: [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions) (running totals); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (running totals).

<details><summary>Hint</summary>

A running total, then the last row that is still within the limit.

</details>

<details><summary>Answer</summary>

```sql
SELECT person_name
FROM (
    SELECT person_name, turn, SUM(weight) OVER (ORDER BY turn) AS total
    FROM Queue
) t
WHERE total <= 1000
ORDER BY turn DESC
LIMIT 1;
```

</details>

<a id="restaurant-growth"></a>

### 60. [Restaurant Growth](https://leetcode.com/problems/restaurant-growth/)

Medium · **Must do** · Product companies and startups · LeetCode

A 7-day moving total and average of daily sales.

<details><summary>Hint</summary>

Sum per day first. Then use a frame of 7 rows and drop the first 6 days, which are incomplete.

</details>

<details><summary>Answer</summary>

```sql
WITH daily AS (
    SELECT visited_on, SUM(amount) AS amount
    FROM Customer
    GROUP BY visited_on
), rolling AS (
    SELECT visited_on,
           SUM(amount) OVER (ORDER BY visited_on
                             ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS amount,
           ROW_NUMBER() OVER (ORDER BY visited_on) AS n
    FROM daily
)
SELECT visited_on, amount, ROUND(amount / 7.0, 2) AS average_amount
FROM rolling
WHERE n >= 7
ORDER BY visited_on;
```

</details>

<a id="spotify-streaming-history"></a>

### 61. [Spotify Streaming History](https://datalemur.com/questions/spotify-streaming-history)

Medium · Product companies and startups · DataLemur

Add this week's plays to the all-time counts.

Reported: Spotify, says [DataLemur](https://datalemur.com/questions/spotify-streaming-history).

<details><summary>Hint</summary>

Stack the history and the new weekly counts, then sum again.

</details>

<details><summary>Answer</summary>

```sql
SELECT user_id, song_id, SUM(plays) AS song_plays
FROM (
    SELECT user_id, song_id, song_plays AS plays FROM songs_history
    UNION ALL
    SELECT user_id, song_id, 1 FROM songs_weekly WHERE listen_time < '2022-08-05'
) t
GROUP BY user_id, song_id
ORDER BY song_plays DESC;
```

</details>

<a id="sql-bloomberg-stock-min-max-1"></a>

### 62. [FAANG Stock Min-Max (Part 1)](https://datalemur.com/questions/sql-bloomberg-stock-min-max-1)

Medium · Product companies and startups · DataLemur

For each stock, the month with the highest open price and the month with the lowest.

Reported: Bloomberg, says [DataLemur](https://datalemur.com/questions/sql-bloomberg-stock-min-max-1).

<details><summary>Hint</summary>

DISTINCT ON keeps the first row per stock in the order you choose. ROW_NUMBER works too.

</details>

<details><summary>Answer</summary>

```sql
WITH high AS (
    SELECT DISTINCT ON (ticker) ticker, TO_CHAR(date, 'Mon-YYYY') AS mth, open
    FROM stock_prices ORDER BY ticker, open DESC
), low AS (
    SELECT DISTINCT ON (ticker) ticker, TO_CHAR(date, 'Mon-YYYY') AS mth, open
    FROM stock_prices ORDER BY ticker, open
)
SELECT h.ticker, h.mth AS highest_mth, h.open AS highest_open,
       l.mth AS lowest_mth, l.open AS lowest_open
FROM high h
JOIN low l ON l.ticker = h.ticker
ORDER BY h.ticker;
```

</details>

<a id="yoy-growth-rate"></a>

### 63. [Y-on-Y Growth Rate](https://datalemur.com/questions/yoy-growth-rate)

Hard · **Must do** · All companies · DataLemur

Yearly growth of spend per product.

Reported: Wayfair, says [DataLemur](https://datalemur.com/questions/yoy-growth-rate); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (month-on-month growth by region); [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions) (month-on-month comparison).

<details><summary>Hint</summary>

LAG brings last year's value onto this year's row.

</details>

<details><summary>Answer</summary>

```sql
WITH yearly AS (
    SELECT EXTRACT(YEAR FROM transaction_date) AS year, product_id,
           SUM(spend) AS curr_year_spend
    FROM user_transactions
    GROUP BY 1, 2
), with_last AS (
    SELECT *, LAG(curr_year_spend) OVER (PARTITION BY product_id ORDER BY year) AS prev_year_spend
    FROM yearly
)
SELECT year, product_id, curr_year_spend, prev_year_spend,
       ROUND(100.0 * (curr_year_spend - prev_year_spend) / prev_year_spend, 2) AS yoy_rate
FROM with_last
ORDER BY product_id, year;
```

</details>

<a id="median-search-freq"></a>

### 64. [Median Google Search Frequency](https://datalemur.com/questions/median-search-freq)

Hard · Senior rounds · DataLemur

The median when each row is a value with a count.

Reported: Google, says [DataLemur](https://datalemur.com/questions/median-search-freq); [Google, data scientist](https://igotanoffer.com/blogs/tech/google-data-science-interview) (asked as the median of a column).

<details><summary>Hint</summary>

Running totals give each value a range of positions. The median is where the middle position falls.

</details>

<details><summary>Answer</summary>

```sql
WITH positions AS (
    SELECT searches,
           SUM(num_users) OVER (ORDER BY searches) AS upto,
           SUM(num_users) OVER (ORDER BY searches) - num_users AS before,
           SUM(num_users) OVER () AS total
    FROM search_frequency
)
SELECT ROUND(AVG(searches), 1) AS median
FROM positions
WHERE total / 2.0 BETWEEN before AND upto;
```

</details>

## Dates, retention and returning users

The product-company favourite. Learn one retention query very well and reuse it.

Learn it first in [Book 3, Part 6](../../interviews/Book3_SQL/Book3_SQL_Part06.md).

<a id="sql-average-post-hiatus-1"></a>

### 65. [Average Post Hiatus (Part 1)](https://datalemur.com/questions/sql-average-post-hiatus-1)

Easy · All companies · DataLemur

Days between each user's first and last post in 2021.

Reported: Facebook, says [DataLemur](https://datalemur.com/questions/sql-average-post-hiatus-1).

<details><summary>Hint</summary>

MAX minus MIN of the date, for users with more than one post.

</details>

<details><summary>Answer</summary>

```sql
SELECT user_id, MAX(post_date::DATE) - MIN(post_date::DATE) AS days_between
FROM posts
WHERE post_date >= '2021-01-01' AND post_date < '2022-01-01'
GROUP BY user_id
HAVING COUNT(*) > 1;
```

</details>

<a id="user-activity-for-the-past-30-days-i"></a>

### 66. [User Activity for the Past 30 Days I](https://leetcode.com/problems/user-activity-for-the-past-30-days-i/)

Easy · **Must do** · All companies · LeetCode

Daily active users in a 30-day window.

<details><summary>Hint</summary>

COUNT(DISTINCT user) per day. The window has 30 days including its last day.

</details>

<details><summary>Answer</summary>

```sql
SELECT activity_date AS day, COUNT(DISTINCT user_id) AS active_users
FROM Activity
WHERE activity_date > DATE '2019-07-27' - 30 AND activity_date <= '2019-07-27'
GROUP BY activity_date;
```

</details>

<a id="game-play-analysis-iv"></a>

### 67. [Game Play Analysis IV](https://leetcode.com/problems/game-play-analysis-iv/)

Medium · **Must do** · Product companies and startups · LeetCode

Share of players who came back the day after their first login.

<details><summary>Hint</summary>

Day-1 retention: find each player's first day, then look for a login exactly one day later.

</details>

<details><summary>Answer</summary>

```sql
WITH first_login AS (
    SELECT player_id, MIN(event_date) AS first_day
    FROM Activity
    GROUP BY player_id
)
SELECT ROUND(COUNT(a.player_id) * 1.0 / COUNT(*), 2) AS fraction
FROM first_login f
LEFT JOIN Activity a
       ON a.player_id = f.player_id AND a.event_date = f.first_day + 1;
```

</details>

<a id="immediate-food-delivery-ii"></a>

### 68. [Immediate Food Delivery II](https://leetcode.com/problems/immediate-food-delivery-ii/)

Medium · Product companies and startups · LeetCode

Of all first orders, the share wanted on the same day.

<details><summary>Hint</summary>

Pick each customer's first order, then average a 0/1 check.

</details>

<details><summary>Answer</summary>

```sql
SELECT ROUND(100.0 * AVG(CASE WHEN order_date = customer_pref_delivery_date
                              THEN 1 ELSE 0 END), 2) AS immediate_percentage
FROM Delivery
WHERE (customer_id, order_date) IN (
    SELECT customer_id, MIN(order_date) FROM Delivery GROUP BY customer_id
);
```

</details>

<a id="product-price-at-a-given-date"></a>

### 69. [Product Price at a Given Date](https://leetcode.com/problems/product-price-at-a-given-date/)

Medium · **Must do** · All companies · LeetCode

Each product's price on one day, from a list of price changes.

<details><summary>Hint</summary>

Take the latest change up to that day. Products without one keep the starting price of 10.

</details>

<details><summary>Answer</summary>

```sql
SELECT p.product_id, COALESCE(c.new_price, 10) AS price
FROM (SELECT DISTINCT product_id FROM Products) p
LEFT JOIN (
    SELECT DISTINCT ON (product_id) product_id, new_price
    FROM Products
    WHERE change_date <= '2019-08-16'
    ORDER BY product_id, change_date DESC
) c ON c.product_id = p.product_id;
```

</details>

<a id="user-retention"></a>

### 70. [Active User Retention](https://datalemur.com/questions/user-retention)

Hard · **Must do** · Product companies and startups · DataLemur

Users active in July 2022 who were also active in June 2022.

Reported: Facebook, says [DataLemur](https://datalemur.com/questions/user-retention).

<details><summary>Hint</summary>

One row per user and month, then check that the month before also exists.

</details>

<details><summary>Answer</summary>

```sql
WITH monthly AS (
    SELECT DISTINCT user_id, DATE_TRUNC('month', event_date) AS mth
    FROM user_actions
    WHERE event_type IN ('sign-in', 'like', 'comment')
)
SELECT EXTRACT(MONTH FROM now_m.mth) AS month,
       COUNT(*) AS monthly_active_users
FROM monthly now_m
JOIN monthly last_m ON last_m.user_id = now_m.user_id
                   AND last_m.mth = now_m.mth - INTERVAL '1 month'
WHERE now_m.mth = '2022-07-01'
GROUP BY now_m.mth;
```

</details>

<a id="reactivated-users"></a>

### 71. [Reactivated Users](https://datalemur.com/questions/reactivated-users)

Hard · Senior rounds · DataLemur

Per month, users who came back after skipping the month before.

Reported: Facebook, says [DataLemur](https://datalemur.com/questions/reactivated-users).

<details><summary>Hint</summary>

The opposite of retention: the month before must not exist.

</details>

<details><summary>Answer</summary>

```sql
WITH monthly AS (
    SELECT DISTINCT user_id, DATE_TRUNC('month', login_date) AS mth
    FROM user_logins
)
SELECT EXTRACT(MONTH FROM m.mth) AS mth, COUNT(*) AS reactivated_users
FROM monthly m
WHERE NOT EXISTS (
    SELECT 1 FROM monthly p
    WHERE p.user_id = m.user_id AND p.mth = m.mth - INTERVAL '1 month'
)
GROUP BY m.mth
ORDER BY m.mth;
```

</details>

<a id="patient-call-history"></a>

### 72. [Patient Support Analysis (Part 3)](https://datalemur.com/questions/patient-call-history)

Hard · Product companies and startups · DataLemur

Count people who called again within 7 days.

Reported: UnitedHealth, says [DataLemur](https://datalemur.com/questions/patient-call-history).

<details><summary>Hint</summary>

LAG gives the previous call, then check the gap.

</details>

<details><summary>Answer</summary>

```sql
WITH calls AS (
    SELECT policy_holder_id, call_date,
           LAG(call_date) OVER (PARTITION BY policy_holder_id ORDER BY call_date) AS previous_call
    FROM callers
)
SELECT COUNT(DISTINCT policy_holder_id) AS policy_holder_count
FROM calls
WHERE call_date - previous_call <= INTERVAL '7 days';
```

</details>

<a id="total-utilization-time"></a>

### 73. [Server Utilization Time](https://datalemur.com/questions/total-utilization-time)

Hard · Product companies and startups · DataLemur

Total running time of all servers, in full days, from start and stop events.

Reported: Amazon, says [DataLemur](https://datalemur.com/questions/total-utilization-time).

<details><summary>Hint</summary>

LEAD puts each stop time next to its start time.

</details>

<details><summary>Answer</summary>

```sql
WITH pairs AS (
    SELECT session_status, status_time AS started,
           LEAD(status_time) OVER (PARTITION BY server_id ORDER BY status_time) AS stopped
    FROM server_utilization
)
SELECT EXTRACT(DAY FROM JUSTIFY_HOURS(SUM(stopped - started))) AS total_uptime_days
FROM pairs
WHERE session_status = 'start' AND stopped IS NOT NULL;
```

</details>

## Streaks, gaps and sessions

One trick covers all of these: date minus row number stays the same inside a streak.

Learn it first in [Book 3, Part 7](../../interviews/Book3_SQL/Book3_SQL_Part07.md).

<a id="consecutive-numbers"></a>

### 74. [Consecutive Numbers](https://leetcode.com/problems/consecutive-numbers/)

Medium · **Must do** · All companies · LeetCode

Numbers that appear at least three times in a row.

<details><summary>Hint</summary>

Compare each row with the one before and the one after.

</details>

<details><summary>Answer</summary>

```sql
SELECT DISTINCT num AS "ConsecutiveNums"
FROM (
    SELECT num,
           LAG(num) OVER (ORDER BY id) AS before,
           LEAD(num) OVER (ORDER BY id) AS after
    FROM Logs
) t
WHERE num = before AND num = after;
```

</details>

<a id="amazon-shopping-spree"></a>

### 75. [User Shopping Sprees](https://datalemur.com/questions/amazon-shopping-spree)

Medium · **Must do** · Product companies and startups · DataLemur

Users who bought on three or more days in a row.

Reported: Amazon, says [DataLemur](https://datalemur.com/questions/amazon-shopping-spree); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (consecutive-day streaks).

<details><summary>Hint</summary>

One row per user and day. Subtract the row number from the date: a streak shares one result.

</details>

<details><summary>Answer</summary>

```sql
WITH days AS (
    SELECT DISTINCT user_id, transaction_date::DATE AS day
    FROM transactions
), streaks AS (
    SELECT user_id,
           day - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY day))::INT AS streak
    FROM days
)
SELECT DISTINCT user_id
FROM streaks
GROUP BY user_id, streak
HAVING COUNT(*) >= 3
ORDER BY user_id;
```

</details>

<a id="find-gaps-in-sequential-ids"></a>

### 76. [Find Gaps in Sequential IDs](https://prachub.com/coding-questions/find-gaps-in-sequential-ids)

Medium · All companies · PracHub

Find the missing ranges in a list of ids.

Reported: [BCG](https://prachub.com/coding-questions/find-gaps-in-sequential-ids).

<details><summary>Hint</summary>

LEAD shows the next id. A jump of more than 1 is a gap. Check the exact table and column names on the page.

</details>

<details><summary>Answer</summary>

```sql
SELECT id + 1 AS gap_start, next_id - 1 AS gap_end
FROM (
    SELECT id, LEAD(id) OVER (ORDER BY id) AS next_id
    FROM records
) t
WHERE next_id - id > 1
ORDER BY gap_start;
```

</details>

<a id="sessionize-user-events-with-a-30-minute-inactivity-gap-in-sql"></a>

### 77. [Sessionize User Events (30-minute gap)](https://prachub.com/coding-questions/sessionize-user-events-with-a-30-minute-inactivity-gap-in-sql)

Medium · **Must do** · Product companies and startups · PracHub

Split a user's events into visits. A pause of more than 30 minutes starts a new one.

Reported: [listed without a company](https://prachub.com/coding-questions/sessionize-user-events-with-a-30-minute-inactivity-gap-in-sql); [OneMain Financial, asked in pandas](https://prachub.com/interview-questions/transform-clickstream-with-pandas-sessionization).

<details><summary>Hint</summary>

Mark each start of a visit with 1, then a running sum of the marks is the visit number.

</details>

<details><summary>Answer</summary>

```sql
WITH marked AS (
    SELECT *,
           CASE WHEN event_time - LAG(event_time) OVER w <= INTERVAL '30 minutes'
                THEN 0 ELSE 1 END AS is_new
    FROM events
    WINDOW w AS (PARTITION BY user_id ORDER BY event_time, event_id)
)
SELECT user_id, event_id, event_time,
       user_id || '-' || SUM(is_new) OVER (PARTITION BY user_id
                                           ORDER BY event_time, event_id) AS session_id
FROM marked
ORDER BY user_id, event_time, event_id;
```

</details>

<a id="human-traffic-of-stadium"></a>

### 78. [Human Traffic of Stadium](https://leetcode.com/problems/human-traffic-of-stadium/)

Hard · Product companies and startups · LeetCode

Rows that belong to a run of three or more busy days.

Reported: [Wells Fargo](https://dataford.io/interview-guides/wells-fargo/data-scientist) (asked as consecutive days with transactions above a limit).

<details><summary>Hint</summary>

Filter first, then the id-minus-row-number trick, then keep groups of three or more.

</details>

<details><summary>Answer</summary>

```sql
WITH busy AS (
    SELECT *, id - ROW_NUMBER() OVER (ORDER BY id) AS streak
    FROM Stadium
    WHERE people >= 100
), sized AS (
    SELECT *, COUNT(*) OVER (PARTITION BY streak) AS length
    FROM busy
)
SELECT id, visit_date, people
FROM sized
WHERE length >= 3
ORDER BY visit_date;
```

</details>

<a id="consecutive-filing-years"></a>

### 79. [Consecutive Filing Years](https://datalemur.com/questions/consecutive-filing-years)

Hard · Product companies and startups · DataLemur

Users who filed with one product family three years in a row.

Reported: Intuit, says [DataLemur](https://datalemur.com/questions/consecutive-filing-years).

<details><summary>Hint</summary>

The streak trick again, on years.

</details>

<details><summary>Answer</summary>

```sql
WITH years AS (
    SELECT DISTINCT user_id, EXTRACT(YEAR FROM filing_date)::INT AS year
    FROM filed_taxes
    WHERE product LIKE 'TurboTax%'
), streaks AS (
    SELECT user_id,
           year - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY year) AS streak
    FROM years
)
SELECT DISTINCT user_id
FROM streaks
GROUP BY user_id, streak
HAVING COUNT(*) >= 3
ORDER BY user_id;
```

</details>

<a id="repeated-payments"></a>

### 80. [Repeated Payments](https://datalemur.com/questions/repeated-payments)

Hard · Senior rounds · DataLemur

Count likely double charges: same card, shop and amount within 10 minutes.

Reported: Stripe, says [DataLemur](https://datalemur.com/questions/repeated-payments).

<details><summary>Hint</summary>

LAG inside a partition of merchant, card and amount.

</details>

<details><summary>Answer</summary>

```sql
WITH payments AS (
    SELECT transaction_timestamp
           - LAG(transaction_timestamp) OVER (
                 PARTITION BY merchant_id, credit_card_id, amount
                 ORDER BY transaction_timestamp) AS gap
    FROM transactions
)
SELECT COUNT(*) AS payment_count
FROM payments
WHERE gap <= INTERVAL '10 minutes';
```

</details>

## Text and data cleaning

Short questions, often used as a warm-up in service companies and capability centres.

Learn it first in [Book 3, Part 10](../../interviews/Book3_SQL/Book3_SQL_Part10.md).

<a id="fix-names-in-a-table"></a>

### 81. [Fix Names in a Table](https://leetcode.com/problems/fix-names-in-a-table/)

Easy · All companies · LeetCode

Make the first letter a capital and the rest small.

<details><summary>Hint</summary>

Cut the name in two, change each part, join them with ||.

</details>

<details><summary>Answer</summary>

```sql
SELECT user_id,
       UPPER(LEFT(name, 1)) || LOWER(SUBSTRING(name FROM 2)) AS name
FROM Users
ORDER BY user_id;
```

</details>

<a id="patients-with-a-condition"></a>

### 82. [Patients With a Condition](https://leetcode.com/problems/patients-with-a-condition/)

Easy · All companies · LeetCode

Find a code that starts any word in a text column.

<details><summary>Hint</summary>

The code is either at the very start or after a space, so use two LIKE patterns.

</details>

<details><summary>Answer</summary>

```sql
SELECT patient_id, patient_name, conditions
FROM Patients
WHERE conditions LIKE 'DIAB1%' OR conditions LIKE '% DIAB1%';
```

</details>

<a id="delete-duplicate-emails"></a>

### 83. [Delete Duplicate Emails](https://leetcode.com/problems/delete-duplicate-emails/)

Easy · **Must do** · All companies · LeetCode

Delete repeats and keep the smallest id.

Reported: [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (removing duplicates with ROW_NUMBER); [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions).

<details><summary>Hint</summary>

Delete a row if another row has the same email and a smaller id.

</details>

<details><summary>Answer</summary>

```sql
DELETE FROM Person p
USING Person q
WHERE p.email = q.email AND p.id > q.id;
```

</details>

<a id="group-sold-products-by-the-date"></a>

### 84. [Group Sold Products By The Date](https://leetcode.com/problems/group-sold-products-by-the-date/)

Easy · All companies · LeetCode

Per day, list the different products sold in one text cell.

<details><summary>Hint</summary>

STRING_AGG joins text inside a group. DISTINCT and ORDER BY go inside the brackets.

</details>

<details><summary>Answer</summary>

```sql
SELECT sell_date,
       COUNT(DISTINCT product) AS num_sold,
       STRING_AGG(DISTINCT product, ',' ORDER BY product) AS products
FROM Activities
GROUP BY sell_date
ORDER BY sell_date;
```

</details>
