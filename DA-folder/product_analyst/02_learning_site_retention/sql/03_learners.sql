-- 3. THE BASE. Everyone who was still enrolled on day 1. This number never changes later:
-- a learner who leaves in week 5 stays in the bottom of every rate, or the rates would lie.
CREATE OR REPLACE TABLE daily AS          -- one row per learner per active day
SELECT course_run, id_student, day, SUM(clicks) AS clicks
FROM raw_visits
GROUP BY ALL;

CREATE OR REPLACE TABLE learners AS
SELECT
    l.*,
    CASE start_group WHEN '2013B' THEN 'Feb 2013' WHEN '2013J' THEN 'Oct 2013'
                     WHEN '2014B' THEN 'Feb 2014' WHEN '2014J' THEN 'Oct 2014' END AS started,
    COUNT(d.day) FILTER (d.day < 0) > 0            AS looked_before_start,
    COUNT(d.day) FILTER (d.day BETWEEN 0 AND 2)    AS days_active_first_3,
    COUNT(d.day) FILTER (d.day BETWEEN 0 AND 6)    AS days_active_week_1,
    COUNT(d.day) FILTER (d.day BETWEEN 49 AND 55) > 0 AS active_week_8      -- days 49 to 55
FROM raw_learners l
LEFT JOIN daily d USING (course_run, id_student)
WHERE l.left_day IS NULL OR l.left_day > 0
GROUP BY ALL;

CREATE OR REPLACE TABLE weekly AS         -- one row per learner per active week. Week 1 = days 0 to 6
SELECT DISTINCT course_run, id_student, FLOOR(day / 7)::INT + 1 AS week_no
FROM daily
JOIN learners USING (course_run, id_student)
WHERE day >= 0;
