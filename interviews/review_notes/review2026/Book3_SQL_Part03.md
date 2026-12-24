# Book 3 Part 03 review (2026-12-24)

## Fixed
- Q5, Q11: plan/call counts depend on the SQLite version (19 and 2 on 3.45.1; 16 and 3 on 3.55.0); both stated.
- Q18: timing in the text (0.2505s) did not match the output (0.2022s).
- Q6, Q11, Q26, Q40: derived-table alias rule; PostgreSQL 16 made the alias optional.
- Q17, Q32, Q40: MySQL has MERGE / NO_MERGE hints for CTEs (text said no hint or "not sure"); PostgreSQL 12 inlining stated.
- Q17: removed internal build wording; header verification paragraph rewritten.
- Q8: "joining to customers multiplies rows" was wrong (many-to-one); now a second one-to-many join.
- Q30: Python integer division by zero raises ZeroDivisionError (not inf).
- Q37: newer SQLite builds may have median() / percentile_cont() (needs SQLITE_ENABLE_PERCENTILE).
- Q40: LATERAL engine list (BigQuery wording) and pointer to Q42.
- Cross-reference forms (Part 2 Q13, Q26 follow-up) fixed. Stars re-rated: 10 / 16 / 16.

## Added
- Q41 upsert from a staging batch (ON CONFLICT, MERGE and MySQL forms hedged), run on SQLite and pandas.
- Q42 LATERAL / CROSS APPLY, run on DuckDB 2.0.1 and pandas.

## Checks
- All 42 full Code blocks run with pandas 3.0.5 / SQLite 3.45.1; outputs match except machine timings (Q18).
- checks.py --run: failures are excerpt-only blocks (expected); "stars not sorted" is expected until the reorder script runs.

## Unresolved
- PostgreSQL, MySQL, SQL Server, Oracle, BigQuery, Snowflake behaviour not executed (hedged in text).
- Evidence from WebSearch snippets only; no page opened.
