-- 6. STICKINESS. How often do active people come? DAU / WAU: average daily users over weekly users.
-- 7 x DAU/WAU is the number of days an active learner comes in a week.
CREATE OR REPLACE TABLE q06_stickiness AS
WITH d AS (
    SELECT l.started, l.start_group, FLOOR(day / 7)::INT + 1 AS week_no, day,
           COUNT(DISTINCT (course_run, id_student)) AS dau
    FROM daily JOIN learners l USING (course_run, id_student)
    WHERE day BETWEEN 0 AND 69 GROUP BY ALL
), w AS (
    SELECT l.started, week_no, COUNT(*) AS wau
    FROM weekly JOIN learners l USING (course_run, id_student) GROUP BY ALL
)
SELECT d.started, d.week_no, ROUND(AVG(dau)) AS avg_daily_users, ANY_VALUE(wau) AS weekly_users,
       ROUND(AVG(dau) / ANY_VALUE(wau), 3) AS dau_over_wau,
       ROUND(7 * AVG(dau) / ANY_VALUE(wau), 2) AS days_per_week
FROM d JOIN w USING (started, week_no)
GROUP BY d.started, d.start_group, d.week_no ORDER BY d.start_group, d.week_no;
