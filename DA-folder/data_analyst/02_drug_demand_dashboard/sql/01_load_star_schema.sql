-- STEP 2. Load the star schema made by python/01_prepare_data.py into PostgreSQL. Run from the project folder.
DROP SCHEMA IF EXISTS drugs CASCADE;
CREATE SCHEMA drugs;
SET search_path = drugs;
CREATE TABLE dim_year  (year INT PRIMARY KEY);
CREATE TABLE dim_state (state_id TEXT PRIMARY KEY, state TEXT, region TEXT);
CREATE TABLE dim_drug  (drug_id INT PRIMARY KEY, drug TEXT, brand TEXT, generic TEXT, diabetes_group TEXT);
CREATE TABLE fact_drug_year (
    year INT REFERENCES dim_year, drug_id INT REFERENCES dim_drug, claims BIGINT, spend NUMERIC, patients BIGINT,
    PRIMARY KEY (year, drug_id));
CREATE TABLE fact_state_drug_year (
    year INT REFERENCES dim_year, state_id TEXT REFERENCES dim_state, drug_id INT REFERENCES dim_drug, claims BIGINT, spend NUMERIC,
    PRIMARY KEY (year, state_id, drug_id));
\copy dim_year             FROM 'powerbi/data/dim_year.csv'             WITH (FORMAT csv, HEADER true)
\copy dim_state            FROM 'powerbi/data/dim_state.csv'            WITH (FORMAT csv, HEADER true)
\copy dim_drug             FROM 'powerbi/data/dim_drug.csv'             WITH (FORMAT csv, HEADER true)
\copy fact_drug_year       FROM 'powerbi/data/fact_drug_year.csv'       WITH (FORMAT csv, HEADER true)
\copy fact_state_drug_year FROM 'powerbi/data/fact_state_drug_year.csv' WITH (FORMAT csv, HEADER true)
