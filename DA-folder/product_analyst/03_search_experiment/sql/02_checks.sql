-- 2. CHECK the log itself.
CREATE OR REPLACE TABLE quality_checks AS
SELECT 1 AS no, 'Events' AS check_name, COUNT(*) AS result, 'All rows' AS note FROM events
UNION ALL SELECT 2, 'Event ids used twice', COUNT(*) - COUNT(DISTINCT uuid), 'Should be 0' FROM events
UNION ALL SELECT 3, 'Events with a broken time', COUNT(*) FILTER (event_time IS NULL), 'Kept, but not used for session length' FROM events
UNION ALL SELECT 4, 'Sessions that appear in both groups', COUNT(*), 'Should be 0, or people saw both versions'
    FROM (SELECT session_id FROM events GROUP BY session_id HAVING COUNT(DISTINCT test_group) > 1)
UNION ALL SELECT 5, 'Sessions with no search page at all', COUNT(*), 'The start of the session is missing. Left out of the rates'
    FROM (SELECT session_id FROM events GROUP BY session_id HAVING COUNT(*) FILTER (action = 'searchResultPage') = 0)
ORDER BY no;
