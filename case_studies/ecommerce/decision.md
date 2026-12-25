# Decision Log: Indian Ecommerce and Quick-Commerce Case Studies

Every sourcing, modelling and interpretation decision, in the format used in the fintech project: **Date / Case / Context / Options / Decision / Why / Assumption checks / Impact**, followed by a summary table at the end.

---

# Project-wide decisions

## D-0-01: All outcome data is synthetic

- Date: 2026-10-17
- Case: 0 (all)
- Context / question: Ecommerce, quick-commerce and food-delivery logs are confidential. Can public data replace them?
- Options considered: public datasets (Instacart, Olist, Retailrocket, Criteo, Kaggle-hosted sets: several are Kaggle-only or lack the needed fields); scraping marketplaces (terms-of-service and robots restrictions); synthetic data calibrated to documented figures.
- Decision: Synthetic data with hidden ground-truth columns (prefixed `_`), calibrated to figures the cited sources state. No Kaggle data and no scraping.
- Why: Only simulation provides both realistic messiness and a known truth against which methods can be checked.
- Assumption checks / evidence: Each notebook separates documented from simulated parameters in section 2.
- Impact if wrong / mitigation: Magnitudes are illustrative. Methods transfer; re-run on real data.

## D-0-02: Evidence levels and substitutions in the case list

- Date: 2026-10-17
- Case: 0 (all)
- Context / question: Public method detail is uneven across companies.
- Options considered: fill gaps from memory; substitute a better-documented company; mark ND.
- Decision: Research agents recorded only facts they opened, substituted better-documented companies where needed (stated in each entry), and marked everything else ND. Six cases are Weak: the notebooks for those are interview-standard problems on simulated data.
- Why: Not inventing "documented" facts.
- Assumption checks / evidence: Evidence column in the README; entries in the reference file.
- Impact if wrong / mitigation: None.

## D-0-03: Same method standards as the fintech series

- Date: 2026-10-17
- Case: 0 (all)
- Context / question: Which standards apply to every notebook?
- Options considered: ad hoc; the fintech standards.
- Decision: Seed 42; pandas, numpy, scipy, statsmodels, scikit-learn, matplotlib, seaborn (xgboost or boosting via scikit-learn); every chart titled, labelled and followed by a takeaway; observations written after execution; no hyper-parameter tuning; honest reporting of null and negative results.
- Why: Comparability and honesty.
- Assumption checks / evidence: `_build/nbtool.py verify` on every notebook.
- Impact if wrong / mitigation: None.

---

# Case Study 1 — Delivery-time promise and live ETA (Swiggy) · `cs01_delivery_eta_prediction.ipynb`

## D-1-01: Data source — synthetic sessions, delivery legs, and a randomised promise offset

- Date: 2026-10-17
- Case: 1
- Context / question: We need cart sessions with both the shown promise and the outcome, plus a causal handle on what a promised minute costs.
- Options considered: public delivery datasets (none Indian, none with the shown promise or conversion); synthetic data.
- Decision: 220,000 sessions across 3 cities with four delivery legs, a legacy promise and a ±3 min randomised offset.
- Why: The conversion cost of a promised minute cannot be learned from observational logs alone.
- Assumption checks / evidence: Legs add up to the total within 0.02 min; covariates balanced across offsets.
- Impact if wrong / mitigation: Magnitudes are illustrative; the method transfers. Re-estimate with a real randomised test.

## D-1-02: Synthetic parameters — last mile dominates, legs negatively correlated

- Date: 2026-10-17
- Case: 1
- Context / question: How should delivery legs be modelled?
- Options considered: independent legs; legs linked through a rider-waiting mechanism.
- Decision: The second, so a rider who arrives early waits longer.
- Why: The documented stage-wise structure and the practical failure of summing independent leg models.
- Assumption checks / evidence: Last mile 54% of variance; wait vs first mile correlation −0.47.
- Impact if wrong / mitigation: Real correlations differ; test on real stage logs.

## D-1-03: Model choice — direct model for the total, joint network for stage-wise ETAs

- Date: 2026-10-17
- Case: 1
- Context / question: Predict the total directly, sum independent leg models, or use a joint model?
- Options considered: legacy promise, restaurant-hour mean, gradient boosting, four independent leg models, joint multi-output network.
- Decision: Gradient boosting for the cart promise; the joint network where stage consistency matters.
- Why: Boosting MAE 4.63 vs legacy 9.52 (paired ΔMAE −4.9, CI −4.96 to −4.82); summing independent legs 4.99 and biased by −2.8 min.
- Assumption checks / evidence: Time-based split (train to day 20, test the last week); Wilcoxon p < 1e-4.
- Impact if wrong / mitigation: Drift would erode the gain; monitor MAE and coverage weekly.

## D-1-04: Promise is a quantile — calibrate by binomial test

- Date: 2026-10-17
- Case: 1
- Context / question: What number should the customer see?
- Options considered: predicted mean; mean plus padding; quantile model at level τ.
- Decision: Quantile gradient boosting; coverage is checked against τ.
- Why: Coverage 50.3 / 60.4 / 70.3 / 79.9 / 89.8% for τ = 0.5…0.9, all binomial p > 0.14.
- Assumption checks / evidence: Calibration holds in almost every segment; fast-prep kitchens over-covered (81.5%, q = 0.0008).
- Impact if wrong / mitigation: Rain calibration is untested (dry test week); test before the monsoon.

## D-1-05: Estimate the cost of a promised minute from the randomised arm

- Date: 2026-10-17
- Case: 1
- Context / question: How much does a longer promise reduce orders?
- Options considered: observational slope; randomised ±3 min offset.
- Decision: Randomised logistic estimate, with the observational slope as a check.
- Why: OR 0.960 per minute (CI 0.954 to 0.967) vs observational 0.957; placement 69.3 / 66.8 / 63.9% at −3 / 0 / +3 min.
- Assumption checks / evidence: Covariates balanced across offsets.
- Impact if wrong / mitigation: Real observational slopes are usually more biased; keep the randomisation running.

## D-1-06: Pick the percentile by expected margin with a service guardrail

- Date: 2026-10-17
- Case: 1
- Context / question: Which τ should we ship?
- Options considered: τ = 0.5 to 0.9 on the test week.
- Decision: τ = 0.7 (+₹1.81 per session, 10.6% late by more than 5 min) over τ = 0.5 (+₹2.20, 20.0% late).
- Why: Legacy is already late 14.5% of the time; a rise to 20% is not acceptable when lateness costs are assumed small.
- Assumption checks / evidence: Margin ₹55, care contact ₹40, cancellation ₹180; 5 lakh orders a day.
- Impact if wrong / mitigation: Replace assumed costs with measured ones; the choice may move toward a higher τ.

## D-1-07: Live ETA — chain the stage models, accept real jumps

