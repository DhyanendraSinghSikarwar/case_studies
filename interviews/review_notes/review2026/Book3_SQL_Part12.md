# Review 2026-12-24: Book3_SQL_Part12.md

## Fixed
- Header: dropped build status, new star counts (14 / 21 / 5), evidence note rewritten, note that stars are no longer sorted.
- All 40 "Asked at" lines rewritten (roles, source type, "no candidate reports").
- Re-rated: down to 2 stars Q1, Q3, Q4, Q7, Q8, Q10, Q13, Q14; up to 3 Q17, Q18, Q19, Q21, Q23, Q35; up to 2 Q33, Q34. Set tags unchanged.
- Errors: Q18 `ROUND(2/3, 2)` claim (gives 0 in SQLite); Q20 row count 24 -> 26; Q7 SQL Server has no LIMIT; Q3 pandas dtype sentence contradicted itself.
- Wrong cross-references: Q25 (Part 1 Q10 -> Q24), Q33 (Part 8 Q7 -> Q1, Q33), Q37 (Part 8 Q11 -> Q10).
- Unclear or overstated: Q1 naive variant, Q4 speed claim, Q15 window DISTINCT, Q20, Q24, Q27, Q29 median, Q33 and Q38 follow-ups/mistakes.

## Added
- No questions (instruction: none appended to mock sets). One line in the header on checking AI-written SQL, pointing to Part 11 Q36.

## Checks
- checks.py --run: 40 blocks, 0 failed; outputs compared with each Output block, no differences. Inline excerpts match the Code blocks. Set times and points match the table.

## Unresolved
- "stars not sorted" is expected until a reorder is allowed.
- A mock question on reviewing AI-written SQL would be worth adding to a set; not done.
- PostgreSQL, MySQL, SQL Server, Oracle, Snowflake, BigQuery and DuckDB statements not executed.
