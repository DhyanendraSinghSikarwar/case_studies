-- 1. LOAD the four files. "Learner" here means one person on one course run:
-- somebody who takes two courses counts twice, because they can stay on one and leave the other.
CREATE OR REPLACE TABLE raw_learners AS
SELECT code_module || ' ' || code_presentation AS course_run,
       code_module AS course, code_presentation AS start_group, id_student,
       date_registration AS joined_day, date_unregistration AS left_day, final_result
FROM read_parquet('data/raw/learners.parquet');

CREATE OR REPLACE TABLE raw_visits AS
SELECT v.code_module || ' ' || v.code_presentation AS course_run,
       v.id_student, v.date AS day, p.activity_type, v.sum_click AS clicks
FROM read_parquet('data/raw/page_visits.parquet') v
JOIN read_parquet('data/raw/pages.parquet') p USING (id_site, code_module, code_presentation);
