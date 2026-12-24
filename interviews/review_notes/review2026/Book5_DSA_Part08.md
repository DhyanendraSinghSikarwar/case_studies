# Book5_DSA_Part08 review (2026-12-24)

## Fixed
- Dated: Python 3.14 public heapq max-heap functions (heapify_max, heappush_max, heappop_max, heapreplace_max, heappushpop_max) noted in Q1, Q18, Q30 and the header; checked by running 3.14.6 and 3.15.0b4. Negation kept as the portable route. The code blocks still use negation/wrappers (Python 3.13).
- Q1: string max-heap pointer now goes to the wrapper question (Q30).
- Q12: garbled stuck-test mistake rewritten; the "always jump the maximum" counter-example did not fail, replaced with [2,3,0,1,4].
- Q20: meaningless common mistake replaced. Q7, Q27: unclear common mistakes rewritten.
- Q25: odd "minimum duration" follow-up corrected (points to Q42). Q39: DP complexity is O(n) states, O(n^2) transitions.
- Q27: unmeasured speed claim hedged. Q45: imprecise edge case fixed.
- Cross-references: "Part 8 Qn" and "in this part" made Qn; Part 9 decrease-key claims now point to Part 9 Q25 (lazy deletion); Fenwick points to Part 14 Q10.
- Smaller wording, list formatting and follow-up pointers (Q16 to Q7, Q29 to Q30); stale header status and counts.

## Added
- Q46 single-threaded CPU (⭐⭐), Q47 hand of straights (⭐⭐), Q48 smallest interval containing each query (⭐). Code run, random cross-checked against brute force. "Asked at" is editor-list evidence only.

## Stars
- Q23 and Q30 ⭐⭐ to ⭐. Counts now 17 / 18 / 13. checks.py "stars not sorted" is expected until the reorder script runs.

## Checks
- checks.py --run: 48 blocks, 0 failed. B5_check.py: bad [], failures [].

## Unresolved
- "Asked at" lines rest on old search snippets; pages were never opened and were not re-searched.
- Frequency ratings and priority order are editorial judgement, not measured.
