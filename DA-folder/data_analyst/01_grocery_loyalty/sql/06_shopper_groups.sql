-- STEP 6. Group shoppers by how recently, how often and how much they buy (RFM), on 31 Dec 2017.
SET search_path = grocery;
DROP TABLE IF EXISTS shopper_groups;
CREATE TABLE shopper_groups AS
WITH base AS (
    SELECT household_id, DATE '2017-12-31' - MAX(visit_date) AS days_since_visit,
           COUNT(*) AS visit_days, SUM(sales) AS yearly_spend
    FROM visits GROUP BY household_id
), scored AS (                       -- 4 = best quarter of shoppers, 1 = weakest
    SELECT *, NTILE(4) OVER (ORDER BY days_since_visit DESC, household_id) AS r,
              NTILE(4) OVER (ORDER BY visit_days, household_id)            AS f,
              NTILE(4) OVER (ORDER BY yearly_spend, household_id)          AS m
    FROM base
)
SELECT *, CASE
        WHEN f + m >= 7 AND r >= 3 THEN '1. Best shoppers'
        WHEN f + m >= 7            THEN '2. Best shoppers, not seen lately'
        WHEN f + m >= 5 AND r >= 2 THEN '3. Steady shoppers'
        WHEN f + m >= 5            THEN '4. Steady shoppers, not seen lately'
        WHEN r >= 3                THEN '5. Light shoppers, seen lately'
        ELSE                            '6. Light shoppers, drifting away' END AS shopper_group
FROM scored;

COPY (
SELECT  shopper_group, COUNT(*) AS shoppers, ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS shoppers_pct,
        ROUND(SUM(yearly_spend)) AS sales, ROUND(100.0 * SUM(yearly_spend) / SUM(SUM(yearly_spend)) OVER (), 1) AS sales_pct,
        ROUND(AVG(yearly_spend)) AS avg_spend, ROUND(AVG(visit_days), 1) AS avg_visit_days, ROUND(AVG(days_since_visit), 1) AS avg_days_since_visit
FROM shopper_groups GROUP BY shopper_group ORDER BY shopper_group
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/06_shopper_groups.csv
