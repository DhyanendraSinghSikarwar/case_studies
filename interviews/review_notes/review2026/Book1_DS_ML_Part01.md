# Book 1 Part 01: 2026 review (2026-12-24)
## Fixed
- Q3: LLM follow-up now separates RLHF, DPO and RL with checkable rewards.
- Q5: LOO variance claim softened (model dependent).
- Q11: diverged-run loss (lr=500) is version dependent; old 10.52 did not reproduce (6.2 on sklearn 1.10). Noted `C` -> `alpha` deprecation.
- Q13: added iris driver so the quoted accuracies are reproducible.
- Q15: hyperparameter names updated for scikit-learn 1.10 (`alpha`, `l1_ratio`; `penalty` removed).
- Q18: code fragment (undefined df) replaced by a runnable script matching the example.
- Q30: excerpts marked as text (they are not standalone); honest R2 now "about -1.9" (old -1.995 did not reproduce).
- Q35: added code; reproduces bias^2 0.002, variance 0.101, total 0.352.
- Header: stale star ranges removed.
## Added
- Q36 (2 stars): covariate / label / concept shift and adversarial validation, code run.
## Stars
- Q13 3->2; Q21, Q28, Q30 2->3; Q34 1->2.
## Check
- 27 python blocks run, 0 fail. "stars not sorted" is expected until the reorder script runs.
## Unresolved
- Ng & Jordan and Bergstra & Bengio citations are standard, not re-checked on the web.
- scikit-learn 1.10 facts come from search snippets only (pages not opened).