- Date: 2026-10-17
- Case: 1
- Context / question: Do chained stage models reduce ETA jumps?
- Options considered: independent stage models; chained models.
- Decision: Chained models; no extra smoothing at pickup.
- Why: Early-stage jumps fall ~10% (1.21 vs 1.35 min) but the pickup jump is about 2.9 min either way, with 16% of customers seeing > 5 min.
- Assumption checks / evidence: Wilcoxon p < 1e-4.
- Impact if wrong / mitigation: A damper may hide real information; test the customer experience.

## D-1-08: Validation — switchback test, not a session-level A/B

- Date: 2026-10-17
- Case: 1
- Context / question: How should we test the new promise live?
- Options considered: session-level randomisation; city-hour switchback.
- Decision: Switchback with about 463 blocks per arm (about 24 days for both arms) for +1 pp conversion.
- Why: Sessions in a city-hour share rider supply and demand, so session-level randomisation understates variance; between-block SD of conversion is 0.054.
- Assumption checks / evidence: Session-level needs 34,550 per arm for +1 pp (138,746 for +0.5 pp).
- Impact if wrong / mitigation: Carry-over between blocks; add a washout period.

---

# Case Study 7 — Quick-commerce demand forecasting with censored sales (Swiggy Instamart) · `cs07_quickcommerce_demand_forecasting.ipynb`

## D-7-01: Data source — synthetic dark-store sales with hidden true demand

- Date: 2026-10-17
- Case: 7
- Context / question: We need sales that are cut by stock and the true demand behind them.
- Options considered: public retail sales sets (none censored, none quick-commerce); synthetic data.
- Decision: 40 stores × 200 SKUs × 105 days, negative-binomial demand, legacy replenishment, substitution spill, perishable waste.
- Why: Only a simulation lets us score a forecast against true demand.
- Assumption checks / evidence: 29.6% stock-out days, mean availability 91.6%.
- Impact if wrong / mitigation: Magnitudes are illustrative; the method transfers.

## D-7-02: Synthetic parameters — legacy rule ratchets stock down

- Date: 2026-10-17
- Case: 7
- Context / question: How should replenishment be modelled?
- Options considered: perfect stocking; stock = last 7 days of sales × 1.10 + 0.5.
- Decision: The second, plus 8% short shipments.
- Why: Sales-based replenishment is the classic censoring trap.
- Assumption checks / evidence: Stock falls 0.8 pp of demand a week (p = 0.04) and settles near 93%.
- Impact if wrong / mitigation: Real rules differ; the ratchet is mild here.

## D-7-03: De-biasing — availability scaling first, profile scaling when estimable

- Date: 2026-10-17
- Case: 7
- Context / question: How do we recover demand from censored sales?
- Options considered: raw sales, availability scaling, profile scaling.
- Decision: Availability scaling as the default; profile scaling when an intraday profile is available.
- Why: Error on stock-out days 40.5% (raw), 16.6% (availability), 1.5% (profile).
- Assumption checks / evidence: Profile scaling uses the simulator's own profile, so 1.5% is an upper bound.
- Impact if wrong / mitigation: A mis-estimated profile would reduce the gain; test on held-out stores.

## D-7-04: Evaluate against true demand, not sales

- Date: 2026-10-17
- Case: 7
- Context / question: Which metric picks the right model?
- Options considered: wMAPE vs observed sales; wMAPE vs true (estimated) demand.
- Decision: Report both; select on true demand.
- Why: Rankings disagree (Spearman −0.50); raw-sales models under-forecast by ~28%.
- Assumption checks / evidence: De-biased GBM wins in all three test weeks and all pairwise tests (Holm p < 1e-4).
- Impact if wrong / mitigation: In practice true demand is unobserved; use estimated demand and availability.

## D-7-05: Grouping SKUs is for substitution, not accuracy

- Date: 2026-10-17
- Case: 7
- Context / question: Does forecasting at the SKU-group level improve accuracy?
- Options considered: SKU-level GBM; group-level GBM allocated to SKUs.
- Decision: Keep SKU-level forecasts.
- Why: wMAPE 0.448 vs 0.454 (CI −0.0074 to −0.0046); slow movers 0.82 either way.
- Assumption checks / evidence: Substitution and availability effects not tested here.
- Impact if wrong / mitigation: If substitution is strong in practice, grouping may help availability estimates.

## D-7-06: Stock by class-specific critical ratio

- Date: 2026-10-17
- Case: 7
- Context / question: What service level should each SKU get?
- Options considered: legacy rule; mean forecast × 1.0/1.1; one quantile (τ = 0.9); class-specific critical ratio.
- Decision: Class-specific ratio (0.93 non-perishable, 0.42 perishable).
- Why: +₹28.2 per store-SKU-day (CI 26.5 to 29.9); fill 88.5% vs 71.3%; expiry 10.0% vs 12.2% of perishable stock. One τ = 0.9 loses ₹11.3.
- Assumption checks / evidence: Quantile coverage conservative because stock is an integer.
- Impact if wrong / mitigation: Margins and waste costs are assumed; re-fit the ratios with real costs.

## D-7-07: Business case — scale to 1,000 stores × 200 core SKUs

- Date: 2026-10-17
- Case: 7
- Context / question: What is the annual value?
- Options considered: point estimate; CI bounds; haircut for long-tail drag.
- Decision: About ₹206 crore base, ₹97 crore pessimistic (×0.5 on the CI low).
- Why: Linear scale-up of a 200-SKU assortment is optimistic.
- Assumption checks / evidence: Test window has no festival days; festival behaviour is untested.
- Impact if wrong / mitigation: Validate with a store-level holdout on fill rate, expiry and profit.

---

# Case Study 15 — Item-to-item collaborative filtering (Amazon) · `cs15_item_to_item_collaborative_filtering.ipynb`

## D-15-01: Data source — synthetic purchases with hidden taste and popularity

- Date: 2026-10-17
- Case: 15
- Context / question: We need purchases plus a known truth so that offline and online evaluation can both be run.
- Options considered: public logs (Instacart, Retailrocket, Amazon reviews; none Indian, none with known truth); synthetic data.
- Decision: 15,000 customers × 2,500 items over 180 days with a 12-dimension taste model, long-tailed popularity and 120 accessory pairs.
- Why: The digital-twin test needs a hidden click model.
- Assumption checks / evidence: Density 0.44%; 15.5% of customers with 3 or fewer purchases; top 1% of items = 21% of purchases.
- Impact if wrong / mitigation: Method rankings depend on the taste-vs-popularity mix; re-measure on real logs.

## D-15-02: Evaluation protocol — leave the last purchase out, in time order

- Date: 2026-10-17
- Case: 15
- Context / question: How do we score a recommender without leaking the future?
- Options considered: random hold-out; leave-last-out by time.
- Decision: Hold out each customer's last purchase; report HR@10, NDCG@10, MRR, with Wilson CIs.
- Why: Random hold-out lets the model see later behaviour.
- Assumption checks / evidence: 14,160 evaluation customers.
- Impact if wrong / mitigation: Logged purchases reflect past exposure; confirm with a live test.

