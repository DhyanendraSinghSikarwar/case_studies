-- STEP 9. Star schema for Power BI: two dimensions, three small fact tables.
SET search_path = grocery;
COPY (
SELECT  d::DATE AS date, TO_CHAR(d, 'YYYY-MM') AS month_key, TO_CHAR(d, 'Mon') AS month, EXTRACT(MONTH FROM d)::INT AS month_no,
        'Q' || EXTRACT(QUARTER FROM d) AS quarter, TO_CHAR(d, 'Dy') AS weekday, EXTRACT(ISODOW FROM d)::INT AS weekday_no
FROM generate_series(DATE '2017-01-01', DATE '2017-12-31', INTERVAL '1 day') d
) TO STDOUT WITH (FORMAT csv, HEADER true) \g powerbi/data/dim_date.csv
COPY (
SELECT  g.household_id, g.shopper_group, COALESCE(s.status, '5. Not a regular') AS risk_status,
        COALESCE(s.spend_before, 0) AS spend_before, COALESCE(s.spend_last_8w, 0) AS spend_last_8w, s.usual_gap, g.days_since_visit,
        COALESCE(d.age, 'Not given') AS age, COALESCE(d.income, 'Not given') AS income
FROM shopper_groups g LEFT JOIN shopper_status('2017-12-31') s USING (household_id) LEFT JOIN demographics d USING (household_id) ORDER BY 1
) TO STDOUT WITH (FORMAT csv, HEADER true) \g powerbi/data/dim_shopper.csv
COPY (SELECT visit_date AS date, household_id, baskets, sales, loyalty_discount, coupon_discount FROM visits ORDER BY 1, 2
) TO STDOUT WITH (FORMAT csv, HEADER true) \g powerbi/data/fact_visits.csv
COPY (
SELECT  DATE_TRUNC('month', sale_date)::DATE AS date, household_id, department, SUM(sales_value) AS sales
FROM sales GROUP BY 1, 2, 3 HAVING SUM(sales_value) > 0 ORDER BY 1, 2, 3
) TO STDOUT WITH (FORMAT csv, HEADER true) \g powerbi/data/fact_department_month.csv
COPY (
SELECT  campaign_id, household_id, CASE WHEN mailed THEN 'Mailed' ELSE 'Not mailed' END AS mailed, spend_band,
        spend_before, spend_last_8w, spend_next_8w, used_coupon::INT AS used_coupon
FROM coupon_test ORDER BY 1, 2
) TO STDOUT WITH (FORMAT csv, HEADER true) \g powerbi/data/fact_coupon_test.csv
