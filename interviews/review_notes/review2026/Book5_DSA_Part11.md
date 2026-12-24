# Book5_DSA_Part11 (DP II), 2026-12-24 refresh

## Fixed
- Q30 dry run was wrong: on piece 3..7 the cut at 5 must come before 4 (cost 6; 4 first costs 7).
- Header: removed stale "answers pending" and build-process text whose counts (98, 244, 39, 5 of 500)
  contradicted the outputs in Q3, Q14, Q10, Q20; shortened the scope note.
- Q10: "stays below the table cost" was not true in operation count; reworded.
- Q29 and Q24: recursion-limit remarks now cite the Part 7 Q35 test (segfault on 3.11).
- Q31: garbled tie edge case. Q16, Q22, Q24, Q25: garbled follow-up or mistake bullets. Q5: ref Part 4 Q28.
- Stars: Q4, Q7, Q9 to 2; Q10, Q12, Q15, Q16, Q18, Q23 to 1.

## Added
- Q36 egg drop, Q37 predict the winner (grep found neither in Book 5; code run, brute-force checked).

## Unresolved / intentional
- checks.py "stars not sorted" is intentional.
- Code blocks passed the checker and were only skimmed. "Asked at" tags not re-researched.