## D-15-03: Item-to-item filtering as the default

- Date: 2026-10-17
- Case: 15
- Context / question: Which method should generate candidates?
- Options considered: best-sellers, user-based CF, item-to-item, damped item-to-item, SVD-32, sequence-aware co-purchase.
- Decision: Item-to-item with a top-50 neighbour table.
- Why: HR@10 19.7% (CI 19.1% to 20.4%) vs 11.2% for best-sellers; every gap significant (McNemar, Holm p < 1e-4).
- Assumption checks / evidence: Smallest gaps are to user-based (0.015 NDCG) and sequence-aware (0.017).
- Impact if wrong / mitigation: Matrix factorisation was untuned; revisit with tuning.

## D-15-04: Cold start — fall back to best-sellers for the first purchase

- Date: 2026-10-17
- Case: 15
- Context / question: Does item-to-item work for customers with little history?
- Options considered: item-to-item for all; best-sellers for the first purchases.
- Decision: Item-to-item from 2 items; best-sellers below that.
- Why: Lift over best-sellers is only 1.27× for 1 to 3 items, 1.76× for 4 to 9 and 2.03× for 10+ (interaction p = 1.3e-7).
- Assumption checks / evidence: Best-sellers HR 14.3% for 1 to 3 items vs 18.1% for item-to-item.
- Impact if wrong / mitigation: Real new customers may be less predictable; monitor by history bucket.

## D-15-05: Popularity damping on discovery surfaces only

- Date: 2026-10-17
- Case: 15
- Context / question: Do we accept popularity bias?
- Options considered: none; damping at scoring time with exponent 0.3.
- Decision: Damp on home and discovery surfaces, not on product-page lists.
- Why: Damping lowers HR@10 from 19.7% to 14.3% but raises tail hits from 3.8% to 5.9%, coverage from 72% to 90% and lowers Gini from 0.95 to 0.84.
- Assumption checks / evidence: A first damping at neighbour-table level collapsed accuracy (HR 2.8%) because rare items dominate; scoring-time damping with a +10 support floor avoids that.
- Impact if wrong / mitigation: Pick the exponent in a live test; the offline numbers cannot value diversity.

## D-15-06: Add a sequence-aware list for accessories

- Date: 2026-10-17
- Case: 15
- Context / question: How do we serve "goes with this" items?
- Options considered: item-to-item only; co-purchase within 7 days.
- Decision: Separate sequence-aware list for accessory placements.
- Why: Hit rate on accessory-pair purchases 70% vs 27% (item-to-item) and 1% (best-sellers).
- Assumption checks / evidence: Only 112 such test purchases; the percentages are uncertain.
- Impact if wrong / mitigation: Confirm on a larger real sample.

## D-15-07: Offline vs online — use the twin to check, A/B to confirm

- Date: 2026-10-17
- Case: 15
- Context / question: Can offline accuracy replace an A/B test?
- Options considered: offline only; twin expected CTR; live test.
- Decision: Treat offline ranks as screening only.
- Why: Spearman +0.89 between offline and twin online ranks; user-based and sequence-aware swap places.
- Assumption checks / evidence: Twin CTR (best-sellers 13.4%, item-to-item 25.3%) is assumed.
- Impact if wrong / mitigation: Run a live A/B with ≈ 1,500 customers per arm for a 10% relative lift.

## D-15-08: Business case and scaling claim

- Date: 2026-10-17
- Case: 15
- Context / question: What is it worth, and does it scale as documented?
- Options considered: point estimate with bootstrap CI; log-log timing fit.
- Decision: ≈ ₹73 crore a year over best-sellers (CI 72 to 75) under assumed click rates; scaling reported as measured.
- Why: Similarity step grows ~N^1.5 in items and ≤ linear in customers, so Amazon's O(NM) claim is not confirmed at this size.
- Assumption checks / evidence: 1 crore impressions a day, 2% conversion, ₹700 order, 12% margin.
- Impact if wrong / mitigation: Treat the rupee figure as an order of magnitude; rely on the method ranking.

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

---

# Case Study 2 — Food prep time and rider dispatch (Zomato and Swiggy) · `cs02_prep_time_dispatch.ipynb`

## D-02-01: Data source — synthetic orders with a hidden food-ready time

- Date: 2026-12-25
- Case: 2
- Context / question: True food-ready times are never observed and company data is not public.
- Options considered: public delivery datasets (no ready time); synthetic orders with hidden truth.
- Decision: About 150,000 synthetic orders from 250 restaurants over 60 days.
- Why: Label bias can only be measured against a truth.
- Assumption checks / evidence: 800 duplicates and 628 impossible labels removed; 149,373 clean orders.
- Impact if wrong / mitigation: On real data use the share of presses at pick-up to judge label quality.

## D-02-03: Train on the ready-button label and score against truth

- Date: 2026-12-25
- Case: 2
- Context / question: Which label should the model learn?
- Options considered: pick-up time; ready button; button where pressed else pick-up.
- Decision: Button label for accuracy, with monitoring of selection bias.
- Why: Error against truth 2.70 minutes against 3.09 for pick-up.
- Assumption checks / evidence: Button pressed on 51.6%, less in busy kitchens (odds ratio 0.847).
- Impact if wrong / mitigation: It did not lower dispatch cost here (₹0.13 an order worse).

## D-02-05: Dispatch on a low quantile (asymmetric cost)

- Date: 2026-12-25
- Case: 2
- Context / question: Rider waiting ₹3 a minute, food waiting ₹8 a minute (assumed). Which prediction should time the dispatch?
- Options considered: at once; mean; tuned quantile.
- Decision: Tuned quantile near 0.15 to 0.2 (theory 3/11 = 0.27).
- Why: Cost ₹19.5 against ₹21.4 on the mean and ₹28.8 at once.
- Assumption checks / evidence: Quantile chosen on validation days, reported on test days.
- Impact if wrong / mitigation: Cost rates move the quantile; re-derive from real payouts.

## D-02-07: Value against dispatch-at-once, with a realisation factor

- Date: 2026-12-25
- Case: 2
- Context / question: What is it worth?
- Options considered: saving against at once; against just-in-time on the mean.
- Decision: 5 lakh orders a day, 40/70/100% realisation, and state both comparisons.
- Why: Dispatch-at-once is a weak baseline.
- Assumption checks / evidence: ₹119 crore base (₹66 to ₹174); about ₹25 crore against just-in-time on the mean.
- Impact if wrong / mitigation: Switchback test before claiming it.

---

# Case Study 3 — Dark-store demand planning, newsvendor and picking batching (Swiggy Instamart) · `cs03_dark_store_inventory.ipynb`

## D-03-01: Data source — synthetic pod logs with a replayable inventory twin

