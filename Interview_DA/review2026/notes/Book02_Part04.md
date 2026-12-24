# Book02_Part04: review notes (2026-12-24)

Checked: SQL run in SQLite (ANY/ALL and LATERAL in DuckDB 2.0.1), pandas run, query plans reproduced.

## Fixed
- Sample tables that had no name are now labelled (employees, departments, products, order_items).
- Q2: grammar. Q26, Q46: blocks marked "not run" are now run in DuckDB.
- Q37: where WITH goes in an INSERT was wrong for SQL Server.
- Q38, Q52: SQLite does not require the RECURSIVE keyword.
- Q38: Oracle `FROM dual` limited to releases before 23; MySQL 8.0 end-of-life note added.
- Q39: example now says the query uses the CTE only once.
- Cross-references wrapped in double braces.

## Added
- Follow-up chains in Q5, Q7, Q16 (checking AI-written SQL) and Q25 (second highest).
- Stars: Q11 and Q20 raised to ⭐⭐⭐ (judgement).
- No new questions.

## Unresolved
- Database release years in Q38 and company "asked at" reports were not re-verified.
