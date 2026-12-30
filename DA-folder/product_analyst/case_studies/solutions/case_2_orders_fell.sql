-- CASE 2, worked answer. Made-up practice data. Try it yourself first.
CREATE OR REPLACE VIEW o AS
SELECT *, CASE WHEN date < DATE '2026-11-09' THEN 'Week 1' ELSE 'Week 2' END AS week
FROM read_csv('practice_data/case_2_orders_fell.csv');

-- A. Is it real, and how big? Compare whole weeks, so that weekends sit in both.
SELECT week, SUM(app_opens) AS app_opens, SUM(order_placed) AS orders,
       ROUND(100.0 * SUM(order_placed) / SUM(app_opens), 2) AS orders_per_100_opens
FROM o GROUP BY week ORDER BY week;

-- B. Which step broke?
SELECT week,
       ROUND(100.0 * SUM(menu_viewed)     / SUM(app_opens), 1)       AS open_to_menu,
       ROUND(100.0 * SUM(added_to_cart)   / SUM(menu_viewed), 1)     AS menu_to_cart,
       ROUND(100.0 * SUM(started_payment) / SUM(added_to_cart), 1)   AS cart_to_payment,
       ROUND(100.0 * SUM(order_placed)    / SUM(started_payment), 1) AS payment_to_order
FROM o GROUP BY week ORDER BY week;

-- C. Who is it? Cut the broken step by city, customer and app version.
SELECT 'City' AS cut, city AS segment,
       ROUND(100.0 * SUM(order_placed) FILTER (week = 'Week 1') / SUM(started_payment) FILTER (week = 'Week 1'), 1) AS week_1,
       ROUND(100.0 * SUM(order_placed) FILTER (week = 'Week 2') / SUM(started_payment) FILTER (week = 'Week 2'), 1) AS week_2
FROM o GROUP BY city
UNION ALL
SELECT 'Customer', customer,
       ROUND(100.0 * SUM(order_placed) FILTER (week = 'Week 1') / SUM(started_payment) FILTER (week = 'Week 1'), 1),
       ROUND(100.0 * SUM(order_placed) FILTER (week = 'Week 2') / SUM(started_payment) FILTER (week = 'Week 2'), 1)
FROM o GROUP BY customer
UNION ALL
SELECT 'App version', app_version,
       ROUND(100.0 * SUM(order_placed) FILTER (week = 'Week 1') / SUM(started_payment) FILTER (week = 'Week 1'), 1),
       ROUND(100.0 * SUM(order_placed) FILTER (week = 'Week 2') / SUM(started_payment) FILTER (week = 'Week 2'), 1)
FROM o GROUP BY app_version
ORDER BY cut, segment;

-- D. How much of the fall does it explain? Give version 8.2 the payment rate of 8.1 in the same week.
WITH good AS (
    SELECT SUM(order_placed) / SUM(started_payment) AS rate FROM o WHERE week = 'Week 2' AND app_version = 'Android 8.1'
), fall AS (
    SELECT SUM(order_placed) FILTER (week = 'Week 1') - SUM(order_placed) FILTER (week = 'Week 2') AS orders_lost FROM o
)
SELECT orders_lost, ROUND(SUM(started_payment) * rate - SUM(order_placed)) AS lost_in_version_8_2,
       ROUND(100.0 * (SUM(started_payment) * rate - SUM(order_placed)) / orders_lost, 1) AS share_pct
FROM o, good, fall WHERE app_version = 'Android 8.2' GROUP BY orders_lost, rate;

-- E. What about Pune? Its app opens fell too.
SELECT city, SUM(app_opens) FILTER (week = 'Week 1') AS opens_week_1, SUM(app_opens) FILTER (week = 'Week 2') AS opens_week_2,
       ROUND(100.0 * SUM(app_opens) FILTER (week = 'Week 2') / SUM(app_opens) FILTER (week = 'Week 1') - 100, 1) AS change_pct
FROM o GROUP BY city ORDER BY city;
