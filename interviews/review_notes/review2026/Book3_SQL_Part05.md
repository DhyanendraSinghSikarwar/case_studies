# Book 3 Part 05 review (2026-12-24)

## Fixed
- Q10, Q19, Q34, Q42, Q3: PostgreSQL has `IGNORE NULLS` from version 19 (text said it has none).
- Q28: wrong advice (ROWS frame for "strictly before this order" / "exclude current order" in a 7-day window).
- Q36: names (Asha, Ben, Ila, Jay) that are not in the schema replaced by emp ids.
- Q9: the calendar-frame average divides by rows present, not by 7, when a day is missing.
- Q24: silent text-date RANGE result now explained; the two-column rejection was run.
- Q14, Q35, Q36: SQLite median/percentile availability (3.51.0+ compile option).
- Q42: MySQL 8.x/8.4, SQL Server 2022 `DATETRUNC`. Q34 stale-data SQL, Q6 wording, Q13 LeetCode dialect.
- Q21 cross-reference form; removed "page I opened" and build-process wording.
- Stars re-rated: 11 / 23 / 14.

## Added
- Q47 moving average per store with missing days (date spine per group).
- Q48 first crossing of a running-total limit (LeetCode 1204 style, refunds).

## Checks
- All 48 full Code blocks run with pandas 3.0.5 / SQLite 3.45.1 and match their output blocks; only Q41's timings differ (machine-specific).
- "stars not sorted" is expected until the reorder script runs.

## Unresolved
- PostgreSQL, MySQL, SQL Server, BigQuery, Snowflake, Oracle behaviour not executed (hedged).
- PostgreSQL 19 `IGNORE NULLS` rests on search snippets; `FROM LAST` status from memory.
- LeetCode 1204 title and limit from memory. "Asked at" tags are source types, not candidate reports.
