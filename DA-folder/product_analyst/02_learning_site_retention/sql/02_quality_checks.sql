-- 2. CHECK before trusting anything.
CREATE OR REPLACE TABLE quality_checks AS
SELECT 1 AS no, 'Learners' AS check_name, COUNT(*) AS result, 'One row per person per course run' AS note FROM raw_learners
UNION ALL SELECT 2, 'Rows of clicks', COUNT(*), 'One page, one day, one learner. The same page can appear twice in a day' FROM raw_visits
UNION ALL SELECT 3, 'Clicks by people who are not on the learner list', COUNT(*), 'Should be 0'
    FROM raw_visits v ANTI JOIN raw_learners l USING (course_run, id_student)
UNION ALL SELECT 4, 'Learners who left before day 1', COUNT(*) FILTER (left_day <= 0), 'Left out: the course never had a chance with them' FROM raw_learners
UNION ALL SELECT 5, 'Learners who joined after day 0', COUNT(*) FILTER (joined_day > 0), 'Kept. They are under 1% of learners' FROM raw_learners
UNION ALL SELECT 6, 'Learners who never opened the site', COUNT(*), 'Kept in every rate. Dropping them would make retention look better than it is'
    FROM raw_learners l ANTI JOIN raw_visits v USING (course_run, id_student)
UNION ALL SELECT 7, 'Learners with no joining date', COUNT(*) FILTER (joined_day IS NULL), 'Kept' FROM raw_learners
UNION ALL SELECT 8, 'Earliest day of clicks', MIN(day), 'Day 0 is the day the course starts, so minus days are visits before the start' FROM raw_visits
UNION ALL SELECT 9, 'Latest day of clicks', MAX(day), 'Courses run for about nine months' FROM raw_visits
ORDER BY no;
