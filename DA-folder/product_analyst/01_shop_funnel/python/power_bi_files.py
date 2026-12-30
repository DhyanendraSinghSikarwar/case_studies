"""Writes the small tables that the Power BI dashboard reads, and the numbers to check it against."""
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
PBI = ROOT / "powerbi"
TABLES = {
    # One row per day and group. Only counts and sums are stored: rates are worked out in Power BI,
    # because the average of many small rates is not the true rate.
    "fact_daily": """
        SELECT started_at::DATE AS date, product_group,
               SPLIT_PART(first_category, '.', 1) AS product_type, price_band,
               CASE WHEN visit_no = 1 THEN 'First visit' ELSE 'Return visit' END AS visit_type,
               COUNT(*) AS visits,
               COUNT(*) FILTER (did_cart) AS cart_visits,
               COUNT(*) FILTER (did_buy) AS buying_visits,
               COUNT(*) FILTER (did_cart AND did_buy) AS cart_buying_visits,
               ROUND(COALESCE(SUM(revenue), 0), 2) AS revenue
        FROM visits GROUP BY ALL ORDER BY ALL""",
    "dim_date": """
        SELECT d::DATE AS date, YEAR(d) AS year, STRFTIME(d, '%b %Y') AS month,
               YEAR(d) * 100 + MONTH(d) AS month_no, DATE_TRUNC('week', d)::DATE AS week_start,
               CASE WHEN d < DATE '2020-10-01' THEN 'Sep (part month)'
                    WHEN d < DATE '2020-12-01' THEN 'Oct to Nov'
                    WHEN d < DATE '2021-01-01' THEN 'Dec' ELSE 'Jan to Feb' END AS period
        FROM RANGE(DATE '2020-09-24', DATE '2021-03-01', INTERVAL 1 DAY) t(d)""",
    "dim_step": """
        SELECT * FROM (VALUES (1, '1. Visited'), (2, '2. Added to cart'), (3, '3. Bought')) t(step_no, step)""",
}
CHECKS = """
    SELECT 'Whole file' AS slice, 'Visits' AS measure, COUNT(*)::DOUBLE AS expected FROM visits
    UNION ALL SELECT 'Whole file', 'Revenue', ROUND(SUM(revenue), 2) FROM visits
    UNION ALL SELECT 'Whole file', 'Cart rate', ROUND(AVG(did_cart::INT), 4) FROM visits
    UNION ALL SELECT 'Whole file', 'Buy rate', ROUND(AVG(did_buy::INT), 4) FROM visits
    UNION ALL SELECT 'Whole file', 'Cart to buy rate', ROUND(AVG(did_buy::INT) FILTER (did_cart), 4) FROM visits
    UNION ALL SELECT 'Whole file', 'Revenue per buying visit', ROUND(SUM(revenue) / COUNT(*) FILTER (did_buy), 2) FROM visits
    UNION ALL SELECT 'Whole file', 'Revenue Oct to Nov', ROUND(SUM(revenue) FILTER (period = 'Oct to Nov'), 2) FROM visits
    UNION ALL SELECT 'Whole file', 'Revenue Jan to Feb', ROUND(SUM(revenue) FILTER (period = 'Jan to Feb'), 2) FROM visits
    UNION ALL SELECT product_group, 'Revenue change %',
        ROUND(SUM(revenue) FILTER (period = 'Jan to Feb') / SUM(revenue) FILTER (period = 'Oct to Nov') - 1, 4)
        FROM visits GROUP BY product_group
    UNION ALL SELECT price_band, 'Cart to buy rate', ROUND(AVG(did_buy::INT) FILTER (did_cart), 4) FROM visits GROUP BY price_band
    ORDER BY ALL"""


def main():
    con = duckdb.connect(str(ROOT / "data" / "shop.duckdb"), read_only=True)
    (PBI / "data").mkdir(parents=True, exist_ok=True)
    for name, query in TABLES.items():
        con.execute(f"COPY ({query}) TO '{(PBI / 'data' / (name + '.csv')).as_posix()}' (HEADER)")
    con.execute(f"COPY ({CHECKS}) TO '{(PBI / 'expected_values.csv').as_posix()}' (HEADER)")
    con.close()


if __name__ == "__main__":
    main()
