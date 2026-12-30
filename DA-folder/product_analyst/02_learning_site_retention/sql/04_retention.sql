-- 4. RETENTION. Of everyone who started, how many visited in week 1, 2, 3 ... ?

-- 4a. The cohort table: one line per start group and week.
CREATE OR REPLACE TABLE q04a_cohorts AS
WITH size AS (SELECT started, start_group, COUNT(*) AS starters FROM learners GROUP BY ALL),
     active AS (SELECT started, week_no, COUNT(*) AS active_learners
                FROM weekly JOIN learners USING (course_run, id_student) GROUP BY ALL)
SELECT s.start_group, started, week_no, starters, active_learners,
       ROUND(100.0 * active_learners / starters, 1) AS retention_pct
FROM size s JOIN active USING (started)
WHERE week_no <= 32                       -- the shorter courses end soon after this
ORDER BY s.start_group, week_no;

-- 4b. Did it get worse from Oct 2013 to Oct 2014? Compare week 8, course by course.
CREATE OR REPLACE TABLE q04b_october_by_course AS
SELECT course,
       COUNT(*) FILTER (start_group = '2013J') AS starters_2013,
       COUNT(*) FILTER (start_group = '2014J') AS starters_2014,
       ROUND(100.0 * AVG(active_week_8::INT) FILTER (start_group = '2013J'), 1) AS week_8_pct_2013,
       ROUND(100.0 * AVG(active_week_8::INT) FILTER (start_group = '2014J'), 1) AS week_8_pct_2014
FROM learners WHERE start_group IN ('2013J', '2014J')
GROUP BY course ORDER BY course;

-- 4c. Split the fall: how much comes from the new course (CCC), how much from the courses that ran in both years?
CREATE OR REPLACE TABLE q04c_fall_split AS
WITH r AS (
    SELECT AVG(active_week_8::INT) FILTER (start_group = '2013J')                    AS y2013,
           AVG(active_week_8::INT) FILTER (start_group = '2014J')                    AS y2014,
           AVG(active_week_8::INT) FILTER (start_group = '2014J' AND course <> 'CCC') AS y2014_same_courses
    FROM learners
)
SELECT ROUND(100 * y2013, 1) AS pct_2013, ROUND(100 * y2014, 1) AS pct_2014,
       ROUND(100 * y2014_same_courses, 1) AS pct_2014_without_new_course,
       ROUND(100 * (y2014 - y2013), 1) AS total_change,
       ROUND(100 * (y2014 - y2014_same_courses), 1) AS from_new_course,
       ROUND(100 * (y2014_same_courses - y2013), 1) AS from_same_courses
FROM r;

-- 4d. The holes in weeks 11 to 13. Those weeks fall around Christmas for October starters only.
-- Of the people active in week 10 and missing in week 12, how many were back in weeks 13 to 16?
CREATE OR REPLACE TABLE q04d_winter_break AS
WITH p AS (
    SELECT l.started, l.start_group, l.course_run, l.id_student,
           BOOL_OR(w.week_no = 10) AS w10, BOOL_OR(w.week_no = 12) AS w12,
           BOOL_OR(w.week_no BETWEEN 13 AND 16) AS back
    FROM learners l JOIN weekly w USING (course_run, id_student) GROUP BY ALL
)
SELECT started, COUNT(*) FILTER (w10) AS active_week_10,
       COUNT(*) FILTER (w10 AND NOT w12) AS missing_week_12,
       ROUND(100.0 * COUNT(*) FILTER (w10 AND NOT w12) / COUNT(*) FILTER (w10), 1) AS missing_pct,
       ROUND(100.0 * COUNT(*) FILTER (w10 AND NOT w12 AND back) / COUNT(*) FILTER (w10 AND NOT w12), 1) AS back_by_week_16_pct
FROM p GROUP BY started, start_group ORDER BY start_group;