- Date: 2026-10-20
- Case: 3
- Context / question: We need pod inventory, wastage by shelf life and hourly sales, plus a known truth so any ordering policy can be replayed.
- Options considered: public retail sets (M5, Instacart, Favorita; no hourly stock state, no wastage, not Indian quick commerce); synthetic logs.
- Decision: 48 pods x 120 SKUs x 84 days with hidden hourly demand, FIFO ageing, vendor short-shipments, plus a synthetic picking order log.
- Why: EA/EW validity and ordering rules can only be scored against a known truth.
- Assumption checks / evidence: 483,600 clean pod-SKU-days; availability 86.4%, wastage 7.8% of units; true demand 1.93x sales when availability was below 75%.
- Impact if wrong / mitigation: Gains depend on assumed noise and costs; re-estimate on real pod logs.

## D-03-02: Judge forecast models by simulated availability and wastage, not wMAPE alone

- Date: 2026-10-20
- Case: 3
- Context / question: Does wMAPE on sales pick the model that is best for the business?
- Options considered: wMAPE on all rows; wMAPE on high-availability rows; EA/EW.
- Decision: Use EA/EW as the screen and a pod experiment as the decision.
- Why: wMAPE on all rows favours M1 (0.2385 vs 0.2406) but on availability >= 90% rows favours M2 (0.2694 vs 0.2725); both under-forecast true demand by 24% to 25%.
- Assumption checks / evidence: Hourly EA lift -0.37 pp (CI -0.42 to -0.32) vs true -0.39 pp; simple EA -0.49 pp.
- Impact if wrong / mitigation: EA is a one-day estimate with no carry-over; use the full replay where a simulator exists.

## D-03-03: Newsvendor order rule by category

- Date: 2026-10-20
- Case: 3
- Context / question: Fixed buffer or service-level (quantile) ordering?
- Options considered: fixed buffer m; negative-binomial newsvendor at quantile q; tuned on even pods, tested on odd pods.
- Decision: Newsvendor for dairy and non-perishables; keep the fixed buffer for fresh produce and bakery.
- Why: Gains on held-out pods: dairy +₹204, packaged +₹616, snacks +₹197, home care +₹1,334 per category-pod-day (Holm p < 0.001); produce -₹68 (p = 0.001); bakery -₹15 (p = 0.12).
- Assumption checks / evidence: Non-perishables chose grid edges (q 0.995, m 1.8); fitted dispersion was too high (17 to 50 vs true 5 to 12).
- Impact if wrong / mitigation: Widen the grid and fit dispersion censoring-aware.

## D-03-04: Do not use the textbook critical ratio for 2 to 3 day items

- Date: 2026-10-20
- Case: 3
- Context / question: Is q = CR the right service level?
- Options considered: q = CR; empirical profit-maximising q on the replay.
- Decision: Choose the quantile for multi-day items by replay or experiment.
- Why: CR is 0.45 for dairy and 0.49 for produce but best q was 0.995 and 0.98, because leftovers carry over.
- Assumption checks / evidence: Goodwill cost of a lost sale (50% of price) is our assumption.
- Impact if wrong / mitigation: The optimum moves with the assumed lost-sale cost; test it.

## D-03-05: Quantile GBM at the critical ratio as the planning model

- Date: 2026-10-20
- Case: 3
- Context / question: Which rule to roll out?
- Options considered: legacy buffer x M2; negative-binomial newsvendor; quantile GBM at CR.
- Decision: Quantile GBM per category, with produce and dairy levels set by replay rather than the clipped CR.
- Why: Profit ₹5,252 vs ₹1,715 per pod-day (+₹3,537, CI ₹3,369 to ₹3,685); availability 89.7% vs 83.7%; wastage 3.3% vs 4.7%; beat the newsvendor by ₹1,289.
- Assumption checks / evidence: Produce and dairy quantile was clipped at 0.5.
- Impact if wrong / mitigation: Part of the gap is a weak legacy rule; confirm in a live test.

## D-03-06: Pod experiment design and size

- Date: 2026-10-20
- Case: 3
- Context / question: How many pods does a store experiment need?
- Options considered: 24 v 24 raw; ANCOVA on pre-period availability; cluster randomisation.
- Decision: Randomise pods, adjust for pre-period availability; at least 8 pods per arm for 1 pp (21 raw, 19 if by cluster).
- Why: Pod SD 1.13 pp falls to 0.69 pp after adjustment; ICC 0.29, design effect 2.47; 24 v 24 detects only 0.56 pp.
- Assumption checks / evidence: In the 24 v 24 run, leak-free hourly EA -0.12 pp (CI -0.87 to +0.66) vs actual -0.50 pp (CI -0.90 to -0.10); leaky -0.52 pp was closer, so leakage was not shown.
- Impact if wrong / mitigation: Real pod variance may differ; measure it from pre-period data.

## D-03-07: Batching up to 2 orders only as a surge valve

- Date: 2026-10-20
- Case: 3
- Context / question: When does batching help?
- Options considered: no batching; similarity thresholds 0.2, 0.4, 0.6; 4 to 7 pickers.
- Decision: Batch only when pickers are scarce (similarity 0.2 to 0.4); do not count on it to remove a picker.
- Why: At 4 pickers order-to-ready fell 17.6 s (CI 9.6 to 25.5) from 243.7 s with +0.47 errors per pod-day; at 5 about zero; at 6 to 7 worse by 0.4 to 1.2 s.
- Assumption checks / evidence: Time-to-pack model R² 0.737 recovers 10.2 s per item and 24.2 s per zone; the gain-vs-staffing slope was not significant (p = 0.23).
- Impact if wrong / mitigation: Picking parameters are assumed; Swiggy gives only qualitative results.

## D-03-08: ₹ business case with a realisation haircut

- Date: 2026-10-20
- Case: 3
- Context / question: What is the annual value?
- Options considered: apply the simulated gain directly; apply a haircut.
- Decision: Base ₹98 crore a year (worst ₹21, best ₹215); picking ₹0.
- Why: Simulated gain is 4.49% of sales, too large to bank; 400 pods, ₹6 lakh sales per pod-day and a 25% survival share (15% to 35%) are assumptions.
- Assumption checks / evidence: No picker saving because batching at 4 pickers (226 s) does not reach the unbatched time at 5 (193 s).
- Impact if wrong / mitigation: Value scales with the assumed haircut, pod count and pod sales.

---

# Case Study 8 — Price elasticity and discount efficacy (Flipkart, outside academic analysis; weak evidence) · `cs08_price_elasticity_discounts.ipynb`

## D-08-01: Data source — synthetic SKU-week panel with hidden elasticity

- Date: 2026-10-19
- Case: 8
- Context / question: No public Indian marketplace data has prices and units; the only public source (arXiv 2005.04612) is an outside study of public Flipkart prices without sales. We need a hidden truth to check estimators.
- Options considered: public price scrapes (no units); synthetic panel with hidden elasticity, endogenous pricing, post-promotion dips, MRP inflation and a randomised price test.
- Decision: 600 SKUs in 8 categories over 52 weeks (31,800 rows before cleaning), true category elasticity means −1.4 to −2.6, 120 SKUs in a 8-week ±10% price experiment.
- Why: Every estimator can be scored against the truth. Evidence is weak: this is an interview-standard solution on simulated data, not a reproduction of any company system.
- Assumption checks / evidence: 600 duplicates, 481 missing prices, 94 paise errors and 968 stock-outs found and handled; modelling frame 28,623 rows.
- Impact if wrong / mitigation: All elasticities, dips and rupee figures are assumptions; the method ranking (naive biased, IV and experiment sound) is the transferable result.

