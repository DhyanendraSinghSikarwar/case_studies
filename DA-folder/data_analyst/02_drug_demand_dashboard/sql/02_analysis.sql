-- STEP 3. The same questions the dashboard answers, in SQL. Used to check the dashboard.
SET search_path = drugs;

-- 1. Totals per year.
COPY (
WITH t AS (SELECT year, SUM(claims) AS claims, SUM(spend) AS spend FROM fact_drug_year GROUP BY year)
SELECT  year, claims, ROUND(spend, 2) AS spend, ROUND(spend / claims, 2) AS cost_per_claim,
        ROUND(100 * (spend / LAG(spend) OVER (ORDER BY year) - 1), 1) AS spend_growth_pct,
        ROUND(100.0 * (claims / (LAG(claims) OVER (ORDER BY year))::NUMERIC - 1), 1) AS claims_growth_pct
FROM t ORDER BY year
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/02_totals_by_year.csv

-- 2. Why did spend grow from 2020 to 2024? Split for every medicine:
--      more prescriptions = change in claims  x average cost per claim of the two years
--      cost per claim     = change in cost    x average claims of the two years
--    The two parts add up exactly to the change. A medicine with no 2020 sales is "new since 2020".
DROP VIEW IF EXISTS growth_split;
CREATE VIEW growth_split AS
WITH p AS (
    SELECT d.drug_id, d.drug, d.diabetes_group,
           COALESCE(a.claims, 0) AS c0, COALESCE(b.claims, 0) AS c1, COALESCE(a.spend, 0) AS s0, COALESCE(b.spend, 0) AS s1
    FROM dim_drug d
    LEFT JOIN fact_drug_year a ON a.drug_id = d.drug_id AND a.year = 2020
    LEFT JOIN fact_drug_year b ON b.drug_id = d.drug_id AND b.year = 2024
)
SELECT *, s1 - s0 AS change,
       CASE WHEN c0 > 0 AND c1 > 0 THEN (c1 - c0) * (s0 / c0 + s1 / c1) / 2 ELSE 0 END AS from_more_claims,
       CASE WHEN c0 > 0 AND c1 > 0 THEN (s1 / c1 - s0 / c0) * (c0 + c1) / 2 ELSE 0 END AS from_cost_per_claim,
       CASE WHEN c0 = 0 THEN s1 ELSE 0 END                                             AS from_new_medicines
FROM p;

COPY (
SELECT  ROUND(SUM(s0) / 1e9, 2) AS spend_2020_bn, ROUND(SUM(from_more_claims) / 1e9, 2) AS more_prescriptions_bn,
        ROUND(SUM(from_new_medicines) / 1e9, 2) AS new_medicines_bn, ROUND(SUM(from_cost_per_claim) / 1e9, 2) AS cost_per_claim_bn,
        ROUND(SUM(s1) / 1e9, 2) AS spend_2024_bn,
        ROUND(SUM(change - from_more_claims - from_cost_per_claim - from_new_medicines), 2) AS unexplained
FROM growth_split
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/03_growth_split_total.csv

-- 3. The medicines that grew most and fell most.
COPY (
(SELECT 'Grew most' AS list, drug, ROUND(s0/1e9,2) AS spend_2020_bn, ROUND(s1/1e9,2) AS spend_2024_bn, ROUND(change/1e9,2) AS change_bn,
        ROUND(from_more_claims/1e9,2) AS more_prescriptions_bn, ROUND(from_cost_per_claim/1e9,2) AS cost_per_claim_bn, ROUND(from_new_medicines/1e9,2) AS new_medicine_bn
 FROM growth_split ORDER BY change DESC LIMIT 10)
UNION ALL
(SELECT 'Fell most', drug, ROUND(s0/1e9,2), ROUND(s1/1e9,2), ROUND(change/1e9,2), ROUND(from_more_claims/1e9,2), ROUND(from_cost_per_claim/1e9,2), ROUND(from_new_medicines/1e9,2)
 FROM growth_split ORDER BY change LIMIT 10)
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/04_biggest_changes.csv

-- 4. Rank of the top medicines each year.   (RANK)
COPY (
WITH r AS (SELECT f.year, d.drug, f.spend, RANK() OVER (PARTITION BY f.year ORDER BY f.spend DESC) AS rank_in_year,
                  100 * f.spend / SUM(f.spend) OVER (PARTITION BY f.year) AS share_pct
           FROM fact_drug_year f JOIN dim_drug d USING (drug_id))
SELECT  drug, MAX(rank_in_year) FILTER (WHERE year = 2020) AS rank_2020, MAX(rank_in_year) FILTER (WHERE year = 2024) AS rank_2024,
        ROUND(MAX(share_pct) FILTER (WHERE year = 2024), 1) AS share_2024_pct
FROM r GROUP BY drug HAVING MAX(rank_in_year) FILTER (WHERE year = 2024) <= 10 ORDER BY rank_2024
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/05_top10_ranks.csv

-- 5. Newer diabetes medicines: groups over time, national.
COPY (
SELECT  d.diabetes_group, f.year, SUM(f.claims) AS claims, ROUND(SUM(f.spend)/1e9, 2) AS spend_bn, ROUND(SUM(f.spend)/SUM(f.claims), 0) AS cost_per_claim
FROM fact_drug_year f JOIN dim_drug d USING (drug_id) WHERE d.diabetes_group <> 'Other medicine' GROUP BY 1, 2 ORDER BY 1, 2
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/06_diabetes_groups.csv

-- 6. States: growth 2020 to 2024 for the newer diabetes medicines, split the same way (group level inside each state).
COPY (
WITH g AS (
    SELECT s.state, s.region, d.drug_id,
           COALESCE(SUM(f.claims) FILTER (WHERE f.year = 2020), 0) AS c0, COALESCE(SUM(f.claims) FILTER (WHERE f.year = 2024), 0) AS c1,
           COALESCE(SUM(f.spend)  FILTER (WHERE f.year = 2020), 0) AS s0, COALESCE(SUM(f.spend)  FILTER (WHERE f.year = 2024), 0) AS s1
    FROM fact_state_drug_year f JOIN dim_state s USING (state_id) JOIN dim_drug d USING (drug_id)
    GROUP BY 1, 2, 3)
SELECT  state, region, ROUND(SUM(s0)/1e6) AS spend_2020_mn, ROUND(SUM(s1)/1e6) AS spend_2024_mn,
        ROUND(100*(SUM(s1)/SUM(s0) - 1), 0) AS spend_growth_pct, ROUND(100.0*(SUM(c1)/SUM(c0) - 1), 0) AS claims_growth_pct,
        ROUND(SUM(s0)/SUM(c0), 0) AS cost_per_claim_2020, ROUND(SUM(s1)/SUM(c1), 0) AS cost_per_claim_2024,
        ROUND(100 * SUM(CASE WHEN c0 > 0 AND c1 > 0 THEN (c1-c0)*(s0/c0+s1/c1)/2 ELSE 0 END) / SUM(s1-s0), 0) AS pct_of_growth_from_more_claims,
        ROUND(100 * SUM(CASE WHEN c0 = 0 THEN s1 ELSE 0 END) / SUM(s1-s0), 0) AS pct_of_growth_from_new_medicines
FROM g GROUP BY 1, 2 ORDER BY spend_growth_pct DESC
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/07_states.csv

-- 7. Regions.
COPY (
SELECT  s.region, ROUND(SUM(f.spend) FILTER (WHERE f.year=2020)/1e9, 2) AS spend_2020_bn, ROUND(SUM(f.spend) FILTER (WHERE f.year=2024)/1e9, 2) AS spend_2024_bn,
        ROUND(100*(SUM(f.spend) FILTER (WHERE f.year=2024) / SUM(f.spend) FILTER (WHERE f.year=2020) - 1), 0) AS growth_pct
FROM fact_state_drug_year f JOIN dim_state s USING (state_id) GROUP BY 1 ORDER BY growth_pct DESC
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/08_regions.csv
