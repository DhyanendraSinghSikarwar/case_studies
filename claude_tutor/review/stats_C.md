# Review notes: stats_case_study cases 19-27 and folder documents (2026-12-25)

## Fixed
- 24: block threshold was wrong (compared block with pass, ignored cheaper investigation). Now block above 80%, investigate 2.5-80%; 41 genuine blocked (was 68), cost 18.75 lakh. Notebook, tables, README, deck. Also channel fraud counts and importance label.
- 27: "95% of attainable profit" compared realised with expected; like for like is 98.5%. Also thin-file miss explanation, two added limitations.
- 26: Weibull intervals used BFGS approximate Hessian (unstable); now numerical Hessian. Wording on "four numbers", unsupported "78%", "coverage simulation", causal claim.
- 21: "two thirds" -> "nearly three quarters"; added that break-even ignores extra fee income (also decision_framework.md).
- 22: perfect-information value was described as the oracle's gain; relabelled.
- 19: removed Sidak (never used); "Holm always beats" softened. 20: 5.5 -> 5.6 points. 23: importance label.
- README.md: removed claim of data_dictionary.md files (none exist); sklearn also used in case 13.
- tools/check_book.py: 0 problem areas after edits.

## Unresolved / notes
- Cases 19, 20, 21, 23 had markdown-only edits; stored outputs unchanged, their decks not rebuilt. 25 unchanged.
- Re-running with other library versions moves some figures slightly (19 simulation third decimal; 25 SARIMA rolling-origin MAPE 9.8 vs 10.5 and its coverage). Committed outputs kept.
- Case 19 is very slow to execute in this container (about 10 minutes).
- 22: the follow-up sample size (7,000 per arm) assumes an 8% base rate; left as is.
