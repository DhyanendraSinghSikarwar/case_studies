# Book5_DSA_Part07 (trees and BST), 2026-12-24 refresh

## Fixed
- Q35: said Python-to-Python calls stopped using the C stack in 3.12; it was 3.11. Added observed behaviour of `lru_cache` recursion with a raised limit: segfault on 3.11, RecursionError on 3.12, 3.13, 3.14.6 and 3.15.0b4 (run in the session scratchpad).
- Q2, Q8, Q16: recursion-limit wording now says it depends on version and call path.
- Q6: binary lifting and Euler tour were described as offline methods; corrected.
- Q3: confusing recursion-depth edge case rewritten. Q4: example was stated twice.
- Vague "later in this part" references replaced with Q numbers; `Part 7 Qn` self-references now `Qn`.
- Header status "answers pending" removed. Q1 re-rated to 2 stars.

## Added
- Q51 LCA with parent pointers, Q52 next right pointers in O(1) space, Q53 count good nodes (all code run).

## Unresolved / intentional
- checks.py "stars not sorted" is intentional.
- Q51, Q52 "Asked at" rest on undated aggregator search snippets; Q53 on editor knowledge.
- Claim that 3.10 and earlier can segfault is from release notes, not run.
- Older "Asked at" tags are search-snippet based as the header states; not re-researched.
