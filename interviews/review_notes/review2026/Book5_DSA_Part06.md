# Book5_DSA_Part06 (linked lists), 2026-12-24 refresh

## Fixed
- Q4: WRONG follow-up "fast moving 3 can hop over slow forever"; from the same head it always meets (checked for mu, lambda < 30). Parity problem exists only with different starting positions.
- Q33: muddled "why exactly 2" follow-up rewritten on the same basis.
- Q9: WRONG common mistake: the `fast and fast.next` middle with cut after slow also works (checked n 1..39).
- Q4 step bound "under" to "at most"; Q16 recursive one-liner missing base case; Q21 muddled mistake bullet removed; Q22 slicing caveat; Q23 reversal count (five).
- Q30: added cross-reference to Part 14 Q4 and Q5. Header status and counts.
- Stars: Q9, Q13 3 to 2; Q30 1 to 2.

## Added
- Nothing: no missing linked-list question found (class-level LRU/LFU live in Part 14).

## Unresolved / intentional
- checks.py "stars not sorted" is intentional (reorder script runs later).
- "Asked at" tags remain search-snippet or editorial, as the header says; not re-researched.
