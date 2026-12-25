# Review: ml_industry_case_studies/edtech (12 cases) + 00_index.md, 99_frameworks_and_lessons.md

Arithmetic recomputed by script; all python snippets run on mock data after the fixes; relative .md links resolve.

## Fixed
- 09: flagged list 1 lakh -> 1.1 lakh (60,800 caught at 55% precision); 30,000 calls stated as one per learner; label maturity up to 6 weeks.
- 10: source-rate snippet shifted 45*24 ROWS, not 45 days (leakage); replaced with date-based as-of join plus smoothing.
- 51: gain-to-renewal is survey correlation; off-policy evaluation needs randomised exploration first.
- 52: model-vs-consensus compared with human-vs-human (not like for like); "ceiling" softened; 27 Cr is before 3 Cr platform cost; 10% audit sees only ~3,600 of 36,000 large errors.
- 53: response volume 3 -> 6 crore/month (diagnostics alone ~4.2 crore); stop rule 0.30 -> 0.33; 25 items needs discrimination ~1.2; pick_next crashed (index misalignment).
- 54: 75,000 -> 84,000 positives; weekly positive rate for 30-day label 0.15% -> 0.6%; added check that completers must buy at 18%.
- 55: snippet labelled already-refunded rows negative and dropped zero-activity learners; scoring schedule made consistent; 36% save rate needed among reached.
- 56: 10% headroom cannot absorb 2-3x exam peaks (claims changed); number check now counts repeats.
- 57: mixed-model independence assumption; Spearman-Brown for split-half; snippet now gets uncertainty.
- 58: response model cannot fix outcome-driven non-response; calibration_curve takes no weights (snippet replaced).
- 59: 24-month LTV cannot be observed in 20 months of data; marginal YouTube spend is below break-even; phased ~5 months.
- 60: random-audit positives ~45 -> 10-20 a quarter; "10 to 25%" -> "7 to 25%"; children's monitoring restriction under DPDP.
- 00/99: DPDP Rules timing note; 99 title says 10 core cases; ETA "half of orders" wording.

## Unresolved
- All figures are teaching assumptions (save rates, lift, conversion); no data or notebooks to verify them.
- DPDP: whether edtech apps qualify for the educational-institution exemption is a legal question; checked by search snippets only (notified Nov 2025, main duties May 2027).
