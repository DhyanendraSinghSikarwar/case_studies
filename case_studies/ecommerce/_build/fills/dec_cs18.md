---

# Case Study 18 — Cold-start feeds and exploration bandits (Meesho and Myntra) · `cs18_cold_start_exploration_bandits.ipynb`

## D-18-01: Data source: synthetic users, clicks and widgets with hidden truth

- Date: 2026-12-25
- Case: 18
- Context / question: Neither company releases cold-start or widget logs.
- Options considered: Public recommender datasets (no demographics plus widget lifecycle); synthetic data.
- Decision: Simulate 40,000 new users and 80 widgets with known click probabilities.
- Why: Only a known truth allows an oracle and paired policy comparisons.
- Assumption checks / evidence: 39,920 clean users; 156,945 early clicks; 21.6% with no click.
- Impact if wrong / mitigation: All effect sizes follow from our assumptions; only the method carries over.

## D-18-02: Report that the single model beats the gated blend

- Date: 2026-12-25
- Case: 18
- Context / question: The blend mirrors the documented gated design but did not win.
- Options considered: Tune the blend until it wins; report as found.
- Decision: Report as found and recommend the single model here.
- Why: No tuning per the brief.
- Assumption checks / evidence: Hit rate 47.6% single vs 47.0% blend vs 45.4% cohort (Holm p < 1e-4).
- Impact if wrong / mitigation: A richer neural blend may win; re-test with live data.

## D-18-03: Compare bandits against random exploration, not only greedy

- Date: 2026-12-25
- Case: 18
- Context / question: Greedy gives a new widget almost no traffic.
- Options considered: Greedy only; also 5% random exploration.
- Decision: Use both baselines and quote the gain over random exploration as base case.
- Why: Gains against greedy are large partly by construction.
- Assumption checks / evidence: Thompson sampling +8.5% over 5% random, +47% over greedy.
- Impact if wrong / mitigation: Real baselines with content features would shrink the gap.

## D-18-08: Rupee business case assumptions

- Date: 2026-12-25
- Case: 18
- Context / question: No volumes or margins are disclosed.
- Options considered: No money estimate; wide scenario range.
- Decision: State assumptions and give worst, base and best.
- Why: Shows scale without false precision.
- Assumption checks / evidence: Blend about ₹1.0 crore a year; widgets about ₹23 crore (₹0.66 to ₹95).
- Impact if wrong / mitigation: Activation link is assumed; measure it in an A/B test.
