# Review 2026: Book3_SQL Part 01 (2026-12-24)

## Checked
- Read all 45 answers. All 45 full Code blocks re-run on SQLite 3.45.1 + pandas 3.0.5 (/usr/bin/python3): output identical to every "Output (my run)".

## Fixed
- Q20: CONCAT with NULL was wrong for MySQL (returns NULL; PostgreSQL and SQL Server skip NULLs).
- Q39: MySQL 8.0+ default collation is NO PAD, so trailing spaces count.
- Q41: removed claim that MySQL supports IS NOT DISTINCT FROM; SQL Server 2022 named.
- Q18: SQLite bare column with MIN and MAX together: row choice is unspecified.
- Q6: MySQL divide-by-zero behaviour. Q9, Q23, Q24, Q14: Oracle 23ai/26ai now has GROUP BY alias and BOOLEAN.
- Q23: added GROUP BY ALL note (reverted from PostgreSQL 19, per search snippets).
- Q34: broken sentence and pandas 3 include_groups note. Q37: removed "in this session" process text. Q1, Q24: wording.
- Excerpt snippets in Q35-Q45 relabelled ```py so only full Code blocks are run.

## Stars
- Q1, Q14, Q17: 3 to 2.

## Added
- None (fan-out / AI-SQL review topics belong to Parts 2, 8, 12).

## Unresolved
- Non-SQLite dialect statements remain hedged, not executed. Dialect facts checked by search snippets only.
