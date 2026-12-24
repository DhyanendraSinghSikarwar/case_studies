# Book 1 Part 06 — 2026 review (2026-12-24)

## Fixed
- Q8, Q20: SARIMA AIC was compared with d=1 ARIMA AICs (different differencing, not comparable). Now compared on test MAE (5.25 / 3.19 / 1.46).
- Q8, Q9, Q20, Q21, Q25, Q26, Q27: "continuation of another question" code made self-contained (items get reordered).
- Q22: Prophet code now runs (prophet 1.6.0): MAE 2.8 vs seasonal naive 4.7; interval description corrected; maintenance-mode note added.
- Q33: unreproducible simulation replaced with code and real numbers. Q35, Q47: code added so every quoted number reproduces.
- Q51: removed `verbose=` (gone in statsmodels 0.15); independent-walk coint test now printed. Q34 snippet made runnable.
- Q49: rewritten for Chronos-2, TimesFM 2.5/3.0, Moirai 2.0 (WebSearch snippets); covariate claim updated.
- Q1, Q9, Q26, Q28, Q30, Q36, Q41, Q42, Q54: small accuracy/wording fixes.
- Stars: Q4, Q6 to 2; Q45, Q49 to 2. Header counts and date updated.

## Added
- Q55 big sale-event forecasting; Q56 "raise accuracy from 70% to 90%" (noise floor). Code executed.

## Unresolved / not verified
- Q49 code not executed (model weights blocked here). TimesFM 3.0 licence terms conflict across sources: text says check.
- Prophet maintenance status is from search snippets of repo mirrors.
- M4/M5 and company-loop claims not re-verified.
- checks.py: "stars not sorted" is expected until renumber.py runs; Q49 run fails (download blocked).
