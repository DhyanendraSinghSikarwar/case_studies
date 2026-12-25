---

# Case Study 12 — Hierarchical probabilistic forecasting and reconciliation (CLOVER-style) · `cs12_hierarchical_probabilistic_forecasting.ipynb`

## D-12-01: Data source — synthetic hierarchy with a known shock structure

- Date: 2026-12-25
- Case: 12
- Context / question: Supply-chain demand is confidential and the CLOVER paper uses public non-Indian sets.
- Options considered: public hierarchical sets; a synthetic national hierarchy with chosen shared shocks.
- Decision: 96 FC by category series, 117 nodes, 208 weeks, synthetic.
- Why: We can test whether dependence-aware methods recover a known structure.
- Assumption checks / evidence: 150 duplicates, 48 outage cells and 12 keying errors handled.
- Impact if wrong / mitigation: Real shocks are heavier-tailed; re-rank methods on real data.

## D-12-02: Method — a coherent bottom-up or factor-model forecast, never top-down

- Date: 2026-12-25
- Case: 12
- Context / question: Which reconciliation should planning use?
- Options considered: base, bottom-up (dependent and independent), top-down, OLS, WLS, MinT, factor model.
- Decision: Factor model or bottom-up; MinT acceptable.
- Why: Scaled CRPS 0.0932 against 0.0937 base (not significant); top-down 0.1038.
- Assumption checks / evidence: 13 rolling origins, origin bootstrap; only about 6.5 independent windows.
- Impact if wrong / mitigation: Keep monitoring by level; coverage at national level is only 65%.

## D-12-07: Value the quantile order rule, not reconciliation

- Date: 2026-12-25
- Case: 12
- Context / question: What changes in rupees?
- Options considered: saving against ordering the mean; saving against the incoherent base distribution.
- Decision: Report both.
- Why: The first is about ₹0.35 crore a year on this network (25% of cost); the second is about zero.
- Assumption checks / evidence: cu ₹135, co ₹35 assumed; scenarios ₹0.02 to ₹0.82 crore.
- Impact if wrong / mitigation: Re-estimate shortage and holding costs before using the quantile.
