-- 7. THE FIRST WEEK. Does early use go together with still being there in week 8?

-- 7a. By number of days active in week 1.
CREATE OR REPLACE TABLE q07a_days_in_week_1 AS
SELECT days_active_week_1, COUNT(*) AS learners,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct,
       ROUND(100.0 * AVG(active_week_8::INT), 1) AS active_week_8_pct
FROM learners GROUP BY days_active_week_1 ORDER BY days_active_week_1;

-- 7b. The same, split by people who looked before the start. Keen people do more of everything,
-- so if the pattern vanished here, keenness alone would explain it.
CREATE OR REPLACE TABLE q07b_split_by_early_look AS
SELECT looked_before_start,
       CASE WHEN days_active_week_1 = 0 THEN '0 days'
            WHEN days_active_week_1 <= 2 THEN '1 to 2 days' ELSE '3 or more days' END AS week_1,
       COUNT(*) AS learners,
       ROUND(100.0 * AVG(active_week_8::INT), 1) AS active_week_8_pct
FROM learners GROUP BY ALL ORDER BY looked_before_start, week_1;

-- 7c. A simple alarm: not seen in the first 3 days. How good is it?
CREATE OR REPLACE TABLE q07c_early_alarm AS
SELECT CASE WHEN days_active_first_3 = 0 THEN 'Alarm: not seen in days 0 to 2' ELSE 'Seen' END AS rule,
       COUNT(*) AS learners,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_of_learners_pct,
       ROUND(100.0 * AVG((NOT active_week_8)::INT), 1) AS gone_by_week_8_pct,
       ROUND(100.0 * COUNT(*) FILTER (NOT active_week_8) / SUM(COUNT(*) FILTER (NOT active_week_8)) OVER (), 1) AS share_of_all_gone_pct
FROM learners GROUP BY 1 ORDER BY 1;
