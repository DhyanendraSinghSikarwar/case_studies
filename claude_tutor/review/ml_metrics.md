# Review: ml_metrics_casestudy (14 files)

## Fixed
- classification_part3, BCE case 5: the per-class loss terms shown did not add to the stated 0.9729; replaced with the correct terms.
- 1_classification metrics.md: multi-class snippets (8.2 to 8.4) used the binary y_true and failed; added y_true_mc / y_pred_mc.
- same file: macro-F1 shown as 0.7135, correct rounding is 0.7136.
- same file Q56: 0.947 to 0.018 precision figures needed recall 0.90 and FPR 0.05 (not the FPR 0.092 of the example); now stated.
- same file Q52: removed the claim that AP is an "unbiased" estimate.
- 2_regression_metrics.md Q82: wrong advice (preferred a model for "only average miss" when averages were equal).
- same file: leverage sum rule said 4 while the table sums to 2; Huber "bounded influence" now excludes high-leverage x points;
  quantile subadditivity no longer stated as always true; "beats the theoretical ceiling" corrected;
  log back-transform shortfall wording; removed a nonsensical greater_is_better version note.
- regression_metrics_case_studies.md matrix: Poisson/Tweedie deviance is scale-dependent (only Gamma is not).
- regression_part4 Huber case 3: ambiguous sum wording.

## Checked
- Arithmetic in the part files scanned by script; many non-arithmetic numbers (AUC, NLL, CRPS, AIC/BIC, CCC, Wilson) recomputed.
- Python blocks of both course files executed; numeric comments matched. Internal links and anchors in index and part files resolve.

## Unresolved / not done
- Not every line of prose was read: the part files were reviewed through numeric examples, decision rules, formulas and
  index tables; the two course files through code runs, arithmetic scan, interview Q&A and spot checks.
- Some course snippets are sketches that need the reader's own variables (y_scores, model, X, w, delta); left as they are.
- Some case examples cannot be recomputed because the underlying data is not given (for example several QWK and Cp values).
- The R-squared_pred -0.72 example rests on leverages the file itself calls illustrative.
