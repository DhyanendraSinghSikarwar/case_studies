# Book 3 Part 04 review (2026-12-24)

## Fixed
- Q22: wrong "top 10 percent" filter (`CUME_DIST() > 0.9` on a descending order returns the bottom rows).
- Q20: keyset predicate `(salary, emp_id) < (?, ?)` skipped rows for `salary DESC, emp_id`; OR form given.
- Q38: pandas call grouped by "salary" instead of "dept_id". Q42: garbled top-10 follow-up and explanation.
- Q22, Q38, Q41, Q50: SQLite 3.51.0+ can be built with median() / percentile_cont().
- Q50: IGNORE NULLS is in PostgreSQL 19; dialect table updated (DuckDB 2.0.1 probe); Q3 QUALIFY engine list.
- Q35: derived-table alias is optional from PostgreSQL 16.
- Q29: NULL sort order is documented by SQLite (text said the docs did not say); removed "page I opened" wording (Q37).
- Q25, Q45, Q46 wording; Q5 and Q48 cross-reference forms; header build-process wording replaced.
- Stars re-rated: 15 / 18 / 19.

## Added
- Q51 top 3 per category plus an "Others" row (with the label-collision trap).
- Q52 most frequent value per group (mode), ties and NULLs.

## Checks
- All 52 full Code blocks run with pandas 3.0.5 / SQLite 3.45.1 and match their output blocks.
- checks.py --run: failures are excerpt-only blocks (expected); "stars not sorted" is expected until the reorder script runs.

## Unresolved
- PostgreSQL, MySQL, SQL Server, Oracle, BigQuery, Snowflake, Redshift, Databricks behaviour not executed (hedged).
- PostgreSQL 19, SQL Server 2022 and QUALIFY facts rest on search snippets only.
- "Asked at" tags are source types, not candidate reports.
