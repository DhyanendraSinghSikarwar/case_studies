# Book 1 Part 03: 2026 review (2026-12-24)
## Fixed
- Q16: unrunnable skeleton replaced by a real run (accuracy 0.991 -> 0.969, recall 0.15 -> 0.56).
- Q34: unrunnable skeleton replaced by runnable code; the time-split example was inconsistent about the 90-day gap and is rewritten.
- Q11: comment on the XGBoost snippet corrected. Q12: added TunedThresholdClassifierCV.
- Q20: temperature scaling in CalibratedClassifierCV (1.8+) and removal of cv="prefit" (FrozenEstimator).
- Q35: McNemar counts updated to the current run (b=48, chi2=53.8).
- Q40: temperature 0 advice hedged for models that do not expose temperature.
- Q45: buggy fragment marked as text; its unseeded numbers given as approximate.
- Q48: added hedged EU AI Act date for credit scoring (2 December 2027).
## Added
- Q49 (2 stars): estimating precision and recall in production with a small labelling budget.
## Stars
- Q4, Q7, Q9 3->2; Q37 2->1; Q40, Q45 1->2.
## Check
- 46 python blocks run, 0 fail. "stars not sorted" is expected until the reorder script runs.
## Unresolved
- EU AI Act and scikit-learn facts come from search snippets (law-firm and project pages not opened).
