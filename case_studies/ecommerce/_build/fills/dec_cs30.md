---

# Case Study 30 — Buy Box winner selection and seller quality · `cs30_buy_box_seller_quality.ipynb`

## D-30-01: Data source: synthetic marketplace calibrated to the audit

- Date: 2026-12-25
- Case: 30
- Context / question: No Buy Box or seller data is released.
- Options considered: Scraping (against terms); synthetic data.
- Decision: Simulate 20,553 competitions with a hidden rule and survey respondents.
- Why: Lets the audit be graded against a known truth.
- Assumption checks / evidence: Related win share 88.0% vs audit 87.74%.
- Impact if wrong / mitigation: Matches to audit figures are by construction.

## D-30-02: Count survey shares per evaluation, not per related offer

- Date: 2026-12-25
- Case: 30
- Context / question: Some tasks show two related offers.
- Options considered: Share of related offer rows chosen; share of evaluations choosing any related offer.
- Decision: Share of evaluations; chance level is the share of shown offers that are related.
- Why: The audit reports 407 of 750 evaluations.
- Assumption checks / evidence: 421 of 750 = 56.1% (the per-row figure was 46.6%).
- Impact if wrong / mitigation: None; it matches the audit's definition.

## D-30-07: ₹ case: report customer cost beside platform effect

- Date: 2026-12-25
- Case: 30
- Context / question: A redesigned rule raises prices paid.
- Options considered: Platform effect only; customer and platform both.
- Decision: Report both; do not recommend the redesign as specified.
- Why: Commission on higher prices is not value created.
- Assumption checks / evidence: Customers about ₹5,350 crore a year more; defect cost avoided about ₹404 crore.
- Impact if wrong / mitigation: Volumes are assumed; demand response is not modelled.
