# Review 2026: Book 3 Part 06 (2026-12-24)

## Fixed
- Wrong advice: Q27 (`BETWEEN 1 AND 5` on text `%w` matches nothing), Q25 (July shift is 5, not 6), Q34 (which bare-date bounds fail on timestamps; `merge_asof` does not count intervals; inclusive-end cumsum), Q40 (arithmetic 17,059.9; "last 7 days" was 8 days).
- Wrong or muddled statements: Q7 (casting sentence, `fill_method`), Q10 (PostgreSQL has no DATEDIFF), Q13 (rolling vs classic), Q14, Q16 (PostgreSQL `AT TIME ZONE` on naive UTC), Q18 ("stickiness", INTERSECT), Q19 and Q29 (`.dt.days` floors), Q20, Q31, Q35 (FILTER also in SQLite), Q43 (4-4-5).
- Dated: SQLite versions now stated (%G/%V/%U 3.46.0; 'end of month' and 'weekday -N' 3.54.0; median 3.51.0); Q30 pandas 3 raises ValueError.
- Q44: added Kaplan-Meier on the same grid (run; monotone). Q45: print label and raw-table reconciliation note.
- Removed "opened" page claims, HTTP status remarks and "Wave" wording; `Part 6 Qn` made `Qn`; Q15 now points to Part 5 Q45; Q17 heading says 2023-2024.
- Stars re-rated: 13 / 19 / 15.

## Added
- Q46: AI-assistant adoption and retention (immortal time bias, landmark, stratified, why not causal).
- Q47: MRR movements, NRR and GRR with a reconciliation.

## Checks
- 47 of 47 Code blocks run and match their printed output. checks.py: only "stars not sorted" (the reorder script fixes it).

## Unresolved
- PostgreSQL, MySQL, SQL Server, BigQuery and Snowflake behaviour not executed.
- SQLite 3.46 / 3.54.0 features rest on search snippets of sqlite.org; no newer build was run.
- Q46 and Q47 sample data are invented; "asked at" is judgement (no candidate report).
- LeetCode statements and company tags remain unverified, as before.
