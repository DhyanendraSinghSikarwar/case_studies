-- STEP 1. Load the two archive files. One row = one version (headline + picture) shown in one test.
DROP SCHEMA IF EXISTS headlines CASCADE;
CREATE SCHEMA headlines;
SET search_path = headlines;
CREATE TABLE packages (
    part           TEXT,         -- exploratory (small, used to set the rules) or confirmatory (large, used for the answer)
    test_id        TEXT,
    created_at     TIMESTAMP,
    headline       TEXT,
    picture_id     TEXT,
    impressions    INT,          -- people who were shown this version
    clicks         INT,
    first_place    BOOLEAN,      -- marked first by the site's own tool
    winner         BOOLEAN       -- chosen by the editors after the test
);
\copy packages FROM 'data/raw/upworthy_exploratory.csv'  WITH (FORMAT csv, HEADER true)
\copy packages FROM 'data/raw/upworthy_confirmatory.csv' WITH (FORMAT csv, HEADER true)
