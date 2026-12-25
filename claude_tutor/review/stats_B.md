# Review: stats_case_study cases 10 to 18 (task stats_B, 2026-12-25)

## Fixed
- 10, 16, 17: no errors found. No changes.
- 11: notebook said segment churn differences were "only" due to products and logins. Reworded.
- 12: added a limitation: the policy was chosen on the test month, so its saving is a little optimistic.
- 13: corrected which variables screen strongest and an overstatement about utilisation; added a limitation.
- 13: notebook crashed with the venv versions (spline logistic fit did not converge). fit_logit now restarts from an IRLS solution. Logistic results unchanged.
- 14: added a limitation: the income adjustment assumes the same income effect in every channel (not tested).
- 15: "stuck loans of 40 to 70 days" corrected to 20 to 70 days, and typical days to "6 to 7". Notebook and deck.
- 18: wrongly blamed the phone follow-up's miss on reachable people being happier. Reach is random in the generator, so it is sampling chance. Fixed in notebook, README and deck.
- Tutor cards and _list.md entries written for all nine cases.

## Unresolved / notes
- 13: re-running on the venv versions changes the GBM (M3) numbers: OOT AUC 0.778 (stored 0.779), value 2,240 lakh (2,304), M3 minus M2 value -26 lakh (+39), chance of covering ML cost 25% (46%). The recommendation is the same or stronger. Stored outputs, README and deck keep the original numbers, so the code change is saved without new outputs. The card mentions this.
- requirements.txt does not pin versions, so such drift can recur.
- python-pptx was installed into the scratchpad venv.
