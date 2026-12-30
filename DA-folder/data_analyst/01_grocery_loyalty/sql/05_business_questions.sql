-- STEP 5. Ten business questions. Each answer is saved as a small CSV in outputs.
SET search_path = grocery;

-- Q1. How do sales, shoppers and spend per shopper move month by month?   (skill: LAG)
COPY (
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
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/q01_monthly_sales.csv

-- Q2. Which departments bring in the money?   (skill: share of total with a window)
COPY (
SELECT  department, ROUND(SUM(sales_value)) AS sales,
        ROUND(100.0 * SUM(sales_value) / SUM(SUM(sales_value)) OVER (), 1) AS share_pct,
        COUNT(DISTINCT household_id) AS shoppers
FROM sales GROUP BY department ORDER BY SUM(sales_value) DESC LIMIT 10
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/q02_departments.csv

-- Q3. How much of the money comes from the top fifth of shoppers?   (skill: NTILE)
COPY (
WITH s AS (SELECT household_id, SUM(sales) AS sales, COUNT(*) AS visits FROM visits GROUP BY 1),
     r AS (SELECT *, NTILE(5) OVER (ORDER BY sales DESC) AS fifth FROM s)
SELECT  fifth AS shopper_fifth_1_is_top, COUNT(*) AS shoppers, ROUND(SUM(sales)) AS sales,
        ROUND(100.0 * SUM(sales) / SUM(SUM(sales)) OVER (), 1) AS share_pct,
        ROUND(AVG(sales), 0) AS avg_yearly_spend, ROUND(AVG(visits), 1) AS avg_visit_days
FROM r GROUP BY fifth ORDER BY fifth
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/q03_top_shoppers.csv

-- Q4. How many days pass between two visits of the same shopper?   (skill: LAG per shopper)
COPY (
WITH g AS (
    SELECT household_id, visit_date - LAG(visit_date) OVER (PARTITION BY household_id ORDER BY visit_date) AS gap_days
    FROM visits
), a AS (SELECT household_id, AVG(gap_days) AS usual_gap FROM g WHERE gap_days IS NOT NULL GROUP BY 1)
SELECT  CASE WHEN usual_gap <= 4 THEN '1. Up to 4 days' WHEN usual_gap <= 7 THEN '2. 4 to 7 days'
             WHEN usual_gap <= 14 THEN '3. 7 to 14 days' WHEN usual_gap <= 30 THEN '4. 14 to 30 days'
             ELSE '5. More than 30 days' END AS usual_gap_between_visits,
        COUNT(*) AS shoppers, ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct
FROM a GROUP BY 1 ORDER BY 1
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/q04_usual_gap.csv

-- Q5. Do shoppers stay from one quarter to the next?   (skill: self join)
COPY (
WITH q AS (SELECT DISTINCT household_id, EXTRACT(QUARTER FROM visit_date)::INT AS quarter FROM visits)
SELECT  a.quarter AS from_quarter, a.quarter + 1 AS to_quarter, COUNT(*) AS shoppers,
        COUNT(b.household_id) AS came_back, ROUND(100.0 * COUNT(b.household_id) / COUNT(*), 1) AS kept_pct
FROM q a LEFT JOIN q b ON b.household_id = a.household_id AND b.quarter = a.quarter + 1
WHERE a.quarter < 4 GROUP BY a.quarter ORDER BY a.quarter
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/q05_quarter_retention.csv

-- Q6. Where is the store's own brand strongest?   (skill: FILTER)
COPY (
SELECT  department, ROUND(SUM(sales_value)) AS sales,
        ROUND(100.0 * SUM(sales_value) FILTER (WHERE brand = 'Private') / SUM(sales_value), 1) AS own_brand_share_pct
FROM sales GROUP BY department HAVING SUM(sales_value) > 20000 ORDER BY 3 DESC NULLS LAST
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/q06_own_brand.csv

-- Q7. Which days are busiest?   (skill: date functions)
COPY (
SELECT  EXTRACT(ISODOW FROM visit_date)::INT AS day_no, TRIM(TO_CHAR(visit_date, 'Day')) AS weekday,
        SUM(baskets) AS baskets, ROUND(SUM(sales) / SUM(baskets), 2) AS spend_per_basket,
        ROUND(100.0 * SUM(sales) / SUM(SUM(sales)) OVER (), 1) AS sales_share_pct
FROM visits GROUP BY 1, 2 ORDER BY 1
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/q07_weekdays.csv

-- Q8. How much discount is given, and is it loyalty price or coupons?
COPY (
SELECT  ROUND(SUM(sales)) AS sales, ROUND(SUM(loyalty_discount)) AS loyalty_discount, ROUND(SUM(coupon_discount)) AS coupon_discount,
        ROUND(100.0 * SUM(loyalty_discount) / (SUM(sales) + SUM(loyalty_discount)), 1) AS loyalty_discount_pct_of_shelf_price,
        COUNT(DISTINCT household_id) FILTER (WHERE coupon_discount > 0) AS shoppers_who_used_a_coupon,
        COUNT(DISTINCT household_id) AS all_shoppers
FROM visits
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/q08_discounts.csv

-- Q9. Which income groups spend most?   (only the 801 shoppers who gave details, so this is not all shoppers)
COPY (
SELECT  d.income, COUNT(DISTINCT v.household_id) AS shoppers,
        ROUND(SUM(v.sales) / COUNT(DISTINCT v.household_id)) AS avg_yearly_spend
FROM demographics d JOIN visits v USING (household_id)
GROUP BY d.income HAVING COUNT(DISTINCT v.household_id) >= 20 ORDER BY 3 DESC
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/q09_income_groups.csv

-- Q10. What share of shoppers sent a campaign use it?   (skill: join two facts safely with EXISTS)
COPY (
SELECT  d.campaign_type, COUNT(DISTINCT d.campaign_id) AS campaigns, COUNT(*) AS mailings,
        SUM(u.used) AS mailings_used, ROUND(100.0 * SUM(u.used) / COUNT(*), 1) AS used_pct
FROM campaigns c
JOIN campaign_descriptions d USING (campaign_id)
CROSS JOIN LATERAL (SELECT CASE WHEN EXISTS (SELECT 1 FROM coupon_redemptions r
             WHERE r.campaign_id = c.campaign_id AND r.household_id = c.household_id) THEN 1 ELSE 0 END AS used) u
GROUP BY d.campaign_type ORDER BY used_pct DESC
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/q10_campaign_use.csv
