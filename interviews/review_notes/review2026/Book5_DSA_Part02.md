# Book5_DSA_Part02 (two pointers and sliding window), 2026-12-24 refresh

## Fixed
- Wrong "common mistake" claims: Q11 (stale max with `while` does not over-shrink), Q18 (`l <= r` is harmless), Q38 (not jumping is not quadratic with peak-only expansion), Q33 (`k = 0` without the guard does not misbehave).
- Q43: longest sum >= k uses prefix-minimum (not prefix-maximum) records; garbled follow-up and code comment rewritten.
- Q38 dry run left-walk corrected; Q29 follow-up (exactly k deletions) clarified; Q3, Q4, Q17, Q30, Q32, Q1, Q37 wording.
- Cross-refs: Q1, Q2, Q42, header scope note.
- Stars: Q3 to 2, Q34 to 2. Header updated.

## Added
- Q46 as-of join of two sorted event streams (code run, cross-checked).

## Unresolved / intentional
- checks.py "stars not sorted" is intentional (reorder script runs later).
- Q46 "Asked at" is editorial judgement; `pd.merge_asof` result checked in the venv (pandas 3.0.6); the `by=` form was not run.
