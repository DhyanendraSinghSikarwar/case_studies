# Review: ml_industry_case_studies/qcommerce (24 cases)

## Fixed
- 05: quantile objective (not Poisson/Tweedie); rolling feature code crossed series; availability arithmetic explained.
- 06: 9 to 11 crore orders/yr; tight P80 promise note; dated Jan 2026 10-minute tagline fact (PTI).
- 07: elasticity lift, log(0), switchback limits, margin vs elasticity condition.
- 08: inconsistent targets, invented pilot claim, implied margin, recount value recomputed.
- 31: SKU count, IPW weighting code, possible double count flagged.
- 32: incrementality factor definition was inverted.
- 33: utilisation arithmetic. 34: pick-time quantile logic backwards; CP-SAT penalty so small nothing was assigned.
- 35: success target below baseline; alert level; value under average replacement.
- 36: newsvendor overage cost for 3-5 day shelf life. 37: "all fresh" accuracy claim wording.
- 38: retention gain overstated (net about +4 Cr); code and holdout example.
- 39: smearing correction, time split, A/B wording. 40: abuse and false-positive figures.
- 41: EV formula; retention benefit 4x overstated (total 5.4 to 3.5 Cr); null diet mark.
- 42: sample size; upper-estimate flag. 43: SKU count, baseline seconds, walking saving cannot reach the target alone.
- 44: recovered duplicate value (total 7.6 to 7.0 Cr); review-effort wording; "Pack of N" parsed as single pack.
- 45: dual-source example conclusion; censoring wording. 46: illogical leadership answer.
- 47: clicks and conversion off by 10x (3.3 lakh clicks, 3.5% conversion).
- 48: double-counted 0.9 Cr removed; SQL windows and churn label.
- 49: GPS point volume. 50: noise floor in WAPE terms (17%/12%); saving ignores action cost (note added).

## Unresolved
- No data or notebooks. All figures are teaching assumptions; only arithmetic was checked.
- Baselines differ between cases (availability, waste, etc.), so savings must not be added across cases.
- Code blocks are sketches. Some ran on toy inputs; SQL and several Python edits (38, 39, 41, 45, 46) were not executed.
- 43: ETA/conversion benefit assumes all pick time saved reaches the customer.
- 45: stated open-PO count looks low against PO volume and lead time.
- 00_index not rechecked.
