-- STEP 8. Do coupon mailings bring at-risk shoppers back?
-- For each big (Type A) mailing: take regular shoppers already spending less the day before it started,
-- then compare those who were mailed with those who were not, over the next 8 weeks.
-- WARNING: the store chose whom to mail. Mailed shoppers were bigger spenders to begin with, so shoppers are
-- compared inside the same spend band. Even then this shows a link, not proof that the mailing caused it.
SET search_path = grocery;
DROP TABLE IF EXISTS coupon_test;
CREATE TABLE coupon_test AS
SELECT  d.campaign_id, s.household_id, s.spend_before, s.spend_last_8w, s.spend_next_8w,
        (c.household_id IS NOT NULL) AS mailed,
        EXISTS (SELECT 1 FROM coupon_redemptions r WHERE r.campaign_id = d.campaign_id AND r.household_id = s.household_id) AS used_coupon,
        NTILE(4) OVER (ORDER BY s.spend_before, s.household_id, d.campaign_id) AS spend_band
FROM campaign_descriptions d
CROSS JOIN LATERAL shopper_status(d.start_date - 1) s
LEFT JOIN campaigns c ON c.campaign_id = d.campaign_id AND c.household_id = s.household_id
WHERE d.campaign_type = 'Type A' AND d.start_date BETWEEN '2017-04-22' AND '2017-11-05'  -- 16 weeks of history before, 8 weeks after
  AND s.status < '3';

COPY (
SELECT  mailed, COUNT(*) AS shoppers, ROUND(AVG(spend_before), 2) AS avg_spend_before, ROUND(AVG(spend_last_8w), 2) AS avg_spend_last_8w,
        ROUND(AVG(spend_next_8w), 2) AS avg_spend_next_8w,
        ROUND(100.0 * SUM(spend_next_8w) / SUM(spend_before), 1) AS next_pct_of_before,
        ROUND(100.0 * AVG(CASE WHEN used_coupon THEN 1 ELSE 0 END), 1) AS used_coupon_pct
FROM coupon_test GROUP BY mailed ORDER BY mailed
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/08a_mailed_vs_not.csv

COPY (
SELECT  spend_band, mailed, COUNT(*) AS shoppers, ROUND(AVG(spend_before), 2) AS avg_spend_before,
        ROUND(100.0 * SUM(spend_next_8w) / SUM(spend_before), 1) AS next_pct_of_before
FROM coupon_test GROUP BY spend_band, mailed ORDER BY spend_band, mailed
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/08b_mailed_vs_not_by_band.csv
