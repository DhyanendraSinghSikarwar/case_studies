# Review: fintech_A (cases 01, 02, 03, cs02 to cs10) - 2026-12-25

All 12 notebooks were run in a scratch copy. 11 ran as they were. 01 failed and was fixed.

## Fixed
- 01: crashed with a singular matrix (wallet rows made two model terms collinear). Model now handles wallets; interaction test is on banked payments only: LR 578, 15 df, p about 1e-113 (was 610, 18 df, 1e-118). README updated.
- 02: manual-policy comparison split tied scores. Now uses real cut-offs: approval 56.4% at score 647, +63% (was 58.2%, +68%). XGBoost figures updated to this run (AUC 0.738, gap 0.024). Outputs, text, README and decision.md updated. "More than a year" early warning is now "about a year".
- 03: SRM p was written as 0, is 0.0003. "Push has zero effect on inactive users" was wrong: small unproven lift.
- cs04: removed duplicated sentence; "8 incidents" disagreement count is 6.
- cs05: escalated cases are low-confidence, not "contested"; added threshold-reuse limitation.
- cs06: removed a claimed cluster check the code does not do; fixed "63% trained on disputes" and a section reference.
- cs07: promo abuse is also explained by device signals. cs08: baseline wording; "39 tests" is 45.
- cs09: unseen-typology recall drop is 6 to 48 points (not 20 to 48); per-bank gain 3 to 22 points.
- cs10: "more than 2% costs money" is about 2.5%; DPDP wording (fraud prevention is not a listed "legitimate use"; cites s.17(1)(c), needs legal confirmation).
- Matching edits made in _build/src and _build/fills where those hold the text.
- 12 tutor cards and _list.md written.

## Unresolved
- 02 XGBoost numbers differ by about 0.002 between machines; 01/02 were re-run here on Python 3.13, not the 3.12 kernel they name.
- cs05 threshold was tuned and tested on the same gold panel (now stated, not re-done).
- cs08 ±0.03 "practically equivalent" margin was chosen after seeing results.
- Reference document sections (cases 1 to 11 and 22): read, no edits. Company claims and source links were only spot-checked by search snippets (Vulcan launch, Razorpay AWS post); other links not opened.
- DPDP obligations phase in over time; legal status of the s.17 exemption for these uses needs counsel.
