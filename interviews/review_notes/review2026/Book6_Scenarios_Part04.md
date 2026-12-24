# Book 6 Part 4: 2026 review (2026-12-24)

## Fixed
- Q1: the SRM follow-up mixed up 50.5/49.5 with 51,000/49,000; thresholds restated. The 0.05 vs 0.01 "common mistake" was unclear.
- Q9: the 70% claim was explained by a 29% standard-error cut, which does not give 70. It is the correlation read as the saving.
- Q13: the strong answer said "5 points", the thing its own common-mistakes line warns against.
- Q21: weak answer and code still said 75 months; the prompt and output say 79.
- Q29: removed a "pairing was no better than random" simulation claim that the code never ran.
- Q53: pooled effect of 0 and +4 points is about +2, not +2.4 (2.4 was one random draw).
- Q52: explanation of why higher bids lose value was wrong for the everyone-bids case. Q54: interval ratio 1.6, not 1.7. Q41: "plus or minus 3" is a standard error.
- Q7, Q10, Q18, Q33, Q35, Q46: unclear wording. Q11: removed an editorial "Prompt note" and folded its assumption into the answer.
- Cross-references: repeated the "Book N Part N" prefix (Q5 one would have been remapped to the wrong part by renumber.py).

## Added
- Q56: AI-assistant adopters retain better (self-selection, encouragement design).
- Q57: "no significant difference" for a cheaper LLM (non-inferiority).
- Q58: ramp from 10% to 50% reverses the pooled result.

## Stars
- To 2: Q14, Q16, Q18. To 3: Q36, Q38. To 1: Q41, Q42, Q43. To 2: Q47, Q48, Q51, Q53, Q55. Header counts updated.

## Checks
- 58 python blocks run; every pasted output matches. "stars not sorted" is expected until the renumber script runs.

## Unresolved
- Q56-Q58 are editor-designed (no interview source). Star levels are judgement.
- "Asked at" source lines were not re-verified.
