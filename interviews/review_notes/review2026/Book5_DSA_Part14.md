# Book5 DSA Part 14: 2026 review (2026-12-24)

## Fixed
- Header: stale "answers pending" status, date and star counts (now 7 / 21 / 22).
- Q5: removed a note quoting wording that is not in the prompt; clarified which test runs the link check.
- Q8: wrong float example (`0.1 * 10` is exactly 1.0; ten `+=` additions are not).
- Q12: dry run missed the stale-entry pop at t=15; tie-rule text mentioned a value that is not in the heap.
- Q14: wrong edge case (window=1 still limits requests within one second).
- Q3, Q28, Q29, Q35: inverse-Ackermann bound claimed for code with path halving only.
- Q36: wrong maximum pair count and empty-input remark. Q13, Q17, Q31: garbled or wrong sentences.
- Q22, Q23, Q27, Q32, Q44, Q46, Q49: smaller accuracy, cross-reference and wording fixes.
- Stars re-rated (Fenwick, segment tree, SCC and similar moved down; design staples kept at 3).

## Added
- Short unnumbered intro note "When AI tools are allowed". No questions appended (mock-set table left as is).

## Checks
- checks.py --run: 50 blocks, 0 failed; only "stars not sorted" (intentional, renumber script reorders).
- B5_check.py: no failures. Stored outputs match a fresh run.

## Unresolved
- "Asked at" lines and the AI-round note rest on search snippets only; no page was opened.
- Mock-set point splits and time budgets are this book's own practice targets.
