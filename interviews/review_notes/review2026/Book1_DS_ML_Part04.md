# Book 1 Part 04: 2026 review (2026-12-24)
## Fixed
- XGBoost categorical support is on by default since 3.3 (Q10, Q14, Q29 said experimental or flag required).
- Numbers that no longer reproduce, updated to the current run: Q9, Q11, Q14, Q19, Q26, Q28, Q32, Q36, Q37, Q41, Q43, Q44, Q45, Q46, Q49, Q50.
- Q24: scale_pos_weight was stated as 49 but is about 38; the weight also lowered PR-AUC here.
- Q45, Q50: conclusions reversed or weakened to match the current run (one split each).
- Q48: missing values unseen in training do not go "left"; rewritten.
- Q3 (sklearn RF regressor uses all features), Q8 (GradientBoosting rejects NaN), Q10 (GOSS optional), Q13, Q50 (lgb.train objective), Q52, Q53 (fair GBDT baseline).
- Q33: tabular foundation models expanded with licence, latency and data limits.
## Added
- Q54 (1 star): individual decisions flip after retraining although AUC is unchanged.
## Stars
- Q24 2->3; Q49 1->2; Q15 3->2; Q21, Q31 2->1.
## Check
- All Python blocks run; "stars not sorted" is expected until the reorder script runs.
## Unresolved
- TabPFN licence terms and XGBoost 3.3 default come from search snippets (XGBoost also confirmed locally); check current licence text.
- Q52 latency figures are machine-specific (model size 3,414 KB reproduced; timings differ here).
- checks.py --run: only Q3 timed out under shared-machine load; its output was verified in a separate run.
