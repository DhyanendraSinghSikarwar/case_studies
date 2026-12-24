# Book 5 Part 13 review (2026-12-24)

## Fixed
- Q13: `random.choices(w_cumulative)` was wrong (samples the cumulative values); now `cum_weights=`.
- Q41: edge case "pivot is the unique maximum" gave j = 0; the loop returns j = n - 2.
- Q43: tie handling in descending runs is version dependent (measured 3.12 vs 3.13); text and printed line updated.
- Q44: classic Timsort rules were presented as CPython's; now labelled, with powersort (3.11), tied descending runs (3.13) and variable minrun (gh-135551, release not confirmed). Wrong ref Q16 -> Q15.
- Q15 comparison bound (1,568,929), Q16 recursion note, Q26, Q27, Q30, Q37, Q40, Q42, Q43 wording errors.
- Version hedges confirmed by search snippets (math.lcm, pow(-1), float sum, int-str limit, sort stability).
- Cross-references to Part 14 and Part 8 now carry question numbers.
- Stars re-rated: now 5 / 22 / 23 (was 17 / 22 / 11). Header status updated.

## Added
- Nothing: topics such as string arithmetic, Dutch flag and next permutation already sit in other parts.

## Checks
- checks.py --run and B5_check.py: 50 blocks, 0 failures. "stars not sorted" is intentional (renumber script).
- Printed output differs on rerun only in sandbox timings and the patch version in Q31.

## Unresolved
- "Asked at" lines rest on search snippets only (unchanged).
- Release that ships the variable-minrun change is not confirmed.
