-- CASE 3, worked answer. Made-up practice data. Try it yourself first.
CREATE OR REPLACE VIEW raw AS SELECT * FROM read_csv('practice_data/case_3_signup_events.csv', all_varchar = true);

-- A. The naive funnel. Two things look wrong: more accounts than PAN submissions, and an unknown event name.
SELECT event, COUNT(*) AS events FROM raw GROUP BY event ORDER BY events DESC;

-- B. Find each fault.
SELECT 1 AS no, 'Rows from the test phone' AS fault, COUNT(*) AS rows_found FROM raw WHERE device_id = 'test-phone'
UNION ALL SELECT 2, 'Events under another spelling', COUNT(*) FROM raw WHERE event = 'otp_verified'
UNION ALL SELECT 3, 'Accounts sent twice', COUNT(*) - COUNT(DISTINCT device_id) FROM raw
    WHERE event = 'Account Created' AND device_id <> 'test-phone'
UNION ALL SELECT 4, 'Events with no user id', COUNT(*) FROM raw WHERE user_id IS NULL AND device_id <> 'test-phone'
ORDER BY no;

-- C. The clock. iOS seems to start 5.5 hours later than Android: iOS writes Indian time, Android writes UTC.
SELECT platform, MIN(time) AS first_event, MAX(time) AS last_event FROM raw WHERE device_id <> 'test-phone' GROUP BY platform;

-- D. Clean once, then count. The device id is the only id that exists on every step.
CREATE OR REPLACE VIEW clean AS
SELECT DISTINCT
    device_id, platform,
    CASE WHEN event = 'otp_verified' THEN 'Otp Verified' ELSE event END AS event,
    CASE WHEN platform = 'iOS' THEN CAST(time AS TIMESTAMP) - INTERVAL '5 hours 30 minutes'
         ELSE CAST(time AS TIMESTAMP) END AS time_utc
FROM raw WHERE device_id <> 'test-phone';

WITH steps(no, event) AS (VALUES (1, 'App Opened'), (2, 'Phone Entered'), (3, 'Otp Verified'), (4, 'Pan Submitted'), (5, 'Account Created')),
     naive AS (SELECT event, COUNT(*) AS events FROM raw GROUP BY event),
     fixed AS (SELECT event, COUNT(DISTINCT device_id) AS people FROM clean GROUP BY event)
SELECT no, event, naive.events AS before_cleaning, people AS after_cleaning,
       ROUND(100.0 * people / LAG(people) OVER (ORDER BY no), 1) AS step_pct
FROM steps JOIN naive USING (event) JOIN fixed USING (event) ORDER BY no;
