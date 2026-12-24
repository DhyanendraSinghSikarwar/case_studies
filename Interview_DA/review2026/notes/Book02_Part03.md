# Book02_Part03: review notes (2026-12-24)

Checked: SQL run in SQLite (LATERAL, SEMI/ANTI in DuckDB 2.0.1), pandas run, query plans reproduced.

## Fixed
- Pandas blocks: short variable names (cust, items, prod) now explained.
- Q4, Q11: unclear follow-up answers rewritten.
- Q52: SQL Server does not silently convert text like 'E104'; it raises an error.
- Q58, Q63, Q65: wording made accurate (UNION, FULL JOIN emulation, nested-loop example).
- Q67: LATERAL query now run in DuckDB. Q75: variant labels A/B made consistent.
- Q76: removed a no-op pandas rename.
- Cross-references wrapped in double braces.

## Added
- Follow-up chains in Q14 and Q74 (including checking an AI-written join query).
- Stars: Q69 and Q74 raised to ⭐⭐.

## Unresolved
- Company "asked at" reports were not re-verified.
- MySQL/MariaDB still described as lacking FULL OUTER JOIN; search showed no change for MySQL,
  MariaDB and MySQL 9.7 release notes were not confirmed.
