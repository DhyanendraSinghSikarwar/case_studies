# Review 2026-12-24: Book3_SQL_Part11

## Fixed
- "Asked at" lines rewritten to roles plus source types; removed "opened", "Wave A/B", "premise" and research-note wording.
- Header and evidence note updated; stars re-rated (up: Q19, Q29, Q32, Q33, Q35; down: Q6, Q7, Q11, Q12, Q17, Q22).
- Q23: wrong claim about Python sqlite3 autocommit default corrected.
- Q4: PostgreSQL 18 skip scan. Q33: PostgreSQL 18 buffers in EXPLAIN ANALYZE. Q18: pg_hint_plan / PostgreSQL 19 pg_plan_advice.
- Q34: SQL Server PSP (2022) and OPPO (2025), PostgreSQL plan_cache_mode. Q22: NULLS NOT DISTINCT (PostgreSQL 15+).
- Q17/Q18: stat4 absent in this build (checked); analysis_limit explanation; PRAGMA optimize 3.46 note.
- Q25 heading no longer says DISTINCT blocks push-down (the output shows it does not). Q18 print label "40 labels" corrected.
- Q2, Q5, Q21, Q35 wording; Q32 gained a warehouse-cost follow-up.

## Added
- Q36: checking an AI-rewritten "faster, equivalent" query (two-way diff, edge fixture, random data, then cost).

## Checks
- All Output blocks match apart from machine-specific timings. checks.py --run: one TIMEOUT (Q26, 90 s limit) under load; it runs alone in 56 s.
- "stars not sorted" expected until reorder.

## Unresolved
- PostgreSQL, MySQL, SQL Server and warehouse behaviour not executed (labelled). Release facts come from search snippets, no pages opened.
