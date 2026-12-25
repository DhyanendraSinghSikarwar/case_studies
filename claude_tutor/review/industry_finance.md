# Review: industry_finance (24 finance cases and hypothesis_testing_cheatsheet.md)

## Fixed
- 01: monthly volumes and reject count now match the training data; score-band shares add to the 45% approval.
- 02: fraud saving recomputed (total about ₹30 Cr); liability rule qualified; pandas snippet crashed, now runs.
- 03: impossible capture target (75% to 55%); noted old list is worse than random.
- 11: test is +15% and +30%, not +25%.
- 12: queue precision target was above the possible maximum (now 5%); cluster code always returned 1, rewritten.
- 14: e-invoice threshold note; QRMP; negative cash flow no longer gives a negative limit; wording.
- 15: 39 lakh to 3.9 lakh rows. 16: "z-score" wording. 17: third-party tariff authority; CFO fear wording.
- 20: daily withdrawals made consistent with cash held; newsvendor assumption stated.
- 23: row count note, monitoring period, control unit.
- 24: margin basis, loan counts, accuracy figure, prepayment-rule scenario; code made 'censored' a class.
- 25: over-estimate saving ₹34 Cr to ₹29 Cr; docstring. 26: officer capacity 120 to 150.
- 27: 14.6 crore to 146 crore a year; prior no longer decays away in the bandit code.
- 28: approval rates and good-payer approval could not both be true; now 51% vs 64% (benefit about ₹11 Cr).
- 29: messaging cost was 10x too high; margin recomputed. 30: collections cost and leadership figure.
- Cheatsheet: signed-rank example p is 0.125, not borderline; LinkedIn/referral mix-up.

## Checks done
- Headline arithmetic recomputed by code; python snippets run on toy data with stand-in models.
- All cases are fictional with no datasets, so model results cannot be reproduced.

## Unresolved
- hypothesis_testing_cheatsheet.md names a person ("Prepared for: ...") and the repo will be public. Left as is.
- Dated rules (RBI liability directions 2026, e-invoice threshold, third-party tariff) checked from search snippets only.
- Assumed rates (save rates, approval and default rates) are teaching assumptions; benefits in 14 are added as independent.
- 12, 23, 24: minor design assumptions (for example one-in-ten save rate) remain untested by construction.
