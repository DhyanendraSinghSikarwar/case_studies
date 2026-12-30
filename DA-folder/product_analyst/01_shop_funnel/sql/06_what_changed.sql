-- 6. WHAT CHANGED? Revenue doubled between Oct to Nov (61 days) and Jan to Feb (59 days). Why?
-- Revenue = visits x share that buys x money per buying visit. Check each part, then split by product.
CREATE OR REPLACE TABLE q06a_drivers AS
SELECT
    COALESCE(product_group, 'Whole shop')                        AS product_group,
    period,
    COUNT(*)                                                     AS visits,
    ROUND(100.0 * COUNT(*) FILTER (did_cart) / COUNT(*), 2)      AS cart_pct,
    ROUND(100.0 * COUNT(*) FILTER (did_buy) / COUNT(*), 2)       AS buy_pct,
    ROUND(SUM(revenue) / COUNT(*) FILTER (did_buy), 2)           AS money_per_buying_visit,
    ROUND(SUM(revenue))                                          AS revenue
FROM visits
WHERE period IN ('Oct to Nov', 'Jan to Feb')
GROUP BY GROUPING SETS ((product_group, period), (period))
ORDER BY CASE COALESCE(product_group, 'Whole shop')
             WHEN 'Whole shop' THEN 1 WHEN 'Video cards' THEN 2 ELSE 3 END,
         period DESC;

-- 6b. Is the higher buying rate real, or only a different mix of visits?
-- Mix: more visits start on video cards, which always bought more. Rate: the same product now sells better.
CREATE OR REPLACE TABLE q06b_mix_or_rate AS
WITH g AS (
    SELECT product_group,
           COUNT(*) FILTER (period = 'Oct to Nov')                             AS n0,
           COUNT(*) FILTER (period = 'Jan to Feb')                             AS n1,
           AVG(did_buy::INT) FILTER (period = 'Oct to Nov')                    AS r0,
           AVG(did_buy::INT) FILTER (period = 'Jan to Feb')                    AS r1
    FROM visits GROUP BY product_group
), s AS (
    SELECT *, n0 / SUM(n0) OVER () AS share0, n1 / SUM(n1) OVER () AS share1 FROM g
)
SELECT ROUND(100 * SUM(share0 * r0), 3)               AS buy_pct_before,
       ROUND(100 * SUM(share1 * r1), 3)               AS buy_pct_after,
       ROUND(100 * SUM((share1 - share0) * r0), 3)    AS points_from_mix,
       ROUND(100 * SUM(share1 * (r1 - r0)), 3)        AS points_from_better_rate
FROM s;

-- 6c. Week by week, so one odd week cannot fool me.
CREATE OR REPLACE TABLE q06c_weekly AS
SELECT DATE_TRUNC('week', started_at)::DATE AS week_start, product_group,
       COUNT(*) AS visits, COUNT(*) FILTER (did_buy) AS buying_visits, ROUND(SUM(revenue)) AS revenue
FROM visits
GROUP BY 1, 2
ORDER BY 1, 2;
