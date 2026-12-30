-- STEP 4. Build the clean tables that every later query uses.
-- Decisions (from the checks in step 3):
--   1. Drop empty lines (no quantity and no sale value).
--   2. Drop the few hours of 1 Jan 2018.
--   3. Keep petrol apart. The question is about grocery shopping.
--   4. Never use quantity in a result.
SET search_path = grocery;

DROP TABLE IF EXISTS sales, visits CASCADE;

CREATE TABLE sales AS                 -- one row per product in a basket, groceries only
SELECT  t.household_id,
        t.basket_id,
        t.transaction_timestamp::DATE                 AS sale_date,
        COALESCE(p.department, 'Unknown product')     AS department,
        COALESCE(p.brand, 'Unknown product')          AS brand,
        t.sales_value,
        t.retail_disc,
        t.coupon_disc
FROM transactions t
LEFT JOIN products p USING (product_id)
WHERE t.transaction_timestamp < '2018-01-01'
  AND NOT (t.quantity = 0 AND t.sales_value = 0)
  AND COALESCE(p.product_type, '') NOT LIKE 'GASOLINE%';

CREATE TABLE visits AS                -- one row per shopper per day they bought something
SELECT  household_id,
        sale_date                  AS visit_date,
        COUNT(DISTINCT basket_id)  AS baskets,
        SUM(sales_value)           AS sales,
        SUM(retail_disc)           AS loyalty_discount,
        SUM(coupon_disc)           AS coupon_discount
FROM sales
GROUP BY household_id, sale_date
HAVING SUM(sales_value) > 0;

ALTER TABLE visits ADD PRIMARY KEY (household_id, visit_date);
ANALYZE sales; ANALYZE visits;

-- Proof that no money went missing: raw total = groceries + petrol + 1 Jan 2018 + empty lines.
COPY (
SELECT  (SELECT SUM(sales_value) FROM transactions)                                      AS raw_total,
        (SELECT SUM(sales_value) FROM sales)                                             AS groceries_kept,
        (SELECT SUM(t.sales_value) FROM transactions t JOIN products p USING (product_id)
          WHERE p.product_type LIKE 'GASOLINE%' AND t.transaction_timestamp < '2018-01-01') AS petrol_left_out,
        (SELECT SUM(sales_value) FROM transactions WHERE transaction_timestamp >= '2018-01-01') AS jan_2018_left_out,
        (SELECT SUM(sales_value) FROM transactions)
      - (SELECT SUM(sales_value) FROM sales)
      - (SELECT SUM(t.sales_value) FROM transactions t JOIN products p USING (product_id)
          WHERE p.product_type LIKE 'GASOLINE%' AND t.transaction_timestamp < '2018-01-01')
      - (SELECT SUM(sales_value) FROM transactions WHERE transaction_timestamp >= '2018-01-01') AS unexplained
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/04_money_check.csv
