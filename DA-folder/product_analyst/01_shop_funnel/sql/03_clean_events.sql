-- 3. CLEAN. Apply the decisions from step 2 once, so every later query uses the same rows.
CREATE OR REPLACE TABLE events AS
SELECT DISTINCT
    event_time,
    event_type,
    product_id,
    COALESCE(category, 'Not labelled') AS category,
    brand,
    price,
    user_id,
    user_id || '-' || user_session AS visit_id
FROM raw_events
WHERE user_session IS NOT NULL;
