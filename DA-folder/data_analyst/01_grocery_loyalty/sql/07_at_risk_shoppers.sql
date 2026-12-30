-- STEP 7. Which regular shoppers are buying less? Compared with their OWN habit, not with an average shopper.
--
-- Regular shopper on a date : 10 or more visit days so far, usual gap of 14 days or less,
--                             and at least $50 spent in the 8 weeks before last.
-- Spending less             : last 8 weeks are 30% or more below the 8 weeks before them.
-- Overdue                   : not seen for more than twice their own usual gap.
-- High risk = both. Medium risk = spending less only. Watch = overdue only.
SET search_path = grocery;

CREATE OR REPLACE FUNCTION shopper_status(as_of DATE)
RETURNS TABLE (household_id INT, usual_gap NUMERIC, days_since_visit INT, spend_before NUMERIC, spend_last_8w NUMERIC,
               spend_next_8w NUMERIC, status TEXT)
LANGUAGE sql STABLE AS $$
    WITH habit AS (
        SELECT v.household_id, COUNT(*) AS visit_days,
               (MAX(v.visit_date) - MIN(v.visit_date))::NUMERIC / NULLIF(COUNT(*) - 1, 0) AS usual_gap,
               as_of - MAX(v.visit_date) AS days_since_visit,
               COALESCE(SUM(v.sales) FILTER (WHERE v.visit_date >  as_of - 112 AND v.visit_date <= as_of - 56), 0) AS spend_before,
               COALESCE(SUM(v.sales) FILTER (WHERE v.visit_date >  as_of - 56), 0) AS spend_last_8w
        FROM grocery.visits v WHERE v.visit_date <= as_of GROUP BY v.household_id
    ), later AS (                     -- what happened next: used only to test the rule
        SELECT v.household_id, SUM(v.sales) AS spend_next_8w
        FROM grocery.visits v WHERE v.visit_date > as_of AND v.visit_date <= as_of + 56 GROUP BY v.household_id
    )
    SELECT h.household_id, ROUND(h.usual_gap, 1), h.days_since_visit, h.spend_before, h.spend_last_8w,
           COALESCE(l.spend_next_8w, 0),
           CASE WHEN h.spend_last_8w <= 0.7 * h.spend_before AND h.days_since_visit > 2 * h.usual_gap THEN '1. High risk'
                WHEN h.spend_last_8w <= 0.7 * h.spend_before THEN '2. Medium risk'
                WHEN h.days_since_visit > 2 * h.usual_gap    THEN '3. Watch'
                ELSE '4. Healthy' END
    FROM habit h LEFT JOIN later l USING (household_id)
    WHERE h.visit_days >= 10 AND h.usual_gap <= 14 AND h.spend_before >= 50
$$;

-- 7a. Test the rule on three past dates. Did flagged shoppers really spend less in the NEXT 8 weeks?
COPY (
SELECT  d.as_of, s.status, COUNT(*) AS shoppers,
        ROUND(100.0 * SUM(s.spend_last_8w) / SUM(s.spend_before), 1) AS last_8w_pct_of_before,
        ROUND(100.0 * SUM(s.spend_next_8w) / SUM(s.spend_before), 1) AS next_8w_pct_of_before,
        ROUND(100.0 * AVG(CASE WHEN s.spend_next_8w = 0 THEN 1 ELSE 0 END), 1) AS bought_nothing_next_pct
FROM (VALUES (DATE '2017-06-30'), (DATE '2017-08-31'), (DATE '2017-10-31')) d(as_of)
CROSS JOIN LATERAL shopper_status(d.as_of) s
GROUP BY 1, 2 ORDER BY 1, 2
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/07a_rule_test.csv

-- 7b. The position on 31 Dec 2017.
COPY (
SELECT  status, COUNT(*) AS shoppers, ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS shoppers_pct,
        ROUND(SUM(spend_before)) AS spend_before, ROUND(SUM(spend_last_8w)) AS spend_last_8w,
        ROUND(SUM(spend_last_8w) - SUM(spend_before)) AS change_in_spend
FROM shopper_status('2017-12-31') GROUP BY status ORDER BY status
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/07b_status_31_dec.csv

-- 7c. The call list: high and medium risk shoppers, biggest drop first.
COPY (
SELECT  household_id, status, usual_gap, days_since_visit, spend_before, spend_last_8w, spend_before - spend_last_8w AS drop_in_spend
FROM shopper_status('2017-12-31') WHERE status < '3' ORDER BY status, drop_in_spend DESC
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/07c_at_risk_list.csv
