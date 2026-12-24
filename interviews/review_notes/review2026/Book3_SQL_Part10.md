# Book 3 Part 10 review (2026-12-24)

## Fixed
- All 40 "Asked at" lines: removed "opened" page claims; now role plus source type or editor judgement.
- Removed build wording ("Wave A/B", "premise corrected", "scratch notes"); header and evidence note rewritten.
- Q24 and Q32 headings contradicted the run output (2024-02-30 is not NULL; error text is `REGEXP`).
- Q19: garbled regexp sentence and a wrong-headed whole-word counting tip.
- Q13: "six" missing forms is seven. Q37: garbled signature sentence.
- Q7/Q19: `case_sensitive_like` is deprecated per SQLite docs (search snippet).
- Q16: Snowflake dynamic PIVOT (ANY or subquery) stated as documented (search snippet).
- Q19/Q20/Q32: added SQL Server 2025 regex functions (search snippet) and PostgreSQL 15 REGEXP_*.
- Q17, Q23, Q39: hedges tightened. Cross-refs made explicit (Q5, Q8, Q31) and checked.
- Stars: Q8, Q10, Q15 to 2; Q22, Q23, Q31 to 1.

## Added
- Q41: JSON column in SQL (validity guard, missing key vs JSON null, json_each, fan-out).

## Checks
- All 41 Code blocks run (pandas 3.0.5 / SQLite 3.45.1) and match their Output blocks.
- "stars not sorted" is expected until the reorder script runs.

## Unresolved
- PostgreSQL, MySQL, SQL Server, Oracle, Snowflake, BigQuery behaviour not executed (hedged).
