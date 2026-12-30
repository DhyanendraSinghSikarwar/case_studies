-- STEP 1. Create one table per source file.
-- Names and columns match the CSV files in data/raw. Nothing is cleaned here.
DROP SCHEMA IF EXISTS grocery CASCADE;
CREATE SCHEMA grocery;
SET search_path = grocery;

CREATE TABLE products (
    product_id        BIGINT PRIMARY KEY,
    manufacturer_id   INT,
    department        TEXT,
    brand             TEXT,          -- 'National' or 'Private' (the store's own brand)
    product_category  TEXT,
    product_type      TEXT,
    package_size      TEXT
);

CREATE TABLE demographics (          -- only 801 of the 2,469 shoppers filled this in
    household_id     INT PRIMARY KEY,
    age              TEXT,
    income           TEXT,
    home_ownership   TEXT,
    marital_status   TEXT,
    household_size   TEXT,
    household_comp   TEXT,
    kids_count       TEXT
);

CREATE TABLE transactions (          -- one row per product in a basket
    household_id           INT,
    store_id               INT,
    basket_id              BIGINT,
    product_id             BIGINT,
    quantity               INT,
    sales_value            NUMERIC(10,2),   -- dollars the store received
    retail_disc            NUMERIC(10,2),   -- loyalty card discount
    coupon_disc            NUMERIC(10,2),   -- manufacturer coupon discount
    coupon_match_disc      NUMERIC(10,2),   -- store matching a manufacturer coupon
    week                   INT,
    transaction_timestamp  TIMESTAMP
);

CREATE TABLE campaign_descriptions (
    campaign_id    INT PRIMARY KEY,
    campaign_type  TEXT,
    start_date     DATE,
    end_date       DATE
);

CREATE TABLE campaigns (             -- which shopper was sent which campaign
    campaign_id    INT,
    household_id   INT,
    PRIMARY KEY (campaign_id, household_id)
);

CREATE TABLE coupons (               -- which products each coupon works on
    coupon_upc   BIGINT,
    product_id   BIGINT,
    campaign_id  INT
);

CREATE TABLE coupon_redemptions (
    household_id     INT,
    coupon_upc       BIGINT,
    campaign_id      INT,
    redemption_date  DATE
);
