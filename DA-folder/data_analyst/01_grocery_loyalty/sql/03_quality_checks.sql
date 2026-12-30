-- STEP 3. Check the data before using it. One row per check, so the result reads like a checklist.
SET search_path = grocery;

COPY (
WITH checks AS (
    SELECT 1 AS no, 'Rows in transactions' AS check_name, COUNT(*)::NUMERIC AS found,
           'Expected 1,469,307 (stated by the data package)' AS what_it_means FROM transactions
    UNION ALL
    SELECT 2, 'Shoppers with at least one purchase', COUNT(DISTINCT household_id), 'All loyalty card holders' FROM transactions
    UNION ALL
    SELECT 3, 'Same product twice in one basket', COUNT(*), 'Zero means basket + product is a safe key'
    FROM (SELECT 1 FROM transactions GROUP BY basket_id, product_id HAVING COUNT(*) > 1) d
    UNION ALL
    SELECT 4, 'Baskets that belong to two shoppers', COUNT(*), 'Zero is correct'
    FROM (SELECT 1 FROM transactions GROUP BY basket_id HAVING COUNT(DISTINCT household_id) > 1) d
    UNION ALL
    SELECT 5, 'Lines with no quantity and no sale value', COUNT(*), 'Empty lines. Removed in step 4'
    FROM transactions WHERE quantity = 0 AND sales_value = 0
    UNION ALL
    SELECT 6, 'Lines whose product is not in the product file', COUNT(*), 'Shown as Unknown product'
    FROM transactions t LEFT JOIN products p USING (product_id) WHERE p.product_id IS NULL
    UNION ALL
    SELECT 7, 'Petrol lines', COUNT(*), 'Quantity is not in items (thousands per line). Kept apart from groceries'
    FROM transactions t JOIN products p USING (product_id) WHERE p.product_type LIKE 'GASOLINE%'
    UNION ALL
    SELECT 8, 'Largest quantity on one petrol line', MAX(quantity), 'Shows why quantity cannot be summed blindly'
    FROM transactions t JOIN products p USING (product_id) WHERE p.product_type LIKE 'GASOLINE%'
    UNION ALL
    SELECT 9, 'Largest quantity on one other line', MAX(quantity), 'Reasonable for a shop'
    FROM transactions t LEFT JOIN products p USING (product_id) WHERE COALESCE(p.product_type,'') NOT LIKE 'GASOLINE%'
    UNION ALL
    SELECT 10, 'Lines dated after 31 Dec 2017', COUNT(*), 'A few hours of 1 Jan 2018. Removed so that the year has 12 full months'
    FROM transactions WHERE transaction_timestamp >= '2018-01-01'
    UNION ALL
    SELECT 11, 'Repeated rows in coupons', COUNT(*) - COUNT(DISTINCT (coupon_upc, product_id, campaign_id)), 'Would double count in a join, so coupons is never joined to sales'
    FROM coupons
    UNION ALL
    SELECT 12, 'Redemptions by a shopper who was not sent the campaign', COUNT(*), 'Zero is correct'
    FROM coupon_redemptions r LEFT JOIN campaigns c USING (campaign_id, household_id) WHERE c.household_id IS NULL
    UNION ALL
    SELECT 13, 'Redemptions outside the campaign dates', COUNT(*), 'Zero is correct'
    FROM coupon_redemptions r JOIN campaign_descriptions d USING (campaign_id)
    WHERE r.redemption_date NOT BETWEEN d.start_date AND d.end_date
    UNION ALL
    SELECT 14, 'Shoppers with age and income details', COUNT(*), 'About a third, so no result here is split by age for all shoppers' FROM demographics
)
SELECT * FROM checks ORDER BY no
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/03_quality_checks.csv
