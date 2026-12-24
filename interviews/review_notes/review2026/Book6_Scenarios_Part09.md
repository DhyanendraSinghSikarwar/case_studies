# Book 6 Part 9: 2026 review (2026-12-24)

## Fixed
- Q27: wrong band edge. Block-versus-pass break-even (5.7%) was used as the block / step-up edge; the edge is about 15.6% (text, code, output, new follow-up).
- Q34: "equal ratios across bands = level shift" contradicted the answer's own run (a log-odds shift gives 2.4 vs 1.35).
- Q26: example said "otherwise we scale" against its own stop rule; exploration plan conflicted with the cap; wrong code comment.
- Q3: "sensitivity and specificity travel" stated as fact. Q5: added that a longer promise does not speed delivery.
- Q14 (confused stock-out risk), Q16 (code comment 30% -> 43%), Q37 (click-age feature at serving), Q47 (non-fraud chargebacks can break the floor), Q49 (muddled clarifying question, code comment, unpaired-SE follow-up).
- Wording: Q7, Q10, Q11 (dangling reference now Q8), Q24, Q42, Q43, Q45.
- Cross-references changed to `Part N Qn` form (targets checked).

## Added
- Q51 authorised push payment scams (2-star); Q52 LLM document extraction in lending decisions (2-star). Both editor-designed, code run.
- Dated follow-ups from search snippets: Q21 SR 26-2 replaced SR 11-7; Q49 FDA PCCP guidance; Q51 UK scam reimbursement; Q52 EU AI Act date.

## Stars
- 2 -> 3: Q30, Q33. 3 -> 2: Q11, Q12, Q15, Q16. 1 -> 2: Q43. 2 -> 1: Q19, Q21, Q38.

## Checks
- 52 python blocks run; all pasted outputs match a fresh run. checks.py reports only "stars not sorted" (intentional).

## Unresolved
- "Asked at" lines rest on the original build's search snippets; not re-verified.
- Regulatory follow-ups are from snippets only; no page opened.
