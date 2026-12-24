# Book3_SQL_Part09 review (2026-12-24)

## Fixed
- Header, scope note and evidence paragraph: build-wave wording and "page opened" claims removed; versions stated.
- "Asked at" lines rewritten as source types (no "opened/not opened" claims) for 17 questions.
- Q6: pandas code raised TypeError when pyarrow is installed (str + int on an empty frontier); now `.astype(str).str.zfill(3)`.
- Q24: "4 slashes minus 2" was wrong, the path has 5 slashes. Q14: LAG claim (also right for the CEO's NULL).
- Q18: rounding cross-reference pointed at an unnumbered "Part 8 lesson" and a non-tie example; now 0.125 and Part 8 Q31.
- Q21 and Q27: SQLite FIFO order without ORDER BY is not a documented guarantee.
- Q26: title promised `transform`; added to code and text. Q16/Q27: networkx is a pip install; BFS claim checked in its source.
- Added notes: SQL Server 2022 GENERATE_SERIES (Q2), MATCH_RECOGNIZE (Q12), SQL/PGQ reverted from PostgreSQL 19 (Q11),
  DuckDB USING KEY (Q23), identity resolution (Q16). Search snippets only.
- Stars: Q3, Q18-Q21, Q23 to 1; Q5-Q12 (except Q4) from 3 to 2 (recursion depth down-ranked).

## Added
- Q31 agent trace tree roll-up (cost per trace and sub-agent, orphans, double counting, latency). Run, asserted.

## Checks
- checks.py --run with networkx 3.6.1: 31 blocks, 0 failed; only "stars not sorted" (expected).
- Outputs match except timings (Q23, Q29). Also run with pyarrow, pandas 3.0.6, SQLite 3.55.0, networkx 3.7.

## Unresolved
- /usr/bin/python3 has no networkx: Q16, Q22, Q23, Q27, Q30 need `pip install networkx`.
- PostgreSQL, MySQL, SQL Server, Oracle, DuckDB statements not executed.
- LeetCode 1270 statement is from a public mirror.
