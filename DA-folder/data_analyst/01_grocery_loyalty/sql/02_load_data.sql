-- STEP 2. Load the seven CSV files. Run from the project folder, because the paths are relative.
SET search_path = grocery;
\copy products              FROM 'data/raw/products.csv'              WITH (FORMAT csv, HEADER true)
\copy demographics          FROM 'data/raw/demographics.csv'          WITH (FORMAT csv, HEADER true)
\copy transactions          FROM 'data/raw/transactions.csv'          WITH (FORMAT csv, HEADER true)
\copy campaign_descriptions FROM 'data/raw/campaign_descriptions.csv' WITH (FORMAT csv, HEADER true)
\copy campaigns             FROM 'data/raw/campaigns.csv'             WITH (FORMAT csv, HEADER true)
\copy coupons               FROM 'data/raw/coupons.csv'               WITH (FORMAT csv, HEADER true)
\copy coupon_redemptions    FROM 'data/raw/coupon_redemptions.csv'    WITH (FORMAT csv, HEADER true)

CREATE INDEX ix_tx_household ON transactions (household_id, transaction_timestamp);
CREATE INDEX ix_tx_product   ON transactions (product_id);
ANALYZE;
