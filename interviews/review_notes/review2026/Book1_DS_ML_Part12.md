# Book 1 Part 12 — 2026 review (2026-12-24)

## Fixed (code re-run on pandas 3.0, sklearn 1.10, NumPy 2.5)
- Q20 code crashed on pandas 3 (idxmax on an all-NaT group); fixed, table and example updated.
- Q3 rewritten for pandas 3 copy-on-write (no SettingWithCopyWarning; ChainedAssignmentError).
- Q23 memory figures (154 MB default on pandas 3; about 400 MB with object strings), extrapolation redone.
- Q35 and Q50 buggy snippets now run standalone; Q50 label G renamed F.
- Q37 TargetEncoder deprecation; Q51 selector includes the str dtype; Q1 round warning.
- Stale outputs/timings: Q5, Q17, Q37, Q47, Q48, Q49; Q15 "4 spellings" was 3; Polars 2 streaming/row order in Q48.
- Header count, date, versions line.
- Stars: Q49 to 3, Q50 and Q46 to 2.

## Added
- Q52 take-home changed live (time split, cost metric); Q53 first 30 minutes in an unfamiliar repo.
- "What did you delegate to AI" folded into Q49 as a follow-up instead of a near-duplicate question.

## Unresolved / not verified
- "Asked at" company tags not re-verified.
- Timings are from one shared machine; Q37 takes several minutes and exceeds the checks.py 90 s limit on a loaded machine.
- checks.py "stars not sorted" expected until renumber.py runs.
