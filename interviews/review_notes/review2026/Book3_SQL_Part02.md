# Review 2026: Book3_SQL_Part02 (2026-12-24)

## Checked
- All 45 existing questions and answers read; all code blocks re-run on SQLite 3.45.1 + pandas 3.0.5 and match the printed output.
- Web facts checked by search snippets only (no page opened).

## Fixed
- Wrong claims: `merge(on=index_name)` does not raise KeyError (Q23); SQLite does not put the USING key first (Q43); USING is not changed by a new same-named column (Q20); IntervalIndex handles gaps (Q25); CROSS JOIN count bounds inner joins only (Q11).
- Imprecise: NULL keys and HAVING (Q9), duplicate left rows (Q8), int64 vs mixed object key and NULLIF on junk (Q35), MySQL InnoDB FK index (Q41), JOIN without ON per engine (Q31), LeetCode gap-free ids (Q33), a few garbled sentences (Q4, Q6, Q39, Q40, Q45).
- Dated: Oracle 21c EXCEPT/ALL, MySQL 8.0.31, SQL Server 2022 IS DISTINCT FROM, PostgreSQL 18 WITHOUT OVERLAPS, SQLite 3.39 and 3.51 median; removed "page I opened" and process text.
- Cross-references: same-part "Part 2 Qn" changed to "Qn".

## Added
- pandas 3.0 `how="left_anti"` in Q2, Q7, Q24 (run); point-in-time join note in Q36.
- New Q46: customers who bought A and B but not C (run).

## Stars
- 3 to 2: Q14-Q18. 2 to 1: Q20, Q21, Q33. 1 to 3: Q40. 1 to 2: Q41, Q42, Q44. checks.py "stars not sorted" is expected.

## Unresolved
- Non-SQLite dialect behaviour is not executed (labelled in text).
- Q20 excerpt has trailing semicolons the Code block lacks (same queries).
- No AI-written-query review question here (trend note assigns it to Part 12).
