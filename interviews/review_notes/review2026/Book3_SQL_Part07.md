# Book 3 Part 07 review (2026-12-24)

## Fixed
- Q18: wrong claim that the `ABS(a - b) = 1` self join is an index lookup (it cannot use an index).
- Q10: LAG/LEAD form needs 2(N-1) columns, not 2N-1. Q12: WINDOW clause needs SQLite 3.25, not 3.28.
- Q4 (positional vs consecutive-id wording), Q33 (julianday key is a float), Q39 (streak counts in the example; SQLite named-zone wording).
- Q23: IGNORE NULLS engine list (SQL Server 2022, PostgreSQL 19).
- Removed "opened" page claims, HTTP status remarks and build "Wave" wording; header and evidence note rewritten.
- Stars: Q5, Q12, Q14 to 2; Q32 to 2.

## Added
- Q41: 3+ consecutive calendar months (month-number key).
- Q42: streaks with a grace day (LAG rule; one freeze per streak by recursive CTE).

## Checks
- All 42 full Code blocks run (pandas 3.0.5 / SQLite 3.45.1) and match their Output blocks; only Q36 timings differ (machine-specific).
- "stars not sorted" is expected until the reorder script runs.

## Unresolved
- PostgreSQL, MySQL, BigQuery, Snowflake behaviour not executed (hedged).
- LeetCode statements (180, 601, 603, 1285, 1454, 2173) are from search results and memory.
- "Asked at" tags are source types or judgement, not candidate reports.
