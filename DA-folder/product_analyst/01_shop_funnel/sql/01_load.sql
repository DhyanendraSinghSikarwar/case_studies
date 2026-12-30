-- 1. LOAD. One row = one action by one person: a view, a cart or a purchase.
-- Everything arrives as text, so give each column its real type here and nowhere else.
CREATE OR REPLACE TABLE raw_events AS
SELECT
    CAST(REPLACE(event_time, ' UTC', '') AS TIMESTAMP) AS event_time,
    event_type,
    product_id,
    NULLIF(category_code, '') AS category,      -- empty text becomes NULL, so it is easy to count
    NULLIF(brand, '')         AS brand,
    CAST(price AS DOUBLE)     AS price,
    user_id,
    user_session
FROM source_file;                               -- run_all.py points this at the downloaded file