## D-08-02: Estimating elasticity — instrument plus experiment, not naive or control-only regressions

- Date: 2026-10-19
- Case: 8
- Context / question: Which estimator can be trusted when sellers set prices in response to demand?
- Options considered: pooled OLS; SKU fixed effects; fixed effects with sale flag, competitor price and week effects; IV with the supplier-cost index; randomised test.
- Decision: Use IV (supplier cost shocks) for breadth and a randomised price test for validation.
- Why: Pooled OLS gave −0.24 and controls-only fixed effects −1.51, against a true −1.97; IV gave −1.94 (CI −2.05 to −1.83, first-stage F = 5,658) and the experiment −2.00 (CI −2.30 to −1.70). IV differs from fixed effects (Hausman-type z = −9.2).
- Assumption checks / evidence: Cost index uncorrelated with last week's residual (+0.003); exclusion cannot be tested with one instrument; SKU fixed effects alone (−1.99) are close, apparently by cancelling biases.
- Impact if wrong / mitigation: If the cost shock also moves quality or stock in real data, IV is biased; confirm with price experiments.

## D-08-03: Category elasticities drive the promotion policy

- Date: 2026-10-19
- Case: 8
- Context / question: Do all categories respond enough to price to justify discounts?
- Options considered: one pooled elasticity; category IV estimates with Holm-corrected tests against −1.
- Decision: Set policy by category using IV estimates and CIs.
- Why: All eight are elastic (−1.41 for mobiles to −2.74 for mobile accessories); H0 ε = −1 rejected in all after Holm (mobiles p = 0.024); all CIs cover the truth.
- Assumption checks / evidence: First-stage F 567 to 847 by category; CIs 0.5 to 0.7 wide, so neighbouring categories are not distinguishable.
- Impact if wrong / mitigation: Mobiles' CI upper end (−1.06) is near −1; treat mobiles as marginal and test directly.

## D-08-04: Judge promotions on three-week net units, not sale-week lift

- Date: 2026-10-19
- Case: 8
- Context / question: Does the sale-week lift survive the weeks after?
- Options considered: sale-week lift only; event study with two lags and a cluster bootstrap.
- Decision: Report net units over the promotion week and the next two weeks.
- Why: Estimated lift +64% then −16% and −8%; net +13.6% (CI +12.3% to +14.9%). Truth in the simulation is +18.0% net: the dip is right, the sale-week lift is understated.
- Assumption checks / evidence: Promotion flag (15% below trailing median) has precision 92.6% and recall 87.0% against the hidden truth.
- Impact if wrong / mitigation: The estimated dip is conservative; a real test with randomised promotions would measure it directly.

## D-08-05: Define a real sale against the SKU's own price history, not MRP

- Date: 2026-10-19
- Case: 8
- Context / question: Is a "% off MRP" badge an honest test of a significant discount?
- Options considered: badge (30% or more off MRP); 15% or more below the trailing 8-week median price.
- Decision: Use the trailing-median definition for audits and analysis; do not use the badge.
- Why: 32.6% of SKU-weeks carry the badge but 10.7% are real sales; badge precision 23.8%, recall 73.3%, kappa 0.236 (CI 0.209 to 0.268); every false badge is on an inflated-MRP SKU.
- Assumption checks / evidence: McNemar: 7,103 badge-only weeks vs 806 true-only weeks.
- Impact if wrong / mitigation: The paper's definition of significance is not documented, so this is our own definition; the 15% threshold is a choice.

## D-08-06: Classifier of significant discounts — report the majority baseline

