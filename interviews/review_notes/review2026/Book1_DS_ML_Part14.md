# Book 1 Part 14 — 2026 review (2026-12-24)

All code blocks re-run (NumPy 2.5, SciPy 1.18, statsmodels 0.15). Numbers quoted only in text (Q18, Q37, Q41, Q44) re-computed.

## Fixed
- Q18: two table cells off in the third decimal. Q38: printed result did not reproduce (0.2497, not 0.2507).
- Q27: example and code used swapped barriers. Q41: true CTR is 10%, not 11%.
- Q32: cap before CUPED, not after. Q33: example compared against an unnamed run.
- Q48: Kelly over-betting wording. Q50, Q52: overstated claims softened.
- Q39, Q61, Q62: unclear or wrong wording.
- Q42: cross-references added. Q57: commercial sequential testing wording hedged. Q59: rank-normalised R-hat.
- Header: counts, date, versions; removed leftover dedupe note.
- Stars: Q35, Q42 to 3; Q5, Q7, Q8, Q19 to 2; Q61 to 2.

## Added
- Q63 correcting an LLM judge's rate with a human audit sample (PPI and Rogan-Gladen), code run.
- Q33 follow-up: ML prediction as a CUPED covariate (CUPAC).

## Unresolved / not verified
- "Asked at" company tags not re-verified; Q63 is tagged as an expert gap-check.
- Q61 overlaps Part 13 Q54 (delta method); both kept and linked.
- Optimizely and DoorDash method attributions come from background knowledge, not re-checked today.
- checks.py "stars not sorted" expected until renumber.py runs.
