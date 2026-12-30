-- 5. WHO MAKES UP THE ACTIVE USERS EACH WEEK? October 2013 group.
-- new = first week ever, kept = active last week too, back = returned after a gap, lost = active last week, not now.
-- Check on every line: active now = new + kept + back.
CREATE OR REPLACE TABLE q05_growth_accounting AS
WITH grid AS (                            -- every learner with every week, active or not
    SELECT l.course_run, l.id_student, w.week_no
    FROM learners l CROSS JOIN (SELECT UNNEST(RANGE(1, 33)) AS week_no) w
    WHERE l.start_group = '2013J'
), flagged AS (
    SELECT g.*, a.id_student IS NOT NULL AS active
    FROM grid g LEFT JOIN weekly a USING (course_run, id_student, week_no)
), history AS (
    SELECT *,
           COALESCE(LAG(active) OVER w, FALSE) AS active_last_week,
           COALESCE(BOOL_OR(active) OVER (w ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING), FALSE) AS seen_before
    FROM flagged
    WINDOW w AS (PARTITION BY course_run, id_student ORDER BY week_no)
)
SELECT week_no,
       COUNT(*) FILTER (active)                                             AS active_now,
       COUNT(*) FILTER (active AND NOT seen_before)                         AS new_learners,
       COUNT(*) FILTER (active AND active_last_week)                        AS kept,
       COUNT(*) FILTER (active AND seen_before AND NOT active_last_week)    AS came_back,
       COUNT(*) FILTER (NOT active AND active_last_week)                    AS lost
FROM history GROUP BY week_no ORDER BY week_no;