- Date: 2026-10-19
- Case: 8
- Context / question: Can SVM-style classifiers call a discount significant, as the paper claims (accuracy 91.11%, authors' claim, not tested)?
- Options considered: logistic regression, SVM (RBF), gradient boosting; with and without the sale-week flag; 70/30 split by SKU.
- Decision: Treat accuracy near 90% as uninformative; use PR-AUC and balanced accuracy and always show the baseline.
- Why: Majority baseline is 89.4% accuracy. With the sale flag: 92.0% accuracy, PR-AUC 0.449 (prevalence 0.106), McNemar p = 2.6e-16. With product features and price only: 89.4%, F1 = 0.
- Assumption checks / evidence: Default settings, no tuning; SVM trained on 6,000 rows.
- Impact if wrong / mitigation: Real data may carry more signal in product features; re-run on scraped prices.

## D-08-07: Stop platform-funded promotions below break-even; move them to seller funding

- Date: 2026-10-19
- Case: 8
- Context / question: Do platform-funded discounts pay back?
- Options considered: keep all promotions; stop where the base three-week profit multiplier is below 1; seller funding.
- Decision: Fund a promotion only if its multiplier at the less elastic end of the CI is at least 1; otherwise seller-funded or none.
- Why: At 17% take rate and 10% platform funding every category is below 1 (0.91 to 0.99); break-even elasticity for a 20% promotion is −1.79 (0% funding), −2.88 (10%) and −4.76 (25%). Stopping is worth about ₹136 crore a year (₹106 to ₹160 crore) on an assumed ₹30,000 crore of GMV.
- Assumption checks / evidence: Take rate, funding share and GMV are assumptions; the event study understates the sale-week lift; acquisition and ad value are excluded.
- Impact if wrong / mitigation: Rupee figure may be too high; the category ranking is the more reliable result. Validate with seller-funded versus platform-funded tests.

## D-08-08: Size price experiments for a 0.3 half-width

- Date: 2026-10-19
- Case: 8
- Context / question: How large must a category price test be?
- Options considered: current design (120 SKUs, 8 weeks); larger tests for half-widths 0.5, 0.3, 0.2, 0.1.
- Decision: Plan about 90 SKUs for 8 weeks per category for a half-width of 0.3.
- Why: Current half-width is 0.30 and the minimum detectable elasticity is 0.43; half-width 0.2 needs about 203 SKUs and 0.1 about 809 SKUs.
- Assumption checks / evidence: Arms balanced on prior sales (ANOVA p = 0.48); cut and rise slopes (−2.17 vs −1.80) not different (p = 0.46).
- Impact if wrong / mitigation: Real demand noise is likely higher than the simulated residual sd of 0.31; re-size with real variance.

---

# Case Study 5 — Delivery promise date with breach control (Myntra) · `cs05_delivery_promise_date.ipynb`

## D-5-01: Data source — synthetic orders with hidden processing and shipping times

- Date: 2026-10-20
- Case: 5
- Context / question: We need orders with lanes, 3PL, backlogs and sale days, and a known process, to test breach control and coverage.
- Options considered: public logistics data (none Indian, none with sale days or lanes); synthetic orders.
- Decision: 60 days, 141,824 clean orders, 6 warehouses, 60 centres, three zones, two sale events.
- Why: The paper publishes only aggregate results; the structure (legs, pendency, 3PL, holidays, HRD) is documented, so we simulate it.
- Assumption checks / evidence: Median delivery 3 days (range 1 to 18); BAU mean 3.46 days, sale days 4.06; 22.1% of orders on sale days.
- Impact if wrong / mitigation: Sale-day effect and 3PL tails are assumed; recalibrate and re-run the segment tests on real data.

## D-5-02: Protocol — time split with an embargo, target 5% breach

- Date: 2026-10-20
- Case: 5
- Context / question: How do we evaluate a promise rule without leaking outcomes that are not yet known?
- Options considered: random split; train, calibrate, embargo (outcomes maturing), then test.
- Decision: Train days 0-34, calibrate 35-39, embargo 40-44, test 45-59 (includes a sale event).
- Why: Delivery takes days, so recent orders have no outcome yet.
- Assumption checks / evidence: 80,667 train, 9,816 calibration, 41,222 test orders.
- Impact if wrong / mitigation: A single static fit is harsher than daily retraining; retrain daily in production.

## D-5-03: Quantile regression over mean-plus-buffer or asymmetric loss as the base model

- Date: 2026-10-20
- Case: 5
- Context / question: Which model family should produce the safe date?
- Options considered: rule-based table; mean + 1 day; expectile (asymmetric) loss; quantile regression at 0.95.
- Decision: Gradient-boosted quantile regression at 0.95.
- Why: Lowest pinball loss (0.149 vs 0.158, 0.177 and 0.195); 0.75 points fewer breaches than the table (Holm p below 1e-4); expectile lands on an unplanned 2.3% breach.
- Assumption checks / evidence: At 5% breach a tuned mean + buffer reaches 84.0% accuracy vs 81.1% for quantile regression, so the frontier gain is not established. Quantile predictions cross for 11 to 12% of orders.
- Impact if wrong / mitigation: If the buffer rule is as good, prefer it for simplicity; compare in a live test.

## D-5-04: Conformal offset on normal days

- Date: 2026-10-20
- Case: 5
- Context / question: Plain quantile regression breaches only 1.3% against a 5% target; how do we use the slack?
- Options considered: plain quantile regression; split-conformal; Mondrian by zone; 3-day feedback; 10-day rolling conformal.
- Decision: Split-conformal offset on the rounded score scale.
- Why: BAU breach 4.9% (CI 3.8% to 5.9%), accuracy 73.7% vs 37.4%, mean promise 4.28 vs 5.29 days; the finite-sample coverage law was verified (mean 95.0% to 95.1%, KS p 0.25 to 0.49).
- Assumption checks / evidence: Mondrian zone is no better (4.9%, zone differences still significant, Holm p 0.002); orders after 16:00 breach 6.0%.
- Impact if wrong / mitigation: Valid only if calibration and future days are exchangeable; monitor by zone and cut-off.

## D-5-05: No conformal offset on sale and post-sale days

- Date: 2026-10-20
- Case: 5
- Context / question: Does the calibration transfer to sale days?
- Options considered: same offset; zone offsets; rolling offsets; plain quantile regression on sale days.
- Decision: Hybrid: offset on normal days, plain quantile regression on sale and post-sale days.
- Why: The offset breaches 9.6% on sale days and 11.8% after (coverage 90.4% and 88.2%; KS p below 1e-20); the hybrid gives 4.6% and 4.3%, against 6.8% and 6.4% for the table.
- Assumption checks / evidence: The hybrid was chosen after seeing this sale event, on the same test days.
- Impact if wrong / mitigation: Confirm on the next sale; consider a sale-specific calibration from a proxy event.

## D-5-06: Reject short-window feedback breach control

- Date: 2026-10-20
- Case: 5
- Context / question: Can recent errors correct the model, as the paper's third route does?
- Options considered: 3-day feedback; 10-day rolling conformal.
- Decision: Do not use windows shorter than the delivery time.
- Why: Only 6.6% of the last 3 days (62.8% of 10 days) is delivered, and those are fast orders; the 3-day rule breaches 34% on BAU days; the 10-day rule 6.9% (sale 10.7%).
- Assumption checks / evidence: Mean 3-day offset -1.91 days against -1.01 for the calibration offset.
- Impact if wrong / mitigation: A censoring-aware correction might work; not tested here.

## D-5-07: Certify breach by zone, not by lane

- Date: 2026-10-20
- Case: 5
- Context / question: At what level can we verify the 5% limit?
- Options considered: lane level; zone and courier level.
- Decision: Monitor and certify by zone, courier and cut-off timing.
- Why: ±1 point needs 1,825 orders (4,034 with daily clustering); no lane reaches that in a week (median 14 orders), and zones have 2,500 to 8,700.
- Assumption checks / evidence: Design effect 2.2 from about 2,000 orders a day.
- Impact if wrong / mitigation: Lanes can drift unseen; borrow strength through the model and use longer windows for large lanes.

## D-5-08: Business case and the 5% limit

- Date: 2026-10-20
- Case: 5
- Context / question: What is a tighter promise worth, and is 5% the right limit?
- Options considered: plain quantile regression; split-conformal; Mondrian; rolling; mean + 1 day.
- Decision: Treat ₹15.8 crore (split-conformal) and ₹19.3 crore (quantile regression) a year as base-case orders of magnitude; revisit the breach limit.
- Why: Split-conformal ranges from ₹-1.4 crore (worst) to ₹42.3 crore (best); quantile regression ₹7.4 to ₹35.7 crore; the newsvendor τ* is 0.97 in the base case.
- Assumption checks / evidence: 2 lakh orders a day, ₹1,300 order, 22% margin; 1% conversion per promised day; breach costs ₹94 (6% churn × ₹900 + ₹40).
- Impact if wrong / mitigation: Elasticities are assumptions; measure them in an A/B test of the promise rule.

---

# Case Study 11 — Forecasting demand for new fashion styles (Myntra) · `cs11_new_item_demand_forecasting.ipynb`

## D-11-01: Data source — synthetic style-week sales with hidden demand and quality

- Date: 2026-10-20
- Case: 11
- Context / question: Myntra's style-level sales are confidential, and we need a known truth to check drivers and buying plans.
- Options considered: public fashion datasets (no style-week sales with plan data); synthetic data.
- Decision: 9,000 styles, five article types, 104 launch weeks, 4 to 26 weeks of life, hidden quality and expected-demand columns.
- Why: A hidden truth lets us test the driver analysis and give an oracle benchmark.
- Assumption checks / evidence: 103,017 clean style-weeks; zero-sales weeks 8.5%; top 10% of styles make 40% of units.
- Impact if wrong / mitigation: Effect sizes are our assumptions; re-measure on real data.

## D-11-02: Validation — split by launch date, never random

- Date: 2026-10-20
- Case: 11
- Context / question: How do we score a cold-start forecast honestly?
- Options considered: random split of style-weeks; random split of styles; launch-date split (documented in the paper).
- Decision: Train on launches in weeks 0 to 51, validate 52 to 77, test 78 to 103; choose the champion on validation only.
- Why: Random splits were 0.049 (style-weeks) and 0.026 (styles) too optimistic in wMAPE (CIs 0.036 to 0.062 and 0.011 to 0.039).
- Assumption checks / evidence: Colour shares drift by up to 6.9 points between half-years.
- Impact if wrong / mitigation: A real trend break is larger than our drift; monitor bias and coverage.

## D-11-03: Model and loss — gradient boosting on log units

- Date: 2026-10-20
- Case: 11
- Context / question: Which model and loss should forecast new styles?
- Options considered: naive and article-type averages, Poisson linear, random forest, boosting with raw MSE, Poisson and log MSE, small MLP.
- Decision: Boosting with MSE on log units for ranking and allocation.
- Why: Test wMAPE 0.596 (CI 0.586 to 0.607) vs 0.870 naive; beats every rival (Holm p = 0.007), the nearest by only 0.013 (Poisson boosting).
- Assumption checks / evidence: No tuning; paper's LSTM and embeddings not run.
- Impact if wrong / mitigation: Loss choice is a small effect; the Poisson model is the fallback.

## D-11-04: Use the forecast for shares, rescale the totals

- Date: 2026-10-20
- Case: 11
- Context / question: Is the champion calibrated for buying volumes?
- Options considered: use as is; rescale by a calibration factor; switch to Poisson loss.
- Decision: Allocate by forecast share and set the total separately.
- Why: Calibration slope 1.03 (CI 0.99 to 1.07) but the total is 32% low; 80% interval covered 72.2% (77.9% after conformal).
- Assumption checks / evidence: Actual / forecast is 1.41 to 1.59 in every decile.
- Impact if wrong / mitigation: If the bias changes by cohort, recalibrate monthly.

## D-11-05: Aggregate forecasts to attribute combinations for budgets

- Date: 2026-10-20
- Case: 11
- Context / question: Does the forecast rank combinations for buying budgets?
- Options considered: style-level only; article type x colour x price band combinations.
- Decision: Report Pearson, Kendall Tau and top-quintile capture over 180 combinations.
- Why: r = 0.88, Tau = 0.71, capture 41.9% (best possible 44.9%, naive 36.3%).
- Assumption checks / evidence: Poisson linear is nearly as good (Tau 0.70, capture 42.3%).
- Impact if wrong / mitigation: A simple model may be enough at combination level; the oracle capture interval looked biased, so read intervals loosely.

## D-11-06: Do not read merchandising coefficients as causal

- Date: 2026-10-20
- Case: 11
- Context / question: Can buyers use the driver model to set visibility or discount?
- Options considered: naive Poisson; Poisson with the hidden quality term; experiments.
- Decision: Use drivers for explanation only; run experiments before changing placement.
- Why: Naive visibility coefficient 1.65 vs true 0.50; adjusted 0.46. Discount is recovered (0.023 vs 0.022).
- Assumption checks / evidence: Merchandising is the largest feature group (wMAPE +0.206 when shuffled).
- Impact if wrong / mitigation: Real quality is unobserved; use randomised placement tests.

## D-11-07: Buying simulation and ₹ assumptions

- Date: 2026-10-20
- Case: 11
- Context / question: What is the value of a forecast-guided buy?
- Options considered: equal split vs forecast-proportional vs oracle; liquidation at 25%, 35%, 45% of list.
- Decision: Unit cost 55% of list, full-price realisation 85%, base liquidation 35%; scale to 50,000 styles a year at 30%, 60%, 90% adoption.
- Why: Sell-through +16.1 points (CI 14.9 to 17.3); base ₹8,869 per style, about ₹27 crore a year (worst ₹9 crore, best ₹54 crore).
- Assumption checks / evidence: Captures 56% of the oracle gain.
- Impact if wrong / mitigation: The equal split is a weak baseline; compare to the buyer's actual plan in a live test.

## D-11-08: Pilot design and decision rule

- Date: 2026-10-20
- Case: 11
- Context / question: How do we confirm the gain on real data?
- Options considered: full rollout; brand-level holdout test.
- Decision: Pilot with a styles-level holdout; go if sell-through beats the buyer plan by at least 5% relative with the interval above zero.
- Why: 1,095 styles per arm detect 7% (537 for 10%, 2,145 for 5%) with 80% power.
- Assumption checks / evidence: One early week of sales cuts wMAPE from 0.609 to 0.538, so refresh after week 1.
- Impact if wrong / mitigation: Stop and retrain if coverage falls below 70% or error approaches the naive baseline.

---

# Summary table

| ID | Case | Decision | Why |
|---|---|---|---|
| D-0-01 | 0 | All outcome data synthetic, hidden truth columns | Logs confidential; known truth for validation |
| D-0-02 | 0 | Evidence levels; substitutions; Weak cases flagged | No invented "documented" facts |
| D-0-03 | 0 | Same method standards as fintech series | Comparability and honesty |
| D-1-01 | 1 | Synthetic sessions with legs and a randomised promise offset | Observational logs cannot give the cost of a promised minute |
| D-1-02 | 1 | Last mile dominates; legs negatively correlated | Wait vs first mile −0.47; last mile 54% of variance |
| D-1-03 | 1 | Direct boosting for the total; joint network for stages | MAE 4.63 vs legacy 9.52; independent legs 4.99 and biased |
| D-1-04 | 1 | Promise as a calibrated quantile | Coverage matches τ (all p > 0.14); rain untested |
| D-1-05 | 1 | Cost of a promised minute from the randomised arm | OR 0.960 per minute; placement 69.3 → 63.9% |
| D-1-06 | 1 | Ship τ = 0.7 with a service guardrail | +₹1.81 per session, 10.6% late vs 20.0% at τ = 0.5 |
| D-1-07 | 1 | Chain the stage ETA models | Early jumps −10%; pickup jump is real information |
| D-1-08 | 1 | Switchback validation | ~463 city-hour blocks per arm (≈ 24 days for both arms) for +1 pp |
| D-7-01 | 7 | Synthetic dark-store sales with hidden true demand | Only a simulation can score against true demand |
| D-7-02 | 7 | Legacy rule ratchets stock down | −0.8 pp of demand a week (p = 0.04), settles near 93% |
| D-7-03 | 7 | Availability scaling by default, profile scaling if estimable | Error 40.5% → 16.6% → 1.5% (upper bound) |
| D-7-04 | 7 | Evaluate against true demand, not sales | Rank correlation −0.50; raw-sales models under-forecast ~28% |
| D-7-05 | 7 | Group SKUs for substitution, not accuracy | wMAPE 0.448 SKU-level vs 0.454 group-level |
| D-7-06 | 7 | Class-specific newsvendor ratios | +₹28.2 per store-SKU-day; expiry 12.2% → 10.0% |
| D-7-07 | 7 | Scale to 1,000 stores × 200 SKUs with a haircut | ≈ ₹206 crore base, ₹97 crore pessimistic |
| D-15-01 | 15 | Synthetic purchases with hidden taste and popularity | Needed for a digital-twin online test |
| D-15-02 | 15 | Leave-last-out evaluation in time order | Avoids leaking the future |
| D-15-03 | 15 | Item-to-item filtering as the default | HR@10 19.7% vs 11.2% best-sellers |
| D-15-04 | 15 | Best-sellers fallback for first purchases | Lift 1.27× at 1 to 3 items vs 2.03× at 10+ |
| D-15-05 | 15 | Popularity damping on discovery surfaces only | HR 14.3%, tail hits 5.9%, coverage 90% |
| D-15-06 | 15 | Sequence-aware list for accessories | 70% vs 27% hit rate on accessory pairs (n = 112) |
| D-15-07 | 15 | Offline screens, A/B confirms | Spearman +0.89; middle ranks swap |
| D-15-08 | 15 | ≈ ₹73 crore a year; scaling ~N^1.5 in items | O(NM) not confirmed at this size |
| D-13-01 | 13 | Synthetic Hinglish queries with hidden translation | No public product-search Hinglish data |
| D-13-02 | 13 | Character-pattern language gate | Recall 99.9% vs 20.5% keywords; English queries untouched |
| D-13-03 | 13 | Human-label translator over two-stage | Exact match 92.0% vs 85.0%; API labels systematically wrong |
| D-13-07 | 13 | Value via search success with a haircut | ≈ ₹87 crore a year vs no translation |
| D-12-01 | 12 | Synthetic hierarchy with known shocks | No public Indian hierarchy with known dependence |
| D-12-02 | 12 | Coherent bottom-up or factor model, not top-down | sCRPS 0.0932 vs 0.0937 base (n.s.); top-down 0.1038 |
| D-12-07 | 12 | Value the quantile order rule | ≈ ₹0.35 crore a year here; reconciliation itself ≈ 0 |
| D-02-01 | 2 | Synthetic orders with hidden food-ready time | True time is never observed |
| D-02-03 | 2 | Ready-button label, scored against truth | MAE 2.70 vs 3.09 min |
| D-02-05 | 2 | Dispatch on a low quantile | ₹19.5 vs ₹28.8 an order at once |
| D-02-07 | 2 | Value with realisation factor | ≈ ₹119 crore a year; ≈ ₹25 crore vs mean-based just-in-time |
| D-03-01 | 3 | Synthetic pod logs with a replayable inventory twin | Needed to score ordering rules against a known truth |
| D-03-02 | 3 | Judge models by EA/EW, not wMAPE alone | wMAPE ranking flips on high-availability rows; hourly EA lift -0.37 pp vs true -0.39 pp |
| D-03-03 | 3 | Newsvendor for dairy and non-perishables; fixed buffer for produce | Dairy +₹204, home care +₹1,334; produce -₹68 |
| D-03-04 | 3 | Do not use textbook critical ratio for 2 to 3 day items | CR 0.45 for dairy, best q 0.995 |
| D-03-05 | 3 | Quantile GBM at critical ratio as planning model | ₹5,252 vs ₹1,715 per pod-day |
| D-03-06 | 3 | Pod experiment with pre-period adjustment | 8 pods per arm for 1 pp (21 raw); 24 v 24 detects 0.56 pp |
| D-03-07 | 3 | Batch up to 2 only as a surge valve | -17.6 s at 4 pickers; none at 5+ |
| D-03-08 | 3 | ≈ ₹98 crore a year after 25% haircut | Range ₹21 to ₹215 crore; picking ₹0 |
| D-08-01 | 8 | Synthetic SKU-week panel with hidden elasticity | No public prices with units; evidence weak |
| D-08-02 | 8 | IV plus randomised test for elasticity | Naive −0.24, controls −1.51, IV −1.94, experiment −2.00 (truth −1.97) |
| D-08-03 | 8 | Category elasticities set the policy | All elastic: −1.41 (mobiles) to −2.74 (accessories) |
| D-08-04 | 8 | Judge promotions on 3-week net units | +64% then −16%, −8%; net +13.6% (true +18.0%) |
| D-08-05 | 8 | Real sale = vs trailing median, not MRP badge | Badge precision 23.8%, kappa 0.24 |
| D-08-06 | 8 | Report the baseline for the classifier | Majority 89.4%; product-only models equal it |
| D-08-07 | 8 | Stop platform-funded promotions below break-even | ≈ ₹136 crore a year (₹106 to ₹160 crore) |
| D-08-08 | 8 | Size price tests for a 0.3 half-width | About 90 SKUs for 8 weeks per category |
| D-5-01 | 5 | Synthetic orders with hidden processing and shipping times | Public Indian delivery data unavailable; known process |
| D-5-02 | 5 | Time split with embargo; 5% breach target | Outcomes take days to mature |
| D-5-03 | 5 | Gradient-boosted quantile regression as base model | Pinball loss 0.149 vs 0.195 (table); frontier gain over mean + buffer not shown |
| D-5-04 | 5 | Split-conformal offset on normal days | BAU breach 4.9%, accuracy 73.7% vs 37.4% |
| D-5-05 | 5 | No offset on sale and post-sale days | Offset breaches 9.6% to 11.8%; hybrid 4.6% and 4.3% |
| D-5-06 | 5 | Reject short-window feedback control | 6.6% of 3-day window delivered; 34% breach |
| D-5-07 | 5 | Certify breach by zone, not lane | 1,825 orders needed; median 14 per lane per week |
| D-5-08 | 5 | ₹15.8 to ₹19.3 crore a year (base); revisit 5% limit | Worst case ₹-1.4 crore; τ* = 0.97 |
| D-11-01 | 11 | Synthetic style-week sales with hidden demand and quality | Confidential data; known truth for driver and buying checks |
| D-11-02 | 11 | Split by launch date, not random | Random splits 0.049 and 0.026 too optimistic in wMAPE |
| D-11-03 | 11 | Gradient boosting on log units | Test wMAPE 0.596 vs 0.870 naive |
| D-11-04 | 11 | Use forecast for shares, rescale totals | Total 32% low; slope 1.03; interval coverage 72.2% |
| D-11-05 | 11 | Aggregate to attribute combinations for budgets | Tau 0.71, top-20% capture 41.9% vs 36.3% naive |
| D-11-06 | 11 | Drivers are explanatory, not causal | Visibility 1.65 naive vs 0.50 true |
| D-11-07 | 11 | Buying simulation and ₹ assumptions | +16.1 pp sell-through; about ₹27 crore a year base |
| D-11-08 | 11 | Pilot with a holdout and decision rule | 1,095 styles per arm for a 7% gain |
