-- 1. LOAD. One row = one thing that happened in a search session on Wikipedia, 1 to 8 March 2016.
-- Four rows have a broken time (written like 2.0160303e+13, so the hour is lost). They keep their event
-- but get no time, or they would create sessions that seem to last for days.
CREATE OR REPLACE TABLE events AS
SELECT
    uuid,
    TRY_STRPTIME("timestamp", '%Y%m%d%H%M%S')  AS event_time,
    session_id,
    "group"                                    AS test_group,
    action,
    CAST(checkin AS DOUBLE)                    AS seconds_open,
    page_id,
    CAST(CAST(n_results AS DOUBLE) AS INT)       AS n_results,
    CAST(CAST(result_position AS DOUBLE) AS INT) AS result_position
FROM read_csv('data/raw/events_log.csv.gz', all_varchar = true, nullstr = 'NA');
