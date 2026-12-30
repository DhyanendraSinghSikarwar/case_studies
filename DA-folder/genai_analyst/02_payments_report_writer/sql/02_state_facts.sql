-- One row per state and quarter with every number the report needs.
CREATE OR REPLACE TABLE state_facts AS
WITH base AS (
    SELECT *,
           LAG(payments, 1)      OVER w AS payments_last_quarter,
           LAG(payments, 4)      OVER w AS payments_last_year,
           LAG(value_rupees, 1)  OVER w AS value_last_quarter,
           LAG(value_rupees, 4)  OVER w AS value_last_year,
           LAG(shop_payments, 4) OVER w AS shop_last_year,
           value_rupees / payments      AS average_payment
    FROM state_quarter
    WINDOW w AS (PARTITION BY state ORDER BY quarter)
)
SELECT state, quarter, payments, value_rupees, registered_users,
       100.0 * (payments / payments_last_quarter - 1)              AS payments_change_quarter,
       100.0 * (payments / payments_last_year - 1)                 AS payments_change_year,
       100.0 * (value_rupees / value_last_quarter - 1)             AS value_change_quarter,
       100.0 * (value_rupees / value_last_year - 1)                AS value_change_year,
       average_payment,
       value_last_year / payments_last_year                        AS average_payment_last_year,
       100.0 * shop_payments / payments                            AS shop_share,
       100.0 * shop_last_year / payments_last_year                 AS shop_share_last_year,
       100.0 * person_payments / payments                          AS person_share,
       100.0 * COALESCE(bill_payments, 0) / payments               AS bill_share,
       RANK() OVER (PARTITION BY quarter ORDER BY payments DESC)   AS rank_in_india
FROM base;

-- The biggest district, and the fastest growing one among districts with at least 1% of the state's payments.
-- If the list of districts is not the same as a year ago, borders have changed and growth per district means nothing. Then it stays empty.
CREATE OR REPLACE TABLE district_facts AS
WITH both_years AS (
    SELECT COALESCE(now.state, old.state) AS state, COALESCE(now.quarter, old.next_year) AS quarter,
           now.district, now.payments, old.payments AS payments_last_year,
           now.district IS NULL OR old.district IS NULL AS only_in_one_year
    FROM district_quarter now
    FULL JOIN (SELECT *, (LEFT(quarter, 4)::INT + 1) || SUBSTR(quarter, 5) AS next_year FROM district_quarter) old
         ON now.state = old.state AND now.district = old.district AND now.quarter = old.next_year
),
shares AS (
    SELECT *, 100.0 * payments / SUM(payments) OVER (PARTITION BY state, quarter) AS share_of_state,
           BOOL_OR(only_in_one_year) OVER (PARTITION BY state, quarter)           AS districts_changed
    FROM both_years
)
SELECT state, quarter, COUNT(district) AS districts, ANY_VALUE(districts_changed) AS districts_changed,
       ARG_MAX(district, payments)       AS biggest_district,
       MAX(share_of_state)               AS biggest_share,
       ARG_MAX(district, payments / payments_last_year) FILTER (WHERE share_of_state >= 1 AND NOT districts_changed)  AS fastest_district,
       100.0 * (MAX(payments / payments_last_year) FILTER (WHERE share_of_state >= 1 AND NOT districts_changed) - 1)  AS fastest_growth
FROM shares GROUP BY state, quarter;
