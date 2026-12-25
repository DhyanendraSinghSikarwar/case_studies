# Review: ecommerce cs01 to cs13 (ecommerce_A)

Reviewed 9 notebooks (cs01, 02, 03, 05, 07, 08, 11, 12, 13). Cases 4, 6, 9, 10 have no notebook, so no card.
All 9 pass `_build/nbtool.py verify`. Cards and `_list.md`: claude_tutor/case_studies/ecommerce/.

## Fixed
- cs01: leaked live-speed feature removed (pickup-stage error 1.4 -> 2.2 min); switchback 9 -> 24 days; extrapolation caveat added.
- cs02: conclusions were never written; written. Newsvendor ratio was inverted (0.73 -> 0.27). Money table no longer adds the label-fix column twice. Labels corrected.
- cs03: several conclusions disagreed with outputs.
- cs05: coverage figures corrected to outputs; caution that cheaper methods beat conformal under the assumed costs.
- cs07: wasted-share used the wrong denominator (expiry 4.07 -> 1.87% is really 12.2 -> 10.0%); upper-bound caveats added.
- cs08: "true" event-study effect included later promotions (true net +24.2% -> +18.0%), which reverses the diagnosis.
- cs11: price generator bug (prices up to tens of thousands of rupees); value 700 -> 27 crore a year. MLP error also moved.
- cs12: money cell crashed (wrong array axis); conclusions written.
- cs13: conclusions written; cache description corrected. Note: two-stage training is worse than human-only (85.0 vs 92.0%).
- decision.md entries added for cs02, 03, 05, 08, 11, 12, 13; status marked in README and the reference file.

## Unresolved
- data/cs11/styles.csv.gz in the repo still has the old prices. Run the notebook to regenerate it (data was not copied back).
- cs05: re-running unchanged code gives slightly different numbers (e.g. conformal breach 5.1 vs stored 4.9%, 3-day feedback 32 vs 34%). Stored outputs kept.
- Reference file links for cases 1 to 13 not checked: the network here blocks those hosts. Dated facts there were not re-verified.
- cs13: the search-success test uses the two-stage system, not the better human-only one.
- cs02: dispatch quantile is tuned on true times, which real data does not have.
