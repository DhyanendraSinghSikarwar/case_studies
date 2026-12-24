# Review 2026: Book 6 Part 08 (2026-12-24)

## Fixed
- Q14: the 26% "six looks" figure assumed independent looks; added the cumulative-data case (15.5%, simulated, code and output updated).
- Q18: unclear "detection delay" sentence rewritten.
- Q37: duplicated Example and Weak/Strong lines merged; added a hedged follow-up on cached tokens and limits.
- Q28: GPU utilisation no longer offered as an equal scaling signal. Q29: removed "upper-end estimate" (bias can go either way).
- Q32: per-region share of customer type X now stated. Q36 and Q39: unwatched-days and budget-recovery wording corrected.
- Cross-references: Book 4 file-name and quoted-title references changed to `Book 4 Part N Qn` (Q1-Q10, Q15, Q21, Q26, Q30-Q33, Q41); Q23 same-part form.
- Stars: Q28, Q31 to 3; Q37, Q38, Q45 to 2; Q32 to 1. Header counts updated.

## Added
- Q46: malicious releases of an indirect Python dependency (exposure by installed contents, secret rotation).
- Q47: LLM parse failures jump with no deploy on your side (stratify model version against input source).

## Unresolved
- Evidence is search snippets only. LiteLLM March 2026 facts (Q46) come from snippets of the project notice and advisories.
- pip/uv upload-date cutoff flags are not named in Q46; the answer says to check the docs.
- "stars not sorted" in checks.py is expected until renumber.py runs.
