# Review: fintech cases 21, 23-30 (date 2026-12-25)

## Fixed (notebooks; code changes re-executed; matching _build sources and decision log updated)
- cs21: matrix factorisation baseline was untuned. Added rank sweep (8.1): gap is ~2 pp and Rs 7 crore at rank 11, not 9 pp / Rs 36 crore. Rupee figures marked as upper bounds; 60+ segment significance corrected.
- cs23: education-loan result wording (p = 0.04 but below chance); Rs 18 crore marked upper bound; "20,000 labels" arithmetic; removed "kiraya" claim.
- cs24: code bug added under-payment to net benefit (0.72 -> 0.65 crore). Fixed 20x error in the 2%-complex figure and several unsupported claims.
- cs25: code bug swapped handwritten (7.7x) and scan (2.7x) odds ratios. Automation-bias gap now also stratified by complexity (~10 pp).
- cs26: truth with reply delays (1.57 pp compliers, ~9,600 policies) added; inconsistent overstatement ranges fixed; matching/Gamma numbers updated to the re-run (3.79, p = 0.05).
- cs27: unfair QA comparison (different workloads) qualified; H2 wording; team-count claim.
- cs28: capacity ignored scheduled callbacks (utilisation 21%, not 4%); documented 80 calls/day noted.
- cs29: "investors protected" are investor-quarters; pre-trend test disclosure; H2 wording; broker data is not public.
- cs30: wrong break-even (Rs 150 -> Rs 34); added symmetric-penalty sensitivity (9.1); method text.
- README repository layout ("three cases").

## Unresolved / not verified
- ICICI Lombard "150-200 cars a day" and Ringg "67/7/26" figures not found in search snippets. Reference-doc links were not individually opened (Paytm Labs, YES Bank, Policybazaar pages unchecked); reference doc left unchanged.
- cs23 test shares the training template vocabulary, so scores are optimistic (stated in tutor card, not in notebook).
- cs26 matching output moves slightly between runs/environments.
- cs28 simulation assumes RMs work 14 hours.
- Dated context not added to notebooks: DPDP main duties start about May 2027; RBI Ombudsman Scheme 2026 (from 1 July 2026). Both are in the tutor cards.
