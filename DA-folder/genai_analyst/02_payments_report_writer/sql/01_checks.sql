-- Checks on the raw data. Every row must say ok, or the report does not run.
WITH d AS (SELECT state, quarter, SUM(payments) AS payments, SUM(value_rupees) AS value_rupees FROM district_quarter GROUP BY ALL)
SELECT 'every state has every quarter' AS check_name,
       CASE WHEN COUNT(*) = COUNT(DISTINCT state) * COUNT(DISTINCT quarter) THEN 'ok' ELSE 'PROBLEM' END AS result FROM state_quarter
UNION ALL
SELECT 'one row per state and quarter', CASE WHEN COUNT(*) = COUNT(DISTINCT (state, quarter)) THEN 'ok' ELSE 'PROBLEM' END FROM state_quarter
UNION ALL
SELECT 'shop + person + bill payments = all payments',
       CASE WHEN MAX(ABS(shop_payments + person_payments + COALESCE(bill_payments, 0) - payments)) = 0 THEN 'ok' ELSE 'PROBLEM' END FROM state_quarter
UNION ALL
SELECT 'districts add up to the state (payments)', CASE WHEN MAX(ABS(d.payments - s.payments)) = 0 THEN 'ok' ELSE 'PROBLEM' END
FROM state_quarter s JOIN d USING (state, quarter)
UNION ALL
SELECT 'districts add up to the state (rupees, within 0.001%)',
       CASE WHEN MAX(ABS(d.value_rupees / s.value_rupees - 1)) < 0.00001 THEN 'ok' ELSE 'PROBLEM' END
FROM state_quarter s JOIN d USING (state, quarter);
