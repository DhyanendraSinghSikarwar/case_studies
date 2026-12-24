# Book 1 Part 02: 2026 review (2026-12-24)
## Fixed
- Q9: `penalty=None` crashed on scikit-learn 1.10 (argument removed); now `C=np.inf`.
- Q15: MAPE asymmetry was stated backwards (over-prediction is the uncapped side).
- Q18, Q34: `liblinear` is deprecated in scikit-learn 1.10.
- Q22 and header: added the `C` -> `alpha = 1/C` change and removal of `penalty=`.
- Q30: `multi_class` argument is gone; softmax is the default.
- Q35: noted Tecton is now part of Databricks.
- Q36: buggy excerpt marked as text; "0.763" softened to about 0.76 (my rerun 0.765).
- Q38: Firth package claim hedged.
- Q48: monotonicity violation counts updated to what current sklearn gives.
## Added
- None: coverage is already broad (51 items); Part 11 and Part 12 hold the LLM and point-in-time angles.
## Stars
- Q13, Q14 3->2.
## Check
- 47 python blocks. Q47 timed out once under parallel load; run alone it passes (about 20 s) and matches 0.39 / 0.11.
- Code with `C=` still runs but raises FutureWarning on 1.10; left as is so it also runs on older versions.
- "stars not sorted" is expected until the reorder script runs.
## Unresolved
- Tecton and scikit-learn facts come from search snippets and library warnings; vendor pages not opened.
