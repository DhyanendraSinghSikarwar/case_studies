-- STEP 2. Keep only tests that can answer the question: the headline changes, the picture stays the same.
-- Headline and picture are the only things readers saw (the archive's own notes say so).
SET search_path = headlines;

CREATE TABLE tests AS
SELECT  part, test_id, MIN(created_at)::DATE AS test_date, COUNT(*) AS versions,
        SUM(impressions) AS impressions, SUM(clicks) AS clicks,
        COUNT(DISTINCT headline)                 AS different_headlines,
        COUNT(DISTINCT COALESCE(picture_id,''))  AS different_pictures,
        COUNT(*) FILTER (WHERE winner)           AS winners_chosen,
        -- The archive's authors warn that people were not split at random in tests made in this period.
        MIN(created_at) >= '2013-06-25' AND MIN(created_at) < '2014-01-11' AS faulty_period,
        -- Chi-square distance from an equal split of people between versions. Turned into a p-value in Python.
        SUM(impressions * impressions::NUMERIC) * COUNT(*) / SUM(impressions) - SUM(impressions) AS split_chi_square
FROM packages GROUP BY part, test_id;

-- What each rule removes, one after the other.
COPY (
SELECT  part, COUNT(*) AS all_tests,
        COUNT(*) FILTER (WHERE versions < 2 OR different_pictures > 1 OR different_headlines < versions) AS not_headline_only,
        COUNT(*) FILTER (WHERE versions >= 2 AND different_pictures = 1 AND different_headlines = versions AND faulty_period) AS faulty_period,
        COUNT(*) FILTER (WHERE versions >= 2 AND different_pictures = 1 AND different_headlines = versions AND NOT faulty_period) AS headline_tests_left
FROM tests GROUP BY part ORDER BY part DESC
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/02_tests_kept.csv

-- Every test, for the split check in Python.
COPY (SELECT part, test_id, versions, faulty_period, ROUND(split_chi_square, 4) AS split_chi_square FROM tests ORDER BY 1, 2
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/02_all_tests_split.csv

-- STEP 3. Click rate and rank of every headline in the tests that are left.
COPY (
SELECT  p.part, p.test_id, t.test_date, p.headline, p.impressions, p.clicks,
        ROUND(100.0 * p.clicks / p.impressions, 3) AS click_rate_pct,
        RANK() OVER (PARTITION BY p.part, p.test_id ORDER BY p.clicks::NUMERIC / p.impressions DESC) AS rank_in_test,
        p.winner::INT AS editors_pick, t.versions, t.winners_chosen, ROUND(t.split_chi_square, 4) AS split_chi_square
FROM packages p JOIN tests t USING (part, test_id)
WHERE t.versions >= 2 AND t.different_pictures = 1 AND t.different_headlines = t.versions AND NOT t.faulty_period
ORDER BY p.part, t.test_date, p.test_id, rank_in_test, p.headline
) TO STDOUT WITH (FORMAT csv, HEADER true) \g outputs/03_headline_click_rates.csv
