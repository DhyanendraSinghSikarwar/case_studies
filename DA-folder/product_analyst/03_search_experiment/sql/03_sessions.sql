-- 3. SESSIONS. One row per session, because sessions (not clicks) were put into groups.
CREATE OR REPLACE TABLE sessions AS
SELECT
    session_id, test_group,
    MIN(event_time)::DATE                                               AS day,
    COUNT(*)                                                            AS events,
    COUNT(DISTINCT page_id) FILTER (action = 'searchResultPage')        AS searches,
    COUNT(DISTINCT page_id) FILTER (action = 'visitPage')               AS clicks,
    COUNT(DISTINCT page_id) FILTER (action = 'searchResultPage' AND n_results = 0) AS empty_searches,
    MIN(result_position) FILTER (action = 'visitPage')                  AS best_position_clicked,
    DATE_DIFF('second', MIN(event_time), MAX(event_time))               AS session_seconds
FROM events
GROUP BY session_id, test_group
HAVING COUNT(*) FILTER (action = 'searchResultPage') > 0;
