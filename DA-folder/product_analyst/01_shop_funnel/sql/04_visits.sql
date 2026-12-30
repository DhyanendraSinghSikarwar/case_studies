-- 4. VISITS. Turn many actions into one row per visit. This is the table most questions need.
CREATE OR REPLACE TABLE visits AS
WITH one_row_per_visit AS (
    SELECT
        visit_id,
        user_id,
        MIN(event_time)                                             AS started_at,
        MIN(event_time) FILTER (event_type = 'view')                AS first_view,
        MIN(event_time) FILTER (event_type = 'cart')                AS first_cart,
        MIN(event_time) FILTER (event_type = 'purchase')            AS first_purchase,
        MAX(event_time) FILTER (event_type = 'purchase')            AS last_purchase,
        COUNT(DISTINCT product_id) FILTER (event_type = 'view')     AS products_viewed,
        SUM(price) FILTER (event_type = 'purchase')                 AS revenue,
        -- The first product seen. product_id breaks ties when two actions share the same second.
        ARG_MIN(category, ROW(event_time, product_id))              AS first_category,
        ARG_MIN(price,    ROW(event_time, product_id))              AS first_price
    FROM events
    GROUP BY visit_id, user_id
)
SELECT
    *,
    -- What happened at all in the visit ("open" steps)
    first_view     IS NOT NULL AS did_view,
    first_cart     IS NOT NULL AS did_cart,
    first_purchase IS NOT NULL AS did_buy,
    -- What happened in the right order: view, then cart, then buy ("strict" steps)
    COALESCE(first_cart >= first_view, FALSE) AS cart_after_view,
    COALESCE(first_cart >= first_view AND last_purchase >= first_cart, FALSE) AS buy_after_cart,
    -- 1 = this person's first visit in the file, 2 = second, and so on
    ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY started_at, visit_id) AS visit_no,
    CASE
        WHEN started_at <  TIMESTAMP '2020-10-01' THEN 'Sep (part month)'
        WHEN started_at <  TIMESTAMP '2020-12-01' THEN 'Oct to Nov'
        WHEN started_at <  TIMESTAMP '2021-01-01' THEN 'Dec'
        ELSE 'Jan to Feb'
    END AS period,
    CASE
        WHEN first_category = 'computers.components.videocards' THEN 'Video cards'
        ELSE 'Everything else'
    END AS product_group,
    CASE
        WHEN first_price <  25 THEN '1. Under $25'
        WHEN first_price < 100 THEN '2. $25 to $99'
        WHEN first_price < 300 THEN '3. $100 to $299'
        ELSE '4. $300 and over'
    END AS price_band
FROM one_row_per_visit;
