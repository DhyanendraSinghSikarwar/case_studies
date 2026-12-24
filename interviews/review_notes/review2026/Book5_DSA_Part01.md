# Book5_DSA_Part01 (arrays and hashing), 2026-12-24 refresh

## Fixed
- Q1, Q8, Q28, Q40: claimed sorting in place with `list.sort()` is O(1) extra space; Timsort can use n/2 temporary slots. Corrected.
- Q38: int hash formula was wrong for negatives (sign is kept); text and printed label corrected.
- Q40: 10^7 memory claim for the 8-pass partition now measured (peak 189 MB, CPython 3.13); old 60 MB estimate removed.
- Q50 dry run reworded; Q3, Q25, Q29 cross-references put in `Qn` form with numbers.
- Stars: Q15, Q16 down to 2; Q37 up to 2. Header counts and status updated.

## Added
- Q51 design a hash map; Q52 join and group without pandas. Code run; both pass.

## Unresolved / intentional
- checks.py "stars not sorted" is intentional (new items appended; reorder script runs later).
- B5_check.py Q48 fails only under system python3 (no sortedcontainers); passes in the venv.
- Q51, Q52 "Asked at" is editorial judgement; no company report checked.
