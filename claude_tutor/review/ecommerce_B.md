# Review: ecommerce cases 14 to 30 (cs23, cs24, cs28 have no notebook)

## Fixed
- cs14: active-learning value counted detection twice (about ₹12 crore, now ₹6.6 crore, text says ₹7).
- cs15: split described correctly; A/B size now matches the 5% ship rule (about 6,000 per arm).
- cs16: "all about 0.92" and blend-versus-ranker wording corrected.
- cs17: added λ=1 to the money table. It is worth about ₹261 crore against ₹128 crore for the recommended-for-revenue λ=3.
- cs18: notebook was unfinished and had a crashing cell (patsy C shadowed); hit-rate sample size used the wrong spread. Now run and written.
- cs19: luck share in the marketplace result, eligible users and washout wording.
- cs20: model count, calibration wording; label-delay split now stated as optimistic.
- cs21: notebook had 15 unwritten conclusions; filled.
- cs22, cs25, cs26: one or two wrong sentences each.
- cs27: a hypothesis reported "not rejected" was rejected; break-even depth text corrected.
- cs29: "times as likely" was an odds ratio; safety rollback rule would have fired immediately.
- cs30: notebook was never run. Fixed a crash, a baseline counted per offer, and survey shares divided by related offers instead of votes (46.6% is really 56.1%). The redesign makes customers pay ₹73 more per order (about ₹5,350 crore a year); recommendation now says do not ship it.
- decision.md entries, reference-file status and README index updated; all 14 notebooks pass nbtool verify.
- 14 tutor cards written and added to _list.md.

## Not done or unresolved
- No full re-run of every notebook for reproducibility: only cs14, cs15, cs17, cs18, cs30 were executed in this review. The others were checked from stored outputs and code.
- External links and company claims in the reference file were not re-checked online.
- Simulation limits remain: cs20 split is optimistic; cs16 spelling dictionary shares the noise rules; cs14 money assumes a carousel on every view; cs30 treatment shares match the audit by calibration.
- cs30's price-guarded rule is proposed but not tested.
