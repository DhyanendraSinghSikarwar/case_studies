-- 2. CHECK. Know what is wrong with the data before using it.
CREATE OR REPLACE TABLE quality_checks AS
SELECT 1 AS no, 'Rows' AS check_name, COUNT(*) AS result, 'All actions in the file' AS what_i_did FROM raw_events
UNION ALL
SELECT 2, 'Exact copies of a row',
       (SELECT COUNT(*) FROM raw_events) - (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM raw_events)),
       'Kept one of each'
UNION ALL
SELECT 3, 'Rows with no visit id', COUNT(*) FILTER (user_session IS NULL),
       'Left out: they cannot be placed in a visit' FROM raw_events
UNION ALL
SELECT 4, 'Visit ids shared by two or more people', COUNT(*),
       'Built my own visit id from person + visit' FROM
       (SELECT user_session FROM raw_events WHERE user_session IS NOT NULL
        GROUP BY user_session HAVING COUNT(DISTINCT user_id) > 1)
UNION ALL
SELECT 5, 'Rows with no product type', COUNT(*) FILTER (category IS NULL),
       'Kept, shown as "Not labelled"' FROM raw_events
UNION ALL
SELECT 6, 'Rows with a price of zero or less', COUNT(*) FILTER (price <= 0), 'None found' FROM raw_events
UNION ALL
SELECT 7, 'Event names other than view, cart, purchase',
       COUNT(*) FILTER (event_type NOT IN ('view', 'cart', 'purchase')), 'None found' FROM raw_events
UNION ALL
SELECT 8, 'Products whose price ever changes', COUNT(*),
       'None. The file seems to store one price per product, so a price rise cannot be seen' FROM
       (SELECT product_id FROM raw_events GROUP BY product_id HAVING COUNT(DISTINCT price) > 1)
ORDER BY no;
