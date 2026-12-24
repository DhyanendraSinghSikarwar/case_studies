# Book5_DSA_Part12 (backtracking, tries, bits), 2026-12-24 refresh

## Fixed
- Q32: recursion-limit advice was dated (said the limit protects the C stack); since CPython 3.11 plain Python calls do not use it. Now points to Part 7 Q35.
- Q2, Q12, Q13, Q25: `int.bit_count` = 3.10+ now confirmed by search snippet; hedges removed.
- Q2, Q17, Q28, Q29, Q33: removed a source note that had leaked into the "Asked at" line.
- Q26: edge case wrongly said 2^30 and 2^30-1 differ only at the top bit; garbled follow-up rewritten. Q12: garbled mistake bullet.
- Header status updated. Stars: Q1, Q2, Q10, Q11 to 2; Q13, Q15, Q16, Q17, Q26 to 1.

## Added (code run)
- Q36 add and search words, Q37 debugging round, Q38 review an assistant's code, Q39 multi-part transaction log.

## Unresolved / intentional
- checks.py "stars not sorted" is intentional (renumber script reorders).
- Q37-Q39 formats rest on prep-site and forum search snippets; low-medium evidence.
- Printed outputs match reruns except sandbox timings (Q26) and patch version 3.13.17 vs 3.13.18 (Q32, Q33).
- Older "Asked at" tags not re-researched.
