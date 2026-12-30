-- The same funnel idea on Google Analytics 4 data, for practice with BigQuery.
-- Data: Google's public sample of its own merchandise shop, 1 Nov 2020 to 31 Jan 2021.
-- Run it in the BigQuery sandbox (free, no card): console.cloud.google.com/bigquery
-- New here compared with the main project: event details sit in a nested list (event_params),
-- and there is one table per day, read together with the * in the table name.

-- QUERY 1. How many people reached each step, by device?
SELECT
  device.category                                                          AS device,
  COUNT(DISTINCT user_pseudo_id)                                           AS people,
  COUNT(DISTINCT IF(event_name = 'view_item', user_pseudo_id, NULL))       AS viewed_a_product,
  COUNT(DISTINCT IF(event_name = 'add_to_cart', user_pseudo_id, NULL))     AS added_to_cart,
  COUNT(DISTINCT IF(event_name = 'begin_checkout', user_pseudo_id, NULL))  AS started_checkout,
  COUNT(DISTINCT IF(event_name = 'purchase', user_pseudo_id, NULL))        AS bought
FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20201101' AND '20210131'
GROUP BY device
ORDER BY people DESC;

-- QUERY 2. A strict funnel inside one visit: each step must come after the one before.
WITH events AS (
  SELECT
    user_pseudo_id,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id') AS visit_no,
    event_name,
    event_timestamp
  FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20201101' AND '20210131'
),
steps AS (
  SELECT
    user_pseudo_id,
    visit_no,
    MIN(IF(event_name = 'view_item', event_timestamp, NULL))      AS viewed_at,
    MIN(IF(event_name = 'add_to_cart', event_timestamp, NULL))    AS cart_at,
    MIN(IF(event_name = 'begin_checkout', event_timestamp, NULL)) AS checkout_at,
    MAX(IF(event_name = 'purchase', event_timestamp, NULL))       AS bought_at
  FROM events
  WHERE visit_no IS NOT NULL
  GROUP BY user_pseudo_id, visit_no
)
SELECT
  COUNT(*)                                                                             AS visits,
  COUNTIF(viewed_at IS NOT NULL)                                                       AS viewed,
  COUNTIF(cart_at >= viewed_at)                                                        AS then_cart,
  COUNTIF(cart_at >= viewed_at AND checkout_at >= cart_at)                             AS then_checkout,
  COUNTIF(cart_at >= viewed_at AND checkout_at >= cart_at AND bought_at >= checkout_at) AS then_bought
FROM steps;
