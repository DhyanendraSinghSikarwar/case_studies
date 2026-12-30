-- 5. FUNNEL. Where do people stop?

-- 5a. Two ways to count the same funnel.
-- Open: did the step happen at all? Strict: did the steps happen in the right order?
CREATE OR REPLACE TABLE q05a_funnel AS
SELECT step, what, open_visits, strict_visits,
       ROUND(100.0 * strict_visits / FIRST_VALUE(strict_visits) OVER (ORDER BY step), 2) AS strict_pct_of_views,
       ROUND(100.0 * strict_visits / LAG(strict_visits) OVER (ORDER BY step), 2)         AS strict_pct_of_step_before
FROM (
    SELECT 1 AS step, 'Viewed a product' AS what,
           COUNT(*) FILTER (did_view) AS open_visits, COUNT(*) FILTER (did_view) AS strict_visits FROM visits
    UNION ALL
    SELECT 2, 'Added to cart', COUNT(*) FILTER (did_cart), COUNT(*) FILTER (cart_after_view) FROM visits
    UNION ALL
    SELECT 3, 'Bought', COUNT(*) FILTER (did_buy), COUNT(*) FILTER (buy_after_cart) FROM visits
)
ORDER BY step;

-- 5b. The same funnel per person. One person can visit many times, so the rates are higher.
CREATE OR REPLACE TABLE q05b_funnel_per_person AS
WITH people AS (
    SELECT user_id, BOOL_OR(did_view) AS v, BOOL_OR(did_cart) AS c, BOOL_OR(did_buy) AS b
    FROM visits GROUP BY user_id
)
SELECT COUNT(*) AS people,
       COUNT(*) FILTER (c) AS added_to_cart,
       COUNT(*) FILTER (b) AS bought,
       ROUND(100.0 * COUNT(*) FILTER (c) / COUNT(*), 2) AS cart_pct,
       ROUND(100.0 * COUNT(*) FILTER (b) / COUNT(*), 2) AS buy_pct
FROM people;

-- 5c. The funnel cut by price, visit number and product type. Compare rates only between groups of a fair size.
CREATE OR REPLACE TABLE q05c_segments AS
WITH cuts AS (
    SELECT 'Price of first product' AS cut, price_band AS segment, * FROM visits
    UNION ALL
    SELECT 'Visit number', CASE WHEN visit_no = 1 THEN '1. First visit'
                                WHEN visit_no = 2 THEN '2. Second visit'
                                ELSE '3. Third or later' END, * FROM visits
    UNION ALL
    SELECT 'Product type', SPLIT_PART(first_category, '.', 1), * FROM visits
)
SELECT cut, segment,
       COUNT(*)                                                     AS visits,
       ROUND(100.0 * COUNT(*) FILTER (did_cart) / COUNT(*), 2)      AS cart_pct,
       ROUND(100.0 * COUNT(*) FILTER (did_cart AND did_buy)
                   / NULLIF(COUNT(*) FILTER (did_cart), 0), 2)      AS cart_to_buy_pct,
       ROUND(100.0 * COUNT(*) FILTER (did_buy) / COUNT(*), 2)       AS buy_pct,
       ROUND(SUM(revenue))                                          AS revenue
FROM cuts
GROUP BY cut, segment
HAVING COUNT(*) >= 2000
ORDER BY cut, segment;
