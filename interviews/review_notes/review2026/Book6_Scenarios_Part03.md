# Book 6 Part 3: 2026 review (2026-12-24)

## Fixed
- Q10: the model comparison tested on rows OLDER than the training data, against the answer's own rule. Rewritten to train as of an earlier date and score the following 30 days; numbers and output updated (AUC 0.803, mean prediction 0.0049 vs 0.0093, observed 0.0096).
- Q31: "shift the window back" test described the wrong window; comment said label (T, T+30] for a 15-day horizon.
- Q36: "about 300 positives resolves a 10-point gap" was unsupported. Now computed: 77 to 234 paired, 356 each unpaired.
- Q14: weak answer quoted AUC 0.94 while the code prints 0.625. Q43: "audit shows 61%" was 58% (61% is the simulation truth).
- Q28: two different "plausible ranges". Q4: overstated "the two worlds look the same". Q46: "probabilities 100x" made precise (odds).
- Q41 pointed to the wrong question for noise-rate estimation. Q33 code comment (560 vs 547).
- Cross-references quoted by heading only now carry question numbers; repeated "Part N" prefixes added.
- "The text above matches this run" lead-ins shortened.

## Added
- Q51: linear interpolation of sensor gaps reads the future (code run).
- Q52: LLM-filled missing income, grounding check and audit (code run).

## Stars
- Down to 2: Q12, Q13, Q14, Q15. Up to 3: Q17, Q31. Up to 2: Q43. Header counts updated.

## Checks
- 52 python blocks run; every pasted output matches. "stars not sorted" is expected until the renumber script runs.

## Unresolved
- Q51 and Q52 are editor-designed (no interview source). Star levels are judgement.
- "Asked at" source lines were not re-verified.
