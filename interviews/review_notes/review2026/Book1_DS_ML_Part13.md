# Book 1 Part 13 — 2026 review (2026-12-24)

All 61 original code blocks re-run; printed outputs matched the text (NumPy 2.5, SciPy 1.18, statsmodels 0.15).

## Fixed
- Q4: "infinite variance, the mean never settles" was wrong for Pareto 1 < alpha <= 2 (mean converges, CLT fails).
- Q8: tail above z = 2 is 2.3%, not 2.5%.
- Q23, Q26: muddled or wrong "common mistakes" lines.
- Q27: SciPy fisher_exact is no longer 2x2 only (run on 1.18 with a 2x3 table).
- Q34: chi-squared result for s² needs normal data. Q38: one run's false share is not the FDR.
- Q39: "0.4%" to "0.4 percentage points". Q44: wrong cross-reference (Q50 to Q11, Q12).
- Q50: SE wording and printed power figures. Q51: typo; note on code-running assistants.
- Q61: n was 2,901 from float noise; correct value 2,900 (code and text).
- Header: counts, date, versions.
- Stars: Q39 to 3; Q6, Q51, Q54 to 2; Q33 to 1.

## Added
- Q62 repeated LLM eval runs: clustering, paired prompt-level CI, coverage simulation.
- Q63 likelihood ratio / Wald / score tests and the Hauck-Donner trap (none existed in the book).

## Unresolved / not verified
- "Asked at" company tags not re-verified; Q62 and Q63 are tagged as expert gap-checks with no company evidence.
- Q54 overlaps Part 14 Q61 (delta method); both kept, no deletion without the owner's call.
- checks.py "stars not sorted" expected until renumber.py runs.
