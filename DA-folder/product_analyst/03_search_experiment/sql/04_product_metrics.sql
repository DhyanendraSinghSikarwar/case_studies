-- 4. HOW IS SEARCH DOING? The product questions, before any test talk.
CREATE OR REPLACE TABLE q04a_daily AS
SELECT day, test_group, COUNT(*) AS sessions,
       ROUND(100.0 * AVG((clicks > 0)::INT), 1)            AS sessions_with_click_pct,
       ROUND(100.0 * SUM(empty_searches) / SUM(searches), 1) AS searches_with_no_result_pct
FROM sessions WHERE day IS NOT NULL
GROUP BY ALL ORDER BY day, test_group;

-- Which result do people click first in a session?
CREATE OR REPLACE TABLE q04b_first_click AS
WITH first_click AS (
    SELECT session_id, test_group, ARG_MIN(result_position, ROW(event_time, uuid)) AS position
    FROM events WHERE action = 'visitPage' AND event_time IS NOT NULL AND result_position IS NOT NULL
    GROUP BY ALL
)
SELECT CASE WHEN position <= 5 THEN position::VARCHAR WHEN position <= 20 THEN '6 to 20' ELSE 'After 20' END AS position,
       COUNT(*) AS sessions, ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct
FROM first_click GROUP BY 1 ORDER BY 1;
