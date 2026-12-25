---

# Case Study 13 — Hinglish search query translation (Flipkart) · `cs13_hinglish_search_queries.ipynb`

## D-13-01: Data source — synthetic Hinglish queries with a hidden true translation

- Date: 2026-12-25
- Case: 13
- Context / question: Search logs and tagged sets are confidential; no public product-search Hinglish data with true translations exists.
- Options considered: social-media code-mixing corpora (no catalogue, not product search); synthetic queries with a hidden translation and catalogue.
- Decision: 150,000 synthetic queries (21.07% Hinglish), 21,000 human-tagged, 11,800 catalogue products.
- Why: Accuracy and search success can be scored against the truth.
- Assumption checks / evidence: Only the 21% share and the "articulation gap" idea are documented; spellings, templates and API noise are assumed.
- Impact if wrong / mitigation: Real Hinglish is more varied, so scores are optimistic; re-measure on real tagged queries.

## D-13-02: Gate queries with a character-pattern language ID

- Date: 2026-12-25
- Case: 13
- Context / question: Translating every query damages English ones.
- Options considered: keyword list; seen-word lookup; Naive Bayes; logistic with and without neighbour context.
- Decision: Logistic on character n-grams with context as the gate.
- Why: Word recall 99.9% against 20.5% for keywords; context adds nothing significant (p = 0.69).
- Assumption checks / evidence: Without the gate 3.10% of English test queries change; with it 0.00%.
- Impact if wrong / mitigation: Monitor English queries changed, with a 0.5% guardrail.

## D-13-03: Prefer the human-label translator over pseudo-label plus human

- Date: 2026-12-25
- Case: 13
- Context / question: The documented design pre-trains on API labels, then human labels. Does it help here?
- Options considered: API; stage 1 only; human only; two-stage; two-stage with query memory.
- Decision: Recommend human-only; re-test on real data.
- Why: Exact match 92.0% human-only against 85.0% two-stage and 20.2% API. The API's errors are systematic.
- Assumption checks / evidence: McNemar, 211 against 1 discordant queries; same ranking at every label count.
- Impact if wrong / mitigation: A better real API could reverse this. The search-success section used the two-stage system.

## D-13-07: Value translation through search success, with a haircut

- Date: 2026-12-25
- Case: 13
- Context / question: What is the change worth?
- Options considered: exact match only; success@10 converted to orders.
- Decision: 1 crore searches a day, 4-point order gap, ₹650 order at 12% margin, 50% sim-to-real haircut.
- Why: Links the offline metric to money; all inputs are stated assumptions.
- Assumption checks / evidence: Base ₹87 crore a year (₹15 to ₹266 crore) against no translation; about ₹52 crore against an existing API.
- Impact if wrong / mitigation: Confirm with an A/B test on orders.
