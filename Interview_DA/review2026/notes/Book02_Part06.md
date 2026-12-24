# Book02_Part06 (52 -> 53 questions)
Fixed:
- IGNORE NULLS claims (Q16, Q21, Q43, Q45) updated: PostgreSQL 19 and SQL Server 2022 support it.
- Q40, Q49 DuckDB queries now run in DuckDB 2.0.1 and labelled so (outputs match).
- Q37-Q52 table-only CREATE TABLE blocks now say to load the sample rows first.
- Pandas blocks now name their DataFrames (emp, ds, ms, ties).
- Q50 "overflows" reworded; all cross-refs wrapped.
Added:
- Q53 (live task: fix a broken month-over-month growth query; SQL and pandas run); follow-ups on Q5.
Unresolved:
- Dialect claims for engines other than SQLite/DuckDB are not run (from memory, as labelled).
