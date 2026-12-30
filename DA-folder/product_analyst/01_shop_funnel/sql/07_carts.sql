-- 7. CARTS. What happens to carts that are not bought, and can I trust the tracking?

-- 7a. How long do people take?
CREATE OR REPLACE TABLE q07a_time AS
SELECT 'View to cart' AS step,
       ROUND(MEDIAN(DATE_DIFF('second', first_view, first_cart)) / 60, 1)              AS median_minutes,
       ROUND(QUANTILE_CONT(DATE_DIFF('second', first_view, first_cart), 0.9) / 60, 1)  AS slowest_tenth_minutes
FROM visits WHERE cart_after_view
UNION ALL
SELECT 'Cart to purchase',
       ROUND(MEDIAN(DATE_DIFF('second', first_cart, first_purchase)) / 60, 1),
       ROUND(QUANTILE_CONT(DATE_DIFF('second', first_cart, first_purchase), 0.9) / 60, 1)
FROM visits WHERE first_purchase >= first_cart;

-- 7b. Did people who left a cart come back within 7 days? Carts from the last week are left out,
-- because they have not had their 7 days yet.
CREATE OR REPLACE TABLE q07b_left_carts AS
WITH left_carts AS (
    SELECT visit_id, user_id, first_cart, product_group FROM visits
    WHERE did_cart AND NOT did_buy AND first_cart < TIMESTAMP '2021-02-22'
)
SELECT COALESCE(l.product_group, 'Whole shop') AS product_group,
       COUNT(*) AS left_carts,
       ROUND(100.0 * AVG(EXISTS (SELECT 1 FROM visits v WHERE v.user_id = l.user_id
             AND v.started_at > l.first_cart
             AND v.started_at <= l.first_cart + INTERVAL 7 DAY)::INT), 1) AS came_back_pct,
       ROUND(100.0 * AVG(EXISTS (SELECT 1 FROM visits v WHERE v.user_id = l.user_id
             AND v.first_purchase > l.first_cart
             AND v.first_purchase <= l.first_cart + INTERVAL 7 DAY)::INT), 1) AS bought_later_pct
FROM left_carts l
GROUP BY ROLLUP (l.product_group)
ORDER BY left_carts DESC;

-- 7c. Purchases with no cart event in the visit. Either there is a "buy now" button, or cart events get lost.
CREATE OR REPLACE TABLE q07c_tracking_gap AS
SELECT STRFTIME(started_at, '%Y-%m') AS month,
       COUNT(*) AS buying_visits,
       COUNT(*) FILTER (NOT did_cart) AS no_cart_event,
       ROUND(100.0 * COUNT(*) FILTER (NOT did_cart) / COUNT(*), 1) AS no_cart_pct
FROM visits WHERE did_buy
GROUP BY 1 ORDER BY 1;

-- 7d. SIZE THE PRIZE. If cart-to-buy rose by 2 points, what would two months bring?
-- Uses Jan to Feb. Money per buying visit is taken as unchanged, which may be too kind.
CREATE OR REPLACE TABLE q07d_size_of_prize AS
SELECT COALESCE(product_group, 'Whole shop') AS product_group,
       COUNT(*) FILTER (did_cart)                                  AS cart_visits,
       ROUND(100.0 * COUNT(*) FILTER (did_cart AND did_buy) / COUNT(*) FILTER (did_cart), 1) AS cart_to_buy_pct,
       ROUND(0.02 * COUNT(*) FILTER (did_cart))                    AS extra_orders,
       ROUND(0.02 * COUNT(*) FILTER (did_cart)
             * SUM(revenue) FILTER (did_cart) / COUNT(*) FILTER (did_cart AND did_buy)) AS extra_revenue
FROM visits WHERE period = 'Jan to Feb'
GROUP BY ROLLUP (product_group)
ORDER BY cart_visits DESC;
