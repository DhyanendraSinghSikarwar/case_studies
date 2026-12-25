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
- Impact if wrong / mitigation: Run a live A/B with about 6,000 customers per arm, sized for the 5% ship threshold (about 1,500 would detect only a 10% lift).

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

# Case Study 14 — ShopLook visual similar-item recommendations (Myntra) · `cs14_visual_similarity_recommendations.ipynb`

## D-14-01: Data source — simulated image embeddings with a hidden visual identity

- Date: 2026-10-20
- Case: 14
- Context / question: Myntra's images and labels are not public and the brief forbids real images and deep nets; we still need relevance truth and an online twin.
- Options considered: Street2Shop (real images, US-centric, no similarity truth); simulated embeddings with a hidden 14-dimension identity.
- Decision: 6,000 items (plus 60 near-duplicates), 10 types in the 5 documented groups, 2,500 outfits, frozen 64-dim embeddings with nuisance and domain shift.
- Why: Relevance, exact-item recall and a digital-twin A/B can all be defined.
- Assumption checks / evidence: Model-photo cosine to the catalogue photo 0.59, street 0.48; 90 failed embeddings, 59 of 60 duplicates caught.
- Impact if wrong / mitigation: Gaps depend on the nuisance we simulated; re-measure on real images. Public method detail is thin; this is not a reproduction.

## D-14-02: Evaluation protocol — per-type retrieval, self excluded, strict and lenient relevance

- Date: 2026-10-20
- Case: 14
- Context / question: How do we score similar-item retrieval fairly?
- Options considered: strict label match only; lenient only; both plus exact-item recall.
- Decision: Retrieve inside the detected article type, exclude the worn item, report NDCG@5, strict and lenient P@K and exact-item recall; outfit-cluster bootstrap CIs.
- Why: Garments in one outfit share a photo; the paper's P@K and expert review disagree.
- Assumption checks / evidence: Intra-outfit correlation 0.016, design effect 1.02; 6,166 detected garments scored.
- Impact if wrong / mitigation: The lenient rule is ours; confirm with real human judgements.

## D-14-03: Use a supervised (triplet-trained) embedding, not a frozen one

- Date: 2026-10-20
- Case: 14
- Context / question: Which embedding powers retrieval?
- Options considered: best-sellers, colour histogram, frozen Euclidean, frozen cosine, PCA-whitened, triplet-trained linear projection.
- Decision: Triplet-trained embedding (fixed settings, 24 dims).
- Why: NDCG@5 0.563 (CI 0.556 to 0.570) vs 0.351 frozen cosine; exact-item recall@5 86.7% vs 25.2%; Holm p < 0.0001 against all but the colour histogram on hit-once.
- Assumption checks / evidence: PCA-whitening hurt (0.269); dimension check 0.519/0.541/0.563/0.537 for 8/16/24/48.
- Impact if wrong / mitigation: A linear stand-in for a ResNet50 network; real gaps may differ.

## D-14-04: Keep funding active learning, aimed at skirts and bags

- Date: 2026-10-20
- Case: 14
- Context / question: Where does the detector limit the product?
- Options considered: accept the detector; active-learning loop on weak groups; crop-quality gate.
- Decision: Continue active learning, prioritise skirts and bags, add a crop-quality check.
- Why: End-to-end success rose in every group (Holm p < 0.0001): skirts 51.0% to 68.5%, bags 67.0% to 75.3%; full-outfit coverage 49.2% to 59.6%; badly cut crops 90.3% relevant vs 99.0%.
- Assumption checks / evidence: Documented group APs used as detection probabilities (AP is not recall).
- Impact if wrong / mitigation: Funnel is directional; measure real recall per type.

## D-14-05: Report strict and human-judged relevance together

- Date: 2026-10-20
- Case: 14
- Context / question: Why is P@K low when experts say results look right?
- Options considered: strict label match; lenient; simulated expert review.
- Decision: Use strict P@K for regression tests and a human-judged share for go/no-go.
- Why: Trained embedding strict P@3 45.3% vs lenient 79.9% (gap 34.6 points, CI 33.8 to 35.4); simulated review 77.4% (CI 73.5% to 80.8%, kappa 0.70).
- Assumption checks / evidence: The documented 477/500 (95.4%) is above our CI; we do not match it.
- Impact if wrong / mitigation: Our expert rule and 5% annotator error are assumptions.

## D-14-06: Offline rank screens; the A/B decides

- Date: 2026-10-20
- Case: 14
- Context / question: Can offline metrics replace an online test?
- Options considered: offline only; digital-twin check; live A/B.
- Decision: Treat offline rank as a screen only.
- Why: Spearman between NDCG@5 and twin click-through is +0.09 (p = 0.87); the colour histogram is second offline but near last online; best-sellers beat frozen embeddings on clicks (5.6% vs 4.3%).
- Assumption checks / evidence: Trained embedding best on both (CTR 6.28%, add-to-cart 1.43%); the twin's click model is assumed.
- Impact if wrong / mitigation: The documented +25% CTR and +4% add-to-cart have no known control; our lifts do not test them.

## D-14-07: A/B design — clicks first, add-to-cart as a long readout

- Date: 2026-10-20
- Case: 14
- Context / question: How big must the test be?
- Options considered: click-through primary; add-to-cart primary.
- Decision: Primary metric click-through (about 1,735 users per arm for +25%); add-to-cart pooled or long.
- Why: A +4% add-to-cart lift needs about 4.7 lakh users per arm; with 5 lakh carousels per arm the minimum detectable lift is 2.4% (clicks) and 6.8% (add-to-cart).
- Assumption checks / evidence: Twin control rates 5.58% and 0.77%; 3 carousels per user, ICC 0.05 (assumed).
- Impact if wrong / mitigation: Re-size with real control rates.

## D-14-08: Business case — about ₹98 crore a year, with a wide range

- Date: 2026-10-20
- Case: 14
- Context / question: What is it worth?
- Options considered: twin lift with 50% incrementality; best and worst cases.
- Decision: Base ₹98 crore a year gross over best-sellers (best ₹141 crore, worst ₹27 crore) against an assumed ₹3 crore cost; active learning alone about ₹7 crore.
- Why: 60 lakh views a day, 2.88 garments per image, 30% cart-to-order, ₹1,150 order, 16% margin (all assumed); worst halves the lift and uses the pre-active-learning detector.
- Assumption checks / evidence: Positive in all scenarios; brute-force search about 15 to 17 ms per query at 2 lakh items, so approximate nearest-neighbour search is needed at scale.
- Impact if wrong / mitigation: Treat the figure as an order of magnitude; rely on the method ranking.

---

# Case Study 16 — Dish Search and Query Understanding (Swiggy) · `cs16_dish_search_ranking.ipynb`

## D-16-01: Data source — synthetic sessions with hidden graded relevance and click model

- Date: 2026-10-20
- Case: 16
- Context / question: We need search logs with misspellings, availability gaps, relevance labels and a click model to compare retrieval and ranking methods.
- Options considered: public query logs (AOL, MS MARCO, Amazon ESCI; none Indian, no transliteration noise, no known click model); synthetic data.
- Decision: 48,000 sessions, 120 dish families, 1,200 menu names, 19,600 listings in 5 areas, 33% misspelled dish-like queries, hidden relevance 0 to 3.
- Why: Editorial NDCG, click replay and an online twin can only be compared when the truth is known.
- Assumption checks / evidence: Production returns nothing for 9.9% of sessions; 4.2% of clean vs 20.8% of misspelled dish queries.
- Impact if wrong / mitigation: Noise model, availability and click model are assumed; rebuild the test set from real logs with human labels.

## D-16-02: Evaluation — time split, graded NDCG@10 plus MRR and P@1

- Date: 2026-10-20
- Case: 16
- Context / question: Which metrics and split give a trustworthy comparison?
- Options considered: random split; time split; binary vs graded relevance.
- Decision: Train days 0 to 34, test days 53 to 59 (5,548 sessions); NDCG@10 with gain 2^rel − 1 as primary; MRR and P@1 on answerable sessions.
- Why: A later week mirrors Swiggy's validation; graded NDCG values close alternatives for unavailable dishes.
- Assumption checks / evidence: MRR and P@1 rank the classifier below fuzzy matching (0.788 vs 0.840 MRR) while NDCG ranks it above (0.878 vs 0.776).
- Impact if wrong / mitigation: Choose the metric to match the product question; report several.

## D-16-03: Replace word matching with character n-grams plus a learned query classifier

- Date: 2026-10-20
- Case: 16
- Context / question: How do we handle non-standard spellings?
- Options considered: exact match; ES-style fuzzy match; trigram cosine; query classifier; blend; LTR.
- Decision: Blend of fuzzy, trigram and classifier scores as the retrieval layer.
- Why: NDCG@10 0.893 vs 0.776 (fuzzy) and 0.673 (exact); zero-result 0% vs 10.8%; misspelled queries 0.914 vs 0.698.
- Assumption checks / evidence: Difference-in-differences +0.195 for the classifier (CI 0.168 to 0.222); Davies-Bouldin 0.36 vs 0.89 for trigram vs word embeddings.
- Impact if wrong / mitigation: The spelling dictionary used a subset of the true rules; refresh it from real logs.

## D-16-04: Add a click-trained ranker behind an A/B test

- Date: 2026-10-20
- Case: 16
- Context / question: Is learning to rank worth the complexity?
- Options considered: blend only; LTR on clicks; LTR with IPW; LTR on production logs only.
- Decision: Test LTR on clicks (13 features, gradient boosting) against the blend.
- Why: NDCG@10 0.900 vs 0.893 (+0.007, CI 0.003 to 0.011); NDCG@1 0.914 vs 0.898; effect size small (d_z 0.04).
- Assumption checks / evidence: IPW 0.896 and production-logs-only 0.896: close, since the trial arm covers the blind spots here.
- Impact if wrong / mitigation: A small gain needs a large test (about 35,000 sessions for 0.005 NDCG).

## D-16-05: Keep an exploration arm and de-bias clicks

- Date: 2026-10-20
- Case: 16
- Context / question: Can clicks from the old system train the next one?
- Options considered: production logs only; IPW; a trial arm of 10% traffic.
- Decision: Keep 10% of traffic on an alternative retriever and weight clicks by position propensity when the arms are small.
- Why: Odds of a click at position 10 are 0.14 of position 1 for the same relevance; 88.2% of shown exact-dish listings are not clicked.
- Assumption checks / evidence: Production-only training lost 0.004 NDCG here; the loss would be larger with weaker retrieval.
- Impact if wrong / mitigation: Propensities are known only in simulation; estimate by randomised swaps in real data.

## D-16-06: Do not use click replay as a decision metric

- Date: 2026-10-20
- Case: 16
- Context / question: Can logged orders judge new rankers offline?
- Options considered: editorial NDCG; click replay; online twin.
- Decision: Use editorial NDCG as the offline gate and a live A/B as the final test.
- Why: Replay Spearman with editorial NDCG -0.31 and with the twin -0.52; editorial vs twin +0.95 (p = 0.0003).
- Assumption checks / evidence: Replay ranks fuzzy lexical (the logging system) first and the classifier last.
- Impact if wrong / mitigation: With 8 methods the replay correlations are not significant; the direction is the warning.

## D-16-07: Show alternatives for unavailable dishes

- Date: 2026-10-20
- Case: 16
- Context / question: What should the customer see when the dish is not nearby?
- Options considered: empty page; fuzzy results; family and cluster alternatives.
- Decision: Show same-family and same-cluster alternatives, labelled.
- Why: For 1,026 test sessions with no exact dish, NDCG@10 is 0.505 (fuzzy) vs 0.975 (classifier); 98.4% of its top 10 in the intended category.
- Assumption checks / evidence: 21% of dish-like sessions have no exact dish locally in our simulation.
- Impact if wrong / mitigation: Availability rates are assumed; monitor orders per search on these sessions.

## D-16-08: Business case and test size

- Date: 2026-10-20
- Case: 16
- Context / question: What is it worth and how big must the test be?
- Options considered: report the twin lift only; scenario table with pass-through.
- Decision: Base case about ₹55 crore a year for the ranker (₹25 to ₹88 crore) and about ₹20 crore for the blend, after ₹4 crore costs; live test needs 17,851 sessions per arm for a +2% click lift.
- Why: Twin lift 27.1% (CI 26.1% to 28.1%) with 25 lakh sessions a day, 20% conversion, ₹30 per order, 40% pass-through.
- Assumption checks / evidence: No online lift is published by Swiggy; the twin rewards rating and distance as well as relevance.
- Impact if wrong / mitigation: Use the ordering of methods, not the rupee figure; measure orders per search live.

---

# Case Study 17 — Unified Ranking of Sponsored and Organic Products (Flipkart) · `cs17_ads_ranking_ctr_cvr.ipynb`

## D-17-01: Data source — synthetic impressions with a hidden click model and an exploration bucket

- Date: 2026-10-19
- Case: 17
- Context / question: We need impressions for ads and organic items, plus a known truth, so that a new ranking policy can be compared with pinned slots on the same candidates.
- Options considered: public CTR sets (Criteo, Avazu, KDD Cup, Taobao; none Indian, none with an organic/sponsored mix or counterfactual candidates); synthetic data.
- Decision: 80,000 requests over 14 days, 12 organic and 4 sponsored candidates each, legacy logging with ads pinned at slots 2 and 5, a 20% random-slotting exploration bucket (our assumption) and a hidden true click and order model.
- Why: Without the exploration bucket, slot and sponsorship are confounded (ads are 85% of impressions in slots 2 and 5, 5% elsewhere).
- Assumption checks / evidence: Exploration CTR slot 1 vs 8 is 4.72% vs 0.81%; exploration CTR organic 2.40%, ads 1.60%; CVR given click 9.3% vs 5.5%.
- Impact if wrong / mitigation: Lifts depend on assumed base rates and position bias; they show the method works in such a world, not Flipkart's lift.

## D-17-02: One model with the isAds flag and crosses, scored at slot 1

- Date: 2026-10-19
- Case: 17
- Context / question: Do we need the flag and crosses, or is an organic-features model enough?
- Options considered: M0 no flag; M1 flag and bid; M2 flag with crosses; M3 separate models; M4 gradient boosting.
- Decision: M2 (the documented design on our 7 base features), trained with the slot as a feature and scored at slot 1.
- Why: Ad AUC 0.7215 vs 0.7153 for M1, ad log loss lower by 0.0008 (Holm p = 0.04), Request AUC +0.0055 (CI 0.0004 to 0.0110); boosting is no better (AUC 0.7972).
- Assumption checks / evidence: Overall AUC gain is only 0.0015; bootstrap uses 100 resamples so the p-value floor is 0.01.
- Impact if wrong / mitigation: The gain is small in discrimination; the case for crosses rests on calibration (D-17-03) and revenue (D-17-04).

## D-17-03: Calibrate per population; check the slope, not only the mean

- Date: 2026-10-19
- Case: 17
- Context / question: Is the model calibrated for both ads and organic items?
- Options considered: overall calibration only; intercept and slope per population with cluster-robust tests.
- Decision: Report intercept, slope, ECE and exploration actual/predicted per population, and monitor them daily.
- Why: Mean actual/predicted is 1.002 to 1.015 for every model, but the ad slope is 0.78 (CI 0.72 to 0.85) without crosses and 0.996 (0.91 to 1.08) with them.
- Assumption checks / evidence: Ad intercept tests have wide CIs (about ±0.06); slope p-values are not Holm-adjusted; organic is slightly over-predicted on the exploration bucket (0.92 to 0.97).
- Impact if wrong / mitigation: Platt or isotonic recalibration per population if drift appears.

## D-17-04: Unified ranking replaces pinned slots; start at a moderate bid weight

- Date: 2026-10-19
- Case: 17
- Context / question: Does one score for ads and organic items beat pinned slots on both organic orders and ad revenue?
- Options considered: pinned (legacy); unified with each of five models at lambda = 1; oracle with true probabilities.
- Decision: Unified ranking with M2 for CTR and C2 for CVR.
- Why: At lambda = 1, M2 gives +14.2% organic orders (CI 13.9% to 14.4%) and +5.7% ad revenue (5.1% to 6.3%); M0 (no flag) gives +0.3% revenue (CI -0.3% to 0.9%); oracle +21.2% and +10.9%.
- Assumption checks / evidence: The CVR model is weak (AUC 0.630, 52 ad orders in test, no calibration problem detectable below about 25%); the scoring formula and the bid-per-click value are our assumptions.
- Impact if wrong / mitigation: A real auction and advertiser response change revenue; confirm in an A/B test.

## D-17-05: Bid weight chosen by "organic orders must not fall"; lambda = 3 is the upper end, not the launch value

- Date: 2026-10-19
- Case: 17
- Context / question: How should the weight on bids be chosen?
- Options considered: lambda in {0 to 5} on a tuning set; maximise ad revenue subject to organic orders not below pinned.
- Decision: Rule picks lambda = 3; test it as the upper arm and launch lower (lambda = 1 first).
- Why: Test set at lambda = 3: organic orders +1.5% (CI 1.2% to 1.8%), ad revenue +44.1% (43.6% to 44.5%), total orders +6.7%; but sponsored share goes from 25% to 39.6%. Lambda = 1 on tuning: +14.3% organic, +5.8% revenue.
- Assumption checks / evidence: The constraint held out of sample; M0 at its own lambda gives +3.2% organic and +37.6% revenue, so the best model depends on how the two metrics are weighted.
- Impact if wrong / mitigation: Shopper fatigue and long-term effects of a 40% ad share are not modelled; guard with a sponsored-share cap and counter metrics.

## D-17-06: Safe default for failed scores; redesign the circuit breaker

- Date: 2026-10-19
- Case: 17
- Context / question: What guard stops a scoring outage from flooding the page with ads?
- Options considered: default 0.5; safe default (mean ad pCTR); default 0.5 with a breaker that reverts when all four ads would be shown.
- Decision: Safe default plus alerting when more than 1% of scores hit the default; the breaker must trigger on score anomalies.
- Why: With 10% failed, the default 0.5 gives -7.0% organic orders vs pinned; the safe default gives +1.4%. Our breaker reverted 42% of requests with no failure, cut revenue lift from +44.1% to +10.6% and still ended -5.5% at 25% failures.
- Assumption checks / evidence: The "all four ads" threshold is our assumption, not the company's design.
- Impact if wrong / mitigation: Tune the trigger on real score distributions.

## D-17-07: ₹ business case — assumptions and scenarios

- Date: 2026-10-19
- Case: 17
- Context / question: What is the policy worth per year?
- Options considered: base volume of 3 crore requests a day; worst 1 crore (lower CI bounds); best 5 crore (upper CI bounds); company-reported lifts on our baseline.
- Decision: Value of an organic order ₹60, ad revenue as bid per click; report ₹128.5 crore a year base (₹25.7 crore organic, ₹102.8 crore ads), worst ₹40.8 crore, best ₹224.7 crore.
- Why: Company-reported lifts (+1.36% and +3.4%) on our baseline would be ₹31.7 crore. About 80% of the base value is ad revenue from the high bid weight.
- Assumption checks / evidence: At lambda = 1 the lifts are +14.2% organic orders and +5.7% ad revenue, worth about ₹261 crore a year on the same money model, about twice the lambda = 3 figure.
- Impact if wrong / mitigation: Volume, order value and the click-price mechanism are assumptions; use the ranking of options more than the rupee level.

## D-17-08: A/B test design — size by metric, run at least a week, A/A check

- Date: 2026-10-19
- Case: 17
- Context / question: How big and how long should the test be?
- Options considered: analytic sample size from per-request variance; Monte Carlo at 1 million requests per arm; A/A tests.
- Decision: Three arms (pinned, lambda = 1, lambda = 3), at least a full week, sized for organic orders (the counter metric).
- Why: Ad revenue (+44.1%) needs about 2,517 requests per arm; organic orders (+1.47%) need about 2.81 million per arm (company's +1.36%: 3.26 million). Monte Carlo power at 1 million per arm is 40% for organic orders and 100% for revenue; A/A false-positive rate 5.0% and 3.0%, CI coverage 95.0% and 96.5%.
- Assumption checks / evidence: Outcomes are modelled as Poisson counts with request-specific rates; real traffic has repeat users and weekly cycles.
- Impact if wrong / mitigation: Add a design effect for repeated users; pre-register the decision rule (no harm on organic orders, positive ad revenue).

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

---

# Case Study 19 — A/B testing, variance reduction, peeking and switchback experiments (Cabify; Flipkart) · `cs19_experimentation_ab_testing.ipynb`

## D-19-01: Data source — two synthetic worlds with a hidden true effect

- Date: 2026-10-19
- Case: 19
- Context / question: We need experiments where the true effect is known, so that bias and coverage of each method can be measured.
- Options considered: public uplift or marketing A/B sets (no shared supply, no known truth); synthetic data.
- Decision: A homepage test (119,955 user rows, 14 days) and a minute-level marketplace (40,620 rows) with a hidden global-rollout effect.
- Why: No Indian company publishes experiment logs; only a simulation can show whether a method recovers the truth.
- Assumption checks / evidence: Data-quality issues injected and found: 1,500 duplicates, 25 users above ₹1 lakh holding 47% of revenue, 81 minutes with missing counts.
- Impact if wrong / mitigation: Effect sizes and the congestion curve are assumptions; re-estimate with an A/A switchback in each real marketplace.

## D-19-02: Check the sample ratio before reading any effect

- Date: 2026-10-19
- Case: 19
- Context / question: Is the homepage test valid enough to analyse?
- Options considered: analyse as is; exclude the affected cells; stop and fix.
- Decision: Exclude web users on days 5 and 6 from both arms (4,893 users) and ask engineering to fix the logging fault.
- Why: Overall treatment share was 49.1% (SRM p = 1.7e-9), concentrated in those cells (31% and 34% treated).
- Assumption checks / evidence: After exclusion share 49.8% (p = 0.262); joint covariate balance p = 0.688, all SMDs below 0.01.
- Impact if wrong / mitigation: The exclusion is only valid if the loss is unrelated to outcomes; keep an SRM gate (p < 0.001) on every test.

## D-19-03: Homepage — ramp on conversion, judge revenue on a holdback

- Date: 2026-10-19
- Case: 19
- Context / question: Do we ship the new homepage?
- Options considered: ship now; ship on conversion with a revenue holdback; extend the test.
- Decision: Ramp 10% to 50% to 100% and keep a 5% holdback for 4 to 6 weeks.
- Why: Conversion +8.6% relative (CI +0.32 to +0.94 points, Holm p = 0.0004); winsorised revenue +₹4.36 (CI -₹0.81 to +₹9.53) is not significant.
- Assumption checks / evidence: Guardrails non-inferior (page load +1.0%, support contacts +0.14 points with p = 0.047, close to its margin).
- Impact if wrong / mitigation: A conversion gain with no revenue gain would mean cheaper orders; the holdback tests that.

## D-19-04: Handling heavy-tailed revenue — winsorise at the 99.9th percentile

- Date: 2026-10-19
- Case: 19
- Context / question: How do we report revenue when a few users dominate it?
- Options considered: raw mean; Mann-Whitney; winsorised mean with bootstrap CI.
- Decision: Report winsorised revenue (cap ₹6,324) beside raw.
- Why: The raw difference (₹78.41, CI ₹8.84 to ₹147.99) comes from 25 users above ₹1 lakh (18 treated, 7 control); winsorising cuts the SE from 35.5 to 2.6.
- Assumption checks / evidence: Bootstrap CI for the winsorised mean -0.59 to 9.33 agrees with the analytic CI.
- Impact if wrong / mitigation: Winsorising hides real whale effects; keep the raw figure in the report.

## D-19-05: Variance reduction — linear ANCOVA by default; CUPAC not needed

- Date: 2026-10-19
- Case: 19
- Context / question: Which adjustment shortens tests?
- Options considered: CUPED (one covariate), ANCOVA (all pre-period covariates), CUPAC (gradient boosting, cross-fitted).
- Decision: ANCOVA by default.
- Why: Variance reduction is 7.6% (conversion) and 4.9% (revenue); CUPAC gives 8.1% and 4.9%, so the model adds almost nothing.
- Assumption checks / evidence: 400 A/A tests: false-positive rate 4.3% to 6.0%, mean estimates near zero.
- Impact if wrong / mitigation: The gain is small because pre-spend is weakly predictive (R² 0.05 to 0.08); test richer behavioural history.

## D-19-06: Sequential monitoring — O'Brien-Fleming boundaries if the team peeks

- Date: 2026-10-19
- Case: 19
- Context / question: What do we do about daily looks at the results?
- Options considered: fixed test; naive peeking; Bonferroni; Pocock; O'Brien-Fleming.
- Decision: O'Brien-Fleming with 5 looks when peeking is needed; otherwise a fixed test.
- Why: Naive peeking gives a 14.3% false-positive rate; O'Brien-Fleming gives 5.1% with 79.0% power (fixed 80.2%).
- Assumption checks / evidence: 20,000 A/A and 20,000 effect simulations per rule; first-look boundary 4.56.
- Impact if wrong / mitigation: Looks must be pre-planned and equally spaced; unplanned looks need an alpha-spending approach.

## D-19-07: Marketplace changes — paired-random switchback, not a user-level A/B

- Date: 2026-10-19
- Case: 19
- Context / question: How do we test a change that affects shared supply?
- Options considered: user-level A/B; alternating slots; random slots; paired-random slots with washout.
- Decision: Paired-random 53-minute slots, 10-minute washout, at least 14 days (28 preferred).
- Why: User-level A/B showed +7.2% against a true +4.1% and no success-rate loss against a true -1.49 points; alternating 60-minute slots had 0% coverage.
- Assumption checks / evidence: 120 replications: chosen design bias -0.6 points, RMSE 0.87, coverage 92%, A/A false-positive rate 4.2%; 29-minute slots had 13% coverage.
- Impact if wrong / mitigation: Residual bias of about -0.6 points does not shrink with duration; treat switchback estimates as a lower bound.

## D-19-08: Business case — ₹ ranges and the cost of the naive test

- Date: 2026-10-19
- Case: 19
- Context / question: What are the changes worth, and what does a wrong method cost?
- Options considered: point estimates only; worst/base/best scenarios.
- Decision: Homepage base case ₹16.3 crore a year contribution (range -₹0.3 to +₹41.3 crore); marketplace truth ₹44.5 crore a year.
- Why: The naive A/B implies ₹77.8 crore, an overstatement of ₹33.3 crore; the switchback gives ₹33.4 crore (CI ₹15 to ₹52 crore).
- Assumption checks / evidence: 2 crore users, 26 windows a year, 8% margin; 3 crore orders a month at ₹30 contribution; 50% to 100% of the effect persists.
- Impact if wrong / mitigation: Rupee levels depend on assumed volumes and margins; rely on the comparison between methods.

---

# Case Study 20 — Predicting new-customer value before the first order (Swiggy) · `cs20_customer_lifetime_value.ipynb`

## D-20-01: Data source — synthetic customers with hidden true value

- Date: 2026-10-19
- Case: 20
- Context / question: We need pre-order signals, a 180-day outcome and a known true value so that bidding strategies can be compared.
- Options considered: public logs (none with acquisition context); synthetic data with a hidden latent value and an auction clearing price.
- Decision: 60,600 simulated customers (52 weeks of signups), 52 signals including 20 pure-noise columns, Food and Instamart outcomes, hidden columns prefixed `_`.
- Why: Swiggy's data and model details are not public; the evidence level is medium.
- Assumption checks / evidence: 40.0% zero 180-day value, mean ₹1,573 vs median ₹436, top 10% hold 58.1% of value.
- Impact if wrong / mitigation: Signal strengths and the auction are assumptions; re-measure on real data.

## D-20-02: Cleaning — drop refunds and bulk accounts, keep zeros

- Date: 2026-10-19
- Case: 20
- Context / question: Which rows are not ordinary new customers?
- Options considered: keep all; drop duplicates only; drop duplicates, negative-value and bulk accounts.
- Decision: Remove 600 duplicates, 14 negative-value rows and 38 bulk accounts (above ₹1 lakh); keep the true zeros.
- Why: Bulk accounts hold 12.2% of all value and would dominate any fit; zeros are 40.0% of customers and are real.
- Assumption checks / evidence: 59,948 customers remain; time-ordered split 41,560 / 9,246 / 9,142.
- Impact if wrong / mitigation: Bulk accounts need their own policy outside this model.

## D-20-03: Target handling — log and hurdle models, rank-based metrics

- Date: 2026-10-19
- Case: 20
- Context / question: How do we model a zero-inflated, heavy-tailed target?
- Options considered: squared error in rupees; log value with smearing; hurdle (P(any order) × value if active).
- Decision: Compare seven models and score by Spearman, top-decile capture and normalised Gini, not MAE.
- Why: Dispersion index 10.9; Gini 0.754; the best ranker (OLS-log) has MAE ₹9,709 against ₹1,807 for a constant mean.
- Assumption checks / evidence: Spearman 0.469 (OLS-log), 0.456 (hurdle GBM), 0.452 (MLP), 0.228 (segment mean), 0.241 (vendor-like).
- Impact if wrong / mitigation: The top four differ by 0.008 to 0.042; model choice should rest on calibration and cost.

## D-20-04: Calibrated model for any rupee decision

- Date: 2026-10-19
- Case: 20
- Context / question: Can the best ranker also set bid levels in rupees?
- Options considered: OLS-log; GBM on log value; hurdle GBM; GBM on raw value.
- Decision: Use OLS-log for ranking only; use hurdle GBM or raw-value GBM where the level matters.
- Why: OLS-log predicts 6.8× the actual total (CI 4.5 to 10.5); hurdle GBM 0.96 (CI 0.93 to 1.00); raw-value GBM 1.04.
- Assumption checks / evidence: Calibration slope hurdle 1.13 (p = 0.032), raw 1.00 (p = 0.94).
- Impact if wrong / mitigation: A budget-tuned multiplier removes the level problem for pure ranking bids.

## D-20-05: Bid on pLTV, not on 30-day conversion

- Date: 2026-10-19
- Case: 20
- Context / question: Does a long-horizon value score beat a short-term conversion model at equal spend?
- Options considered: flat bid; segment-mean pLTV; OLS-log; MLP; vendor-like 30-day model; oracle.
- Decision: Bid on the ranked pLTV score.
- Why: ROAS 49.1 vs 38.7 flat (+10.4, CI 7.9 to 12.6) and 40.9 vendor-like (+8.2, CI 6.1 to 10.8), Holm p = 0.02; zero-order share 19.8% vs 45.7%.
- Assumption checks / evidence: Second-price auction, clearing price from coarse signals; oracle ROAS 75.6.
- Impact if wrong / mitigation: Real auctions differ; run a randomised bidding holdout.

## D-20-06: Multi-task MLP kept for cost, not accuracy

- Date: 2026-10-19
- Case: 20
- Context / question: Does the documented multi-task structure (Food and Instamart heads) help?
- Options considered: one multi-task MLP; two single-task MLPs; three seeds each.
- Decision: Prefer the multi-task network only if parameter count or serving cost matters.
- Why: Total Spearman 0.4489 vs 0.4495 (paired p = 0.81); parameters 14,498 vs 28,930; ROAS vs OLS-log +0.80 (CI -0.25 to 1.95).
- Assumption checks / evidence: Three seeds, low power; permutation importance ignores noise columns (largest drop 0.0003).
- Impact if wrong / mitigation: Re-test with more seeds and richer features.

## D-20-07: Keep the 30-day proxy as an early indicator only

- Date: 2026-10-19
- Case: 20
- Context / question: Can 30-day orders replace the 180-day label?
- Options considered: 30-day orders as target; 180-day value as target.
- Decision: Train on 180-day value; use 30-day orders only for early monitoring.
- Why: Spearman 0.755 between 30-day orders and 180-day value, but 23.2% of customers with no 30-day order still order later and hold 20.3% of value.
- Assumption checks / evidence: 20.4% of top-decile customers had no order in 30 days.
- Impact if wrong / mitigation: A proxy must be validated against matured 180-day results.

## D-20-08: ₹ business case and holdout test size

- Date: 2026-10-19
- Case: 20
- Context / question: What is the value and how do we confirm it?
- Options considered: scenarios on the lower bound, estimate and upper bound of the ROAS gain.
- Decision: Assume ₹200 crore a year of spend and 8% margin; report ₹166 crore a year of extra contribution over flat bids (CI ₹127 to ₹201 crore); test with about 7,200 customers per arm for a 10% difference.
- Why: ROAS gain +10.4 (CI 7.9 to 12.6); SD/mean of value 2.1 gives 28,778 per arm for 5% and 7,195 for 10%.
- Assumption checks / evidence: The model buys 42% fewer customers (2,630 vs 4,553), so volume targets change.
- Impact if wrong / mitigation: The rupee level scales simulated ROAS; rely on the ranking of strategies.

---

# Case Study 21 — Membership programme retention (Zomato Gold / Flipkart Plus) · `cs21_membership_programme_retention.ipynb`

## D-21-01: Data source — synthetic customer-month panel with a hidden counterfactual

- Date: 2026-10-20
- Case: 21
- Context / question: Public method detail for how Zomato or Flipkart measured their membership programmes does not exist, and customer order logs are confidential. We need a setting where every estimator can be graded.
- Options considered: public order logs (none Indian, none with membership); synthetic data with hidden truth.
- Decision: 40,000 customers × 24 months, launch in month 12, self-selected joining, a random free-trial pilot, hidden counterfactual orders and contribution. Evidence level for the case is Weak; the notebook says so.
- Why: Selection bias can only be graded when the counterfactual is known.
- Assumption checks / evidence: 8,429 launch-month joiners; members already ordered more before launch (3.18 vs 2.64 orders a month).
- Impact if wrong / mitigation: Magnitudes depend on our selection and effect assumptions; the lessons about method behaviour carry over, the numbers do not.

## D-21-02: Analysis design — launch-month members vs never-members, pre window 6-11, post window 12-17

- Date: 2026-10-20
- Case: 21
- Context / question: How do we define treated and control cleanly in a staggered rollout?
- Options considered: all members vs all non-members; not-yet-treated controls; launch-month cohort vs never-joined.
- Decision: Launch-month joiners vs never-joined, both active in months 9-11 and not in the pilot; 1,981 vs 8,594 customers.
- Why: A single start date keeps pre/post well defined. "Never joined" conditions on the future, which we flag.
- Assumption checks / evidence: 4,927 later joiners dropped.
- Impact if wrong / mitigation: Use a not-yet-treated design for a multi-month rollout.

## D-21-03: Do not quote the naive uplift

- Date: 2026-10-20
- Case: 21
- Context / question: Can we report member-vs-non-member frequency as the programme effect?
- Options considered: naive cross-section; before/after; matching; DiD.
- Decision: No. The naive gap is +1.55 orders a month (+70%); the same gap before launch was +0.65; the true effect is +0.395 (+11.7%).
- Why: Selection on level and trend inflates every comparison.
- Assumption checks / evidence: Placebo gap significant (CI 0.54 to 0.75).
- Impact if wrong / mitigation: Re-check against a holdout.

## D-21-04: Matching and DiD are cross-checks only

- Date: 2026-10-20
- Case: 21
- Context / question: Do propensity matching and difference-in-differences recover the effect?
- Options considered: PSM on levels, PSM on levels plus trend, DiD with all controls, DiD matched v1 and v2.
- Decision: Treat them as cross-checks. Best balance (max |SMD| 0.04) still gave +0.92 and DiD +0.91 to +1.02 against a truth of +0.395; every CI missed.
- Why: Passing the pre-launch placebo (p = 0.35 to 0.85) did not protect against selection on recent orders and persistent trait.
- Assumption checks / evidence: Hidden counterfactual gap shown in 7.6.
- Impact if wrong / mitigation: Choose a pre window that excludes the months that triggered joining.

## D-21-05: Randomised free-trial pilot as the reference design

- Date: 2026-10-20
- Case: 21
- Context / question: What does a randomised nudge give?
- Options considered: ITT only; Wald/IV on joining in the launch month.
- Decision: Use the invitation as an instrument: first stage 40.6% vs 12.8% (F = 3,437), effect +0.33 orders a month (CI 0.24 to 0.43), which covers the truth.
- Why: Randomisation removes selection. Cost: the CI is 0.6 times the estimate and the result is for compliers.
- Assumption checks / evidence: Balance max |SMD| 0.027; joint test p = 0.05 (borderline).
- Impact if wrong / mitigation: Exclusion restriction assumed; check with a holdout.

## D-21-06: Contribution margin, not GOV, as the success metric

- Date: 2026-10-20
- Case: 21
- Context / question: Which metric decides expansion?
- Options considered: GOV, orders, retention, contribution margin per customer-month.
- Decision: Contribution margin. Matched GOV +₹521 and retention +13.2 points looked strong; margin was +₹1.8 (CI −4.3 to 7.8) against a true −₹37.7.
- Why: Free delivery on every member order costs more than the fee (₹49.7 a month) and extra orders bring in.
- Assumption checks / evidence: Pre-launch margin ₹57.7 an order.
- Impact if wrong / mitigation: Margin inputs are assumed; use finance data.

## D-21-07: Persistent holdout and tested redesign before expansion

- Date: 2026-10-20
- Case: 21
- Context / question: What should the company do next?
- Options considered: expand now; stop; holdout plus redesign.
- Decision: Keep a random holdout (about 911 per arm for a ₹10 margin change); test a higher fee, a free-delivery limit and lighter benefits for heavy orderers (matched margin effect −₹39 for the highest frequency tercile vs +₹43 for the lowest).
- Why: Subgroup estimates are biased but ordered plausibly; the average effect is likely negative.
- Assumption checks / evidence: Holm-corrected subgroup tests; uplift model found no reliable heterogeneity (p = 0.4).
- Impact if wrong / mitigation: Re-estimate on holdout data.

## D-21-08: ₹ business case as a range

- Date: 2026-10-20
- Case: 21
- Context / question: What is the programme worth per year?
- Options considered: naive claim; matched estimate with CI; hidden truth.
- Decision: Report the matched estimate as ₹1.9 crore a year (−4.6 to +8.4) for 9 lakh members, flag that a naive reading gives ₹97 crore and the hidden truth is about −₹41 crore.
- Why: The range shows how far method choice moves the answer.
- Assumption checks / evidence: 9 lakh is the documented company-reported scale, used only as a size; margin inputs assumed.
- Impact if wrong / mitigation: Treat as a range, not a forecast.

---

# Case Study 22 — Personalised coupons under a budget (Meituan Bike) · `cs22_coupon_allocation_uplift_budget.ipynb`

## D-22-01: Data source — synthetic customers with a hidden price-response model

- Date: 2026-10-19
- Case: 22
- Context / question: We need coupon-response data with a price ladder, a budget and a known truth, so every policy can be scored and an A/B test simulated.
- Options considered: public sets (Criteo Uplift, Hillstrom, Starbucks; none Indian, none with a price ladder or known truth); Meituan's data (confidential); synthetic data.
- Decision: 199,791 clean random-traffic users, 80,000 users under a targeting rule, 240,000 online users; price ladder ₹59 to ₹99; 12 features.
- Why: The twin gives exact expected revenue for any policy.
- Assumption checks / evidence: Random-arm conversion 13.08% (documented 12.93% in one Meituan city); balance tests 0 of 12 significant after Holm.
- Impact if wrong / mitigation: The size of personalisation gains depends on the assumed spread of price sensitivity; rerun on a real random-traffic experiment.

## D-22-02: Train on random traffic, keep a random slice

- Date: 2026-10-19
- Case: 22
- Context / question: Can we train the conversion model on logged, targeted data?
- Options considered: logs under a targeting rule; random traffic of the same size.
- Decision: Train and calibrate on random traffic; keep about 20% of traffic random (as Meituan did).
- Why: The model trained on logs sent everyone to ₹99 and earned ₹9.02 per user (-8.4% vs random); the random-traffic model earned ₹10.13 (+2.9%); difference ₹1.11 (CI 1.10 to 1.12).
- Assumption checks / evidence: 0% of log-trained curves fall with price vs 91% for the random-traffic model.
- Impact if wrong / mitigation: A random slice costs some revenue; size it against the retraining need.

## D-22-03: Isotonic calibration and monotone price curves

- Date: 2026-10-19
- Case: 22
- Context / question: Does the optimiser need calibrated, price-monotone probabilities?
- Options considered: raw gradient boosting; isotonic calibration plus a non-increasing-in-price step.
- Decision: Keep calibration and monotonicity as the safe default but re-examine it.
- Why: Raw curves rose with price for 5.2% of customers; after the fix 0%, PCOC 0.999. But calibration slope fell to 0.926 and revenue fell (₹10.17 vs ₹10.26 raw).
- Assumption checks / evidence: AUC 0.695 raw vs 0.694 calibrated; ECE 0.0041 vs 0.0071.
- Impact if wrong / mitigation: Try monotone constraints inside the model instead of pooled isotonic.

## D-22-04: Lagrangian solver with trisection

- Date: 2026-10-19
- Case: 22
- Context / question: How do we solve the budgeted allocation fast enough for real time?
- Options considered: exact linear programme; Lagrangian dual with trisection on the multiplier.
- Decision: Lagrangian with trisection.
- Why: Within 0.08% of the LP optimum and about 10 times faster (148 ms vs 1,553 ms on 3,000 customers); 240,000 customers solve in 6.96 s.
- Assumption checks / evidence: Lagrangian value ₹11.195 vs LP ₹11.186 per customer, at an average price of ₹78.76.
- Impact if wrong / mitigation: Integer rounding can leave a small budget gap; the PID controller corrects it.

## D-22-05: Do not replace the incumbent group-level allocation

- Date: 2026-10-19
- Case: 22
- Context / question: Should LDM-IR replace the 20-group allocation?
- Options considered: keep group-level; switch to LDM-IR; keep the manual rule.
- Decision: Keep the incumbent for now; do not ship LDM-IR.
- Why: LDM-IR ₹10.17 vs group-level ₹10.27 per user (-₹0.108, CI -0.115 to -0.099, Holm p < 0.001); it captures 22% of the oracle gain vs 29%. It does beat random by 3.3%.
- Assumption checks / evidence: Spearman of offered price with true sensitivity only -0.120 (oracle -0.878); the result runs against Meituan's reported gain.
- Impact if wrong / mitigation: The twin may understate what real features can capture; retest with real data.

## D-22-06: A/B test size and power

- Date: 2026-10-19
- Case: 22
- Context / question: Could a live test settle LDM-IR vs the incumbent?
- Options considered: 80,000 per arm; larger tests.
- Decision: Plan for about 1 million customers per arm for a 1% gap, or test a larger improvement.
- Why: The 80,000-per-arm test showed -₹0.20 (CI -0.47 to +0.06, p = 0.13); formula needs about 985,000 per arm; simulated power 3.5% to 12% at 10,000 to 80,000.
- Assumption checks / evidence: Revenue per user s.d. ₹26.9.
- Impact if wrong / mitigation: Use variance reduction or sequential testing to cut the size.

## D-22-07: Business case and assumptions

- Date: 2026-10-19
- Case: 22
- Context / question: What is the rupee value?
- Options considered: best, base (70% of point) and worst (CI low × 50%) scenarios.
- Decision: Assume 2 crore exposed users a month and 10% variable cost; report both comparisons.
- Why: Versus random: ₹4.9 crore a year base (₹3.4 to ₹7.0 crore); versus the incumbent: -₹1.6 crore base (-₹1.2 to -₹2.3 crore).
- Assumption checks / evidence: Exposure and cost are our assumptions, not documented.
- Impact if wrong / mitigation: Revenue is not profit; discounts may change reference prices and churn.

## D-22-08: Adopt PID control of the multiplier

- Date: 2026-10-19
- Case: 22
- Context / question: How do we stay on budget when traffic differs from plan?
- Options considered: fixed lambda planned offline; PID-adjusted lambda.
- Decision: Adopt PID control regardless of the allocator.
- Why: Fixed lambda ended at ₹77.81 (1.5% below budget) and below budget on 100% of 200 days; PID ended at ₹78.995 (error 0.006%), 0% of days below.
- Assumption checks / evidence: Maximum intraday deviation ₹1.45 vs ₹0.85.
- Impact if wrong / mitigation: Gains and gain size depend on the simulated traffic shift; tune on real traffic patterns.

---

# Case Study 25 — Predicting RTO on COD orders at checkout (Flipkart) · `cs25_cod_rto_prediction.ipynb`

## D-25-01: Data source — synthetic COD orders with hidden risk and social profiles

- Date: 2026-10-19
- Case: 25
- Context / question: The real orders and profile data are confidential; we need hidden truth to test selection bias and re-identification.
- Options considered: real data (not available); synthetic with a hidden logistic risk model, a legacy blocking rule and simulated profile matches.
- Decision: 40,000 random-control orders and 40,000 legacy-logged orders over 180 days, RTO about 32%, candidate profile for 50.3% of orders.
- Why: The documented RTO share (about 32%) and re-identification coverage (about 51%) are matched; the rest are our assumptions.
- Assumption checks / evidence: Clean data: 40,000 orders, RTO 31.77%, 21.0% with no history; 600 duplicates removed.
- Impact if wrong / mitigation: Signal strengths are assumed; our recall (25.9%) is below the paper's 40% to 60%; re-measure on real orders.

## D-25-02: Train on the randomised holdout, not the legacy-logged data

- Date: 2026-10-19
- Case: 25
- Context / question: Orders blocked by the old rule have no outcome, so a model trained on logs sees a biased sample.
- Options considered: train on legacy-logged shipped orders; train on the randomised control set.
- Decision: Keep a 5% randomised, un-intervened holdout and train and calibrate on it.
- Why: Legacy labels show RTO 27.1% vs 31.7% (z = -12.2); 56.2% of blocked orders would have been RTO. AUC is similar (0.787 vs 0.793) but the legacy model's false-positive rate is 4.65% against the 3% cap (control 2.78%) and PCOC is 0.971.
- Assumption checks / evidence: Time trend is not significant (odds ratio 1.012 per month, p = 0.058).
- Impact if wrong / mitigation: The holdout costs the RTO loss on 5% of risky orders; the cost is small against a biased cap.

## D-25-03: Match threshold of 0.6 for social features

- Date: 2026-10-19
- Case: 25
- Context / question: A lower threshold covers more users but lets wrong profiles attach someone else's attributes.
- Options considered: thresholds 0.4 to 0.95.
- Decision: Use social features only for users matched at 0.6 or higher.
- Why: Match precision 98.1% at 0.6 (94.3% at 0.4, 99.7% at 0.8) with 86.2% of found profiles kept; chi-square p = 3.3e-49; test AUC 0.8066 at 0.6, flat from 0.4 to 0.8.
- Assumption checks / evidence: The simulation knows the true match; real precision needs a labelled sample.
- Impact if wrong / mitigation: Monitor match precision on a labelled sample; tighten to 0.8 if it drops.

## D-25-04: Gradient boosting on history features as the base model

- Date: 2026-10-19
- Case: 25
- Context / question: Which model family, and do social features add value?
- Options considered: logistic regression, Random Forest, gradient boosting; three feature groups; no tuning.
- Decision: Gradient boosting; flag at a 3% false-positive cap set on out-of-fold scores.
- Why: History only AUC 0.7925 (LR 0.7580); full model AUC 0.8066, recall 25.9% (CI 24.3% to 27.9%), precision 81.6%, realised FPR 2.78%.
- Assumption checks / evidence: Social gain on all orders +0.0141 AUC, +2.2 points of recall (Holm p = 0.0013); re-identified users +0.0325 AUC, +5.7 points; thin history +0.0208 AUC, +4.4 points. The embedding adds only +0.0014 AUC.
- Impact if wrong / mitigation: Untuned models; the recall is low in absolute terms, and the tree families are not clearly different.

## D-25-05: Social features are useful but not free of risk: audit first

- Date: 2026-10-19
- Case: 25
- Context / question: Do social features create unequal false positives across occupation types?
- Options considered: ignore fairness; audit by hidden type.
- Decision: Add social features only after legal review and a fairness audit on real data.
- Why: False-positive rate ranges from 1.44% (senior manager) to 4.15% (other / not stated); omnibus chi2 = 11.5, p = 0.042; no pairwise gap survives Holm (smallest 0.067).
- Assumption checks / evidence: Group sizes are small (418 good orders for the lowest group); flag rates follow RTO rates by type.
- Impact if wrong / mitigation: Weak evidence either way; audit flag and false-positive rates by group before launch and offer prepay or verify, not a block.

## D-25-06: Capped threshold, not the cost-optimal rule, for the first launch

- Date: 2026-10-19
- Case: 25
- Context / question: Should the threshold follow a false-positive cap or the expected rupee saving?
- Options considered: 3% cap; cost-optimal rule from calibrated probabilities.
- Decision: Launch with the 3% cap; recalibrate before any cost rule.
- Why: Base case: capped ₹6,768 per 1,000 orders (CI 6,146 to 7,426) vs cost rule ₹17,689, but the cost rule flags 62.8% of orders and 52.3% of good orders.
- Assumption checks / evidence: Calibration slope 1.106 and Hosmer-Lemeshow p = 0.0035 (PCOC 1.005); the cost formula omits customer-experience loss.
- Impact if wrong / mitigation: If the A/B test shows a lower good-order loss than the assumed 25%, move toward the cost rule in steps.

## D-25-07: ₹ business case: about ₹24.7 crore a year (capped, base)

- Date: 2026-10-19
- Case: 25
- Context / question: What is the checkout flag worth at 1 lakh COD orders a day?
- Options considered: best, base and worst scenarios on nudge success and good-order loss.
- Decision: Plan on the base case with the worst case as the floor.
- Why: Capped: ₹12.2 crore worst (ρ 30%, φ 40%), ₹24.7 crore base (CI 22.6 to 27.0), ₹37.3 crore best.
- Assumption checks / evidence: The assumptions ρ and φ move the result by about a factor of three; the CI covers sampling only.
- Impact if wrong / mitigation: Measure ρ and φ in the A/B test before scaling.

## D-25-08: A/B test of the nudge on flagged orders

- Date: 2026-10-19
- Case: 25
- Context / question: How large must the test be?
- Options considered: effects of 20%, 35% and 50% on RTO among flagged orders; 80% power, alpha 0.05.
- Decision: Test with at least 764 COD orders in total (35% effect); 2,193 for a 20% effect.
- Why: Flagged precision 81.6%, flag share 10.2%; 112, 39 and 19 flagged orders per arm for the three effects.
- Assumption checks / evidence: Good-order loss needs a second primary outcome and a larger sample.
- Impact if wrong / mitigation: If the real effect is under 20%, the test will be underpowered; plan for 2,193 orders or more.

---

# Case Study 26 — Size and fit prediction from reviews (Flipkart) · `cs26_size_fit_returns.ipynb`

## D-26-01: Data source — synthetic orders, returns and reviews with a hidden fit mechanism

- Date: 2026-10-20
- Case: 26
- Context / question: We need orders, return reasons and review text, plus a known truth to measure label noise and the effect of a tip.
- Options considered: public fit-review sets (ModCloth and similar; US, no returns, no truth); synthetic data calibrated to the paper's Table 1.
- Decision: 476,048 clean orders over four categories, hidden body size and product offset, 50% of mismatches returned.
- Why: Label noise and a counterfactual tip test both need a hidden truth.
- Assumption checks / evidence: Simulated class shares within about 0.1 percentage point of the documented ones; 9.84% of orders truly mismatched.
- Impact if wrong / mitigation: The review signal strength and return share are assumptions; re-measure on real data.

## D-26-02: Label construction and noise — 'not returned = fit' is a noisy label

- Date: 2026-10-20
- Case: 26
- Context / question: How much does the reason-code label hide?
- Options considered: use reason codes as they are; audit with exchange data or a survey.
- Decision: Use the codes, report the noise, and plan a sampled audit.
- Why: 5.2% of the 'fit' class is truly mismatched, 4.0% of size returns have the wrong direction, labels carry the right class for 48% of true mismatches.
- Assumption checks / evidence: Chi-square across categories 1,648 (Cramér's V 0.042): class mix differs but little.
- Impact if wrong / mitigation: Real noise is unknown; every score has a ceiling set by it.

## D-26-03: Metric — rank with mAP and calibration, report macro-F1 with CIs

- Date: 2026-10-20
- Case: 26
- Context / question: Which metric when small and large are 2% to 5% of orders?
- Options considered: accuracy; macro-F1 on the argmax; mean average precision over small and large.
- Decision: mAP as the primary metric, macro-F1 for comparability with the paper, bootstrap CIs and Holm correction.
- Why: Always-fit scores macro-F1 0.325 and logistic regression 0.323; boosting with reviews 0.356 (CI 0.352 to 0.359) and mAP 0.175 against about 0.025 for random.
- Assumption checks / evidence: The class-balanced argmax predicts many false positives, so macro-F1 barely separates models.
- Impact if wrong / mitigation: Paper's macro-F1 (35.6 to 38.3) is on other data and not comparable.

## D-26-04: Model — gradient boosting with review features, no tuning

- Date: 2026-10-20
- Case: 26
- Context / question: Which model and feature set?
- Options considered: logistic and boosting, each with and without reviews; reviews only.
- Decision: Boosting on customer history, size gap, brand, fabric and review features.
- Why: Reviews add +0.008 mAP (CI +0.004 to +0.011; Holm p = 0.040); boosting beats logistic by +0.011 mAP.
- Assumption checks / evidence: Permutation: history and size gap 0.111, brand and fabric 0.088, ordered size 0.065, reviews 0.029.
- Impact if wrong / mitigation: Gain is under 5% relative; defaults only, so a tuned model may differ.

## D-26-05: Reviews and cold start — text helps only where reviews exist

- Date: 2026-10-20
- Case: 26
- Context / question: Do reviews help new customers and new products?
- Options considered: assume yes (the paper's claim); test by segment.
- Decision: Use review features only where a product has informative reviews; use history and brand otherwise.
- Why: Gain +0.014 with 5+ reviews, +0.016 with 1 to 4, -0.0003 with none; new customers +0.004 (CI -0.001 to +0.009), difference to returning p = 0.20.
- Assumption checks / evidence: Cold-start benefit for new customers not confirmed on this data.
- Impact if wrong / mitigation: Simulated reviews are cleaner than real text; check on real data.

## D-26-06: Review classifier — fit on platform tags, not public data

- Date: 2026-10-20
- Case: 26
- Context / question: Can a public labelled set train the review classifier?
- Options considered: public-only transfer; platform tags; both.
- Decision: Platform-trained classifier on cross-fitted tags.
- Why: Macro-F1 0.724 (public) vs 0.838 (platform); McNemar p = 4.6e-63; English-style text equal (0.789 vs 0.788).
- Assumption checks / evidence: Boosting with public-trained reviews has a higher macro-F1 (+0.0024) but lower mAP (-0.0037, Holm p = 0.050): a mixed picture.
- Impact if wrong / mitigation: The Hinglish gap (0.40 vs 1.00) is exaggerated by clean templates.

## D-26-07: Tip policy and ₹ case — calibrated cut-off, twin effect, pilot first

- Date: 2026-10-20
- Case: 26
- Context / question: How many ₹ crore does the tip save?
- Options considered: cut-off by validation net value; top 5% to 10% for trust.
- Decision: Platt-calibrate, pick the cut-off on validation, pilot at a higher cut-off.
- Why: Cut-off 0.06 flags 25.9% of orders at precision 12.7%; flagged size returns fall from 13.4% to 2.3% if followed; base ₹3.7 crore, worst -₹2.2 crore, best +₹10.6 crore a year.
- Assumption checks / evidence: Calibration ECE 0.0026 (small) and 0.0022 (large); top 1% precision 36.1%.
- Impact if wrong / mitigation: Costs, follow rate and the twin response are assumptions; the sign of the worst case is negative.

## D-26-08: A/B test — analyse triggered orders

- Date: 2026-10-20
- Case: 26
- Context / question: How do we prove it with a live test?
- Options considered: all orders; triggered orders only.
- Decision: Randomise among orders that would be flagged and analyse those.
- Why: A 20% relative drop in the flagged rate (24.3% control at top 5%) needs 1,131 flagged orders per arm (825 customers); all-order analysis needs 122,646.
- Assumption checks / evidence: Sample size cut by about a factor of five.
- Impact if wrong / mitigation: Real follow rate may be lower; check it in the pilot.

---

# Case Study 27 — Rating-fraud detection with Bayesian anomaly scoring (Flipkart, BIRDNEST) · `cs27_fake_review_rating_fraud.ipynb`

## D-27-01: Data source — synthetic ratings with hidden fraud labels and honest look-alikes

- Date: 2026-10-20
- Case: 27
- Context / question: We need ratings, timestamps and a known fraud label to test an unsupervised score.
- Options considered: public review sets (non-Indian, heuristic labels); synthetic data.
- Decision: 80,000 users, 30,000 products, 1,500 sellers, 269,310 clean ratings; 1.34% fraud in five behaviours, plus genuine enthusiasts and batch raters.
- Why: Flipkart's data and expert labels are not public; the documented ratio is about 3 ratings per user.
- Assumption checks / evidence: 27.8% of users have one rating; fraud accounts have 53.3% of gaps under 10 minutes vs 10.6% for honest.
- Impact if wrong / mitigation: Prevalence, star mix and fraud behaviours are assumed; re-measure on expert-labelled data.

## D-27-02: Score — our own expected-KL form of the documented NEST idea, global K = 1

- Date: 2026-10-20
- Case: 27
- Context / question: How do we turn the documented "expected surprise of the posterior" into a score?
- Options considered: K = 1, 2, 3 mixtures; per-view expected KL of the Dirichlet posterior from the global mean, standardised and summed.
- Decision: Global Dirichlet (K = 1) with expected KL per view, each divided by its standard deviation.
- Why: Matches the documented description; BIC prefers K = 2 for stars and K = 3 for time, but the global form is the documented one.
- Assumption checks / evidence: Dirichlet beats multinomial (LR 13,907); star alpha0 = 5.63.
- Impact if wrong / mitigation: The paper's exact formula may differ; this is an implementation of the idea, not the authors' code.

## D-27-03: Do not rely on the plain sum of the two signals

- Date: 2026-10-20
- Case: 27
- Context / question: Does combining star and time signals beat either alone?
- Options considered: stars only, time only, sum, max, raw baselines.
- Decision: Use time score or max(stars, time) for ranking; keep the star signal for defamers.
- Why: AP time only 0.713 and max 0.719 vs sum 0.577 and stars only 0.211; every gap significant (paired bootstrap, Holm p = 0.03).
- Assumption checks / evidence: Boosters are 4/5-star spam, which is normal when 53% of honest ratings are 5 stars; star recall for boosters 0%.
- Impact if wrong / mitigation: Depends on the assumed star mix; test on real data.

## D-27-04: Bayesian shrinkage rather than raw skew

- Date: 2026-10-20
- Case: 27
- Context / question: Is shrinkage for thin-evidence accounts worth the machinery?
- Options considered: raw skew KL; posterior (shrunk) KL.
- Decision: Use the posterior score.
- Why: Raw skew puts 769 of 800 flags on accounts with 1 to 2 ratings, none of them fraud (AP 0.011); the posterior flags none of them.
- Assumption checks / evidence: Fisher p < 1e-300; BIRDNEST precision 0.93 at 10+ ratings.
- Impact if wrong / mitigation: Shrinkage also hides real thin-evidence fraud (stealth recall 4.7%); add seller or device signals.

## D-27-05: Flag by queue depth, not by an FDR-controlled cut-off

- Date: 2026-10-20
- Case: 27
- Context / question: Where do we cut the ranked list?
- Options considered: BH on parametric-bootstrap p-values (5%, 1%), Bonferroni, fixed rank depth.
- Decision: Use a rank-depth queue; use BH list only for automatic action with a second signal.
- Why: BH at 5% flagged 116 accounts, all fraud, recall 10.8%; at 1% none. The null is contaminated and conservative.
- Assumption checks / evidence: Top-1,600 flags give precision 0.41, recall 0.60, 952 honest flagged; batch raters flagged 3.1% vs 1.1%.
- Impact if wrong / mitigation: Re-check the cut-off each cycle with random labels.

## D-27-06: Evidence needed and blind spots are accepted, with other signals

- Date: 2026-10-20
- Case: 27
- Context / question: How many ratings must an account leave to be caught?
- Options considered: power curves for boost, skew-only, burst-only at 0.1% false-positive rate.
- Decision: Accept that 2 to 4 rating and skew-only drip accounts are not caught by this model.
- Why: Power for boosters is 3.6% at 4 ratings, 19.8% at 10, 48.9% at 15, 99.2% at 30; skew-only 0% at every size.
- Assumption checks / evidence: Recall by type in top 1,600: defame 100%, burst-only 85%, boost 63%, skew-only 1.4%, stealth 4.7%.
- Impact if wrong / mitigation: Add seller concentration, device and text features.

## D-27-07: Seller concentration and labels — move to supervised early

- Date: 2026-10-20
- Case: 27
- Context / question: When do labels beat the unsupervised score?
- Options considered: BIRDNEST; gradient boosting on stars and time; plus seller concentration; 500 to 40,000 random labels.
- Decision: Collect random labels every cycle and train a supervised model including seller concentration.
- Why: With 500 labels (10 fraud) AP is 0.649 vs 0.576 for BIRDNEST; with seller concentration 0.732 at 500 and 0.967 at 40,000.
- Assumption checks / evidence: About 113 labels for precision of the top 250 within ±5 points; about 5,664 for prevalence within ±0.3 points.
- Impact if wrong / mitigation: Our labels are perfect and random; real labels are noisy and top-weighted.

## D-27-08: Business case — a short, high-precision review queue

- Date: 2026-10-20
- Case: 27
- Context / question: What is it worth and how deep should review go?
- Options considered: review depth 0.25% to 4% of users, worst/base/best assumptions, scaled to 1 crore rating accounts.
- Decision: Review the top 250 to 400 accounts per 80,000 users (0.3% to 0.5%).
- Why: Base net ₹2.6 crore at the top 0.25% and ₹4.0 crore at 0.5% a year; negative from 1% (₹-4.1 crore); worst case negative, best ₹20.6 to 35.9 crore.
- Assumption checks / evidence: Measured: mean rating shift -0.18 (defamed) and +0.05 (boosted), 59.8% of distortion removed at 400; assumed: GMV, conversion sensitivity, harm share, review cost. Break-even precision 0.86.
- Impact if wrong / mitigation: The rupee level is assumption-driven; the paper gives no impact figure. Validate with a seller-conversion holdback.

---

# Case Study 29 — Support automation: containment vs CSAT (Zomato Zia and Nugget) · `cs29_support_automation_resolution.ipynb`

## D-29-01: Data source: synthetic tickets with hidden truth and a randomised holdout

- Date: 2026-10-20
- Case: 29
- Context / question: We need tickets with known resolution, abuse and safety labels plus a randomised control.
- Options considered: public support corpora (no order data, not Indian food delivery, no truth); synthetic data.
- Decision: About 180,000 tickets over 56 days in three regimes (legacy tree, LLM-only, LLM plus policy) with a 5% human-first holdout.
- Why: The documented story has no experiment design; a holdout is the only way to test CSAT and resolution effects, and hidden labels let us audit proxies.
- Assumption checks / evidence: Clean data 176,572 tickets; holdout 4,459; max |SMD| 0.024, intent-mix chi-square p = 0.85.
- Impact if wrong / mitigation: Hidden labels are assumed; real resolution must be estimated from re-contact, human grading and LLM-as-judge.

## D-29-02: Define containment three ways and report true resolution

- Date: 2026-10-20
- Case: 29
- Context / question: What does containment mean, and how far is it from resolution?
- Options considered: naive (bot last handler); proxy (no abandon, no re-contact in 72 h); true (resolved).
- Decision: Report all three; make true resolution the headline KPI.
- Why: Naive containment is 69.0% in the policy regime but true containment is 60.8%; 6.6% of kept tickets are abandoned and 11.4% re-contact.
- Assumption checks / evidence: Wilson CIs; proxy 59.5% tracks truth 60.8% here.
- Impact if wrong / mitigation: Proxy quality depends on re-contact behaviour; validate it with sampled human grading.

## D-29-03: Keep a deterministic policy layer around the LLM

- Date: 2026-10-20
- Case: 29
- Context / question: Is the policy layer needed for stability and safety?
- Options considered: LLM-only escalation; LLM plus policy rules.
- Decision: Keep the policy layer.
- Why: Daily containment SD 2.2 vs 12.6 points (ratio 5.8, CI 3.9 to 7.7, Levene p < 1e-6); safety tickets kept by the bot 4.5% vs 37.6%; abusive refunds approved 43.0% vs 74.7%.
- Assumption checks / evidence: Mix explains only 10% of the LLM-only swings; days roughly independent (lag-1 +0.14, -0.19). Cost: mean containment 71.1% to 68.9%.
- Impact if wrong / mitigation: Remaining 27 safety tickets are keyword misses; add a second detector and review rules after each model change.

## D-29-04: Judge CSAT against the randomised holdout, not before/after

- Date: 2026-10-20
- Case: 29
- Context / question: Did CSAT really improve (vendor claim: roughly doubled)?
- Options considered: legacy vs policy before/after; policy vs human-first holdout; raw vs IPW.
- Decision: Report top-2-box with non-response weights and always compare to the holdout.
- Why: Top-2-box 53.2% (legacy) vs 59.4% (policy), risk ratio 1.12 (CI 1.08 to 1.15); vs holdout +11.4 pp (CI 8.0 to 15.1) after IPW; only 13% respond and the holdout answers more often (16.9%).
- Assumption checks / evidence: IPW only fixes non-response explained by observables; holdout has 754 responders (MDE about 10.5 pp).
- Impact if wrong / mitigation: Do not quote a CSAT multiple without a control; collect more survey responders or use LLM-judge scores.

## D-29-05: Route payment issues and weak intents to humans first

- Date: 2026-10-20
- Case: 29
- Context / question: Where does the bot pipeline lose to humans?
- Options considered: bot for all intents; human-first for chosen intents.
- Decision: Human-first for payment issues, safety keywords and rider behaviour; review account, food-quality and missing-item thresholds.
- Why: Holdout resolution gaps: payment -9.0 pp (Holm p = 0.0003), account -5.4, food quality -5.3, missing item -4.6; overall -3.0 pp (CI -3.8 to -2.2).
- Assumption checks / evidence: Holm over nine intents; holdout detects 2.3 pp overall; where-is-order gap -0.7 pp (not significant).
- Impact if wrong / mitigation: Per-intent CSAT is untestable with this holdout size; keep the holdout permanent.

## D-29-06: Pilot model-based extra escalation at about 5%, in shadow mode

- Date: 2026-10-20
- Case: 29
- Context / question: Should a failure model escalate the riskiest bot-kept tickets?
- Options considered: none; 5% to 30% extra escalation by model vs random.
- Decision: Pilot about 5% extra escalation, shadow mode first.
- Why: AUC 0.642 (logistic 0.645, no gain from boosting); at 5% true resolution 91.0% vs 89.6% random, cost ₹39.30 vs ₹41.41 per ticket; cost rises beyond 10%.
- Assumption checks / evidence: Time-ordered split (train days 14-41, test 42-55); escalated tickets assumed to get observed human outcomes.
- Impact if wrong / mitigation: Queue growth and weak AUC; roll out only if a live test confirms; worst-case 10% extra loses ₹3.5 crore a year.

## D-29-07: ₹ business case assumptions

- Date: 2026-10-20
- Case: 29
- Context / question: What is the annual value and how robust is it?
- Options considered: best, base and worst unit costs.
- Decision: 1 crore contacts a month, human ₹55, bot ₹4, ₹120 lost per unresolved ticket; worst ₹40, ₹60 and double leakage.
- Why: Policy layer saves about ₹148 crore a year in the base case (₹93 to ₹231 crore) vs ₹124 crore for LLM-only; positive in every scenario.
- Assumption checks / evidence: Assumed unit costs; rates from simulated regimes.
- Impact if wrong / mitigation: Rely on the ranking, not the rupee level; replace with measured cost per ticket and margin loss.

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
| D-14-01 | 14 | Simulated image embeddings with hidden visual identity | Real images unavailable; truth needed for relevance and twin |
| D-14-02 | 14 | Per-type retrieval, strict and lenient relevance, cluster CIs | Intra-outfit correlation 0.016 |
| D-14-03 | 14 | Triplet-trained embedding over frozen | NDCG@5 0.563 vs 0.351; exact recall@5 87% vs 25% |
| D-14-04 | 14 | Active learning aimed at skirts and bags | Skirts 51.0% to 68.5%; full outfits 49% to 60% |
| D-14-05 | 14 | Report strict and human-judged relevance | Strict P@3 45.3% vs lenient 79.9% |
| D-14-06 | 14 | Offline screens, A/B decides | Spearman +0.09 with twin CTR |
| D-14-07 | 14 | Clicks primary; add-to-cart long readout | +4% cart lift needs about 4.7 lakh users per arm |
| D-14-08 | 14 | About ₹98 crore a year (₹27 to ₹141 crore) | All inputs assumed; ANN needed at scale |
| D-16-01 | 16 | Synthetic sessions with hidden relevance and click model | Production returns nothing for 9.9% of sessions |
| D-16-02 | 16 | Time split; NDCG@10 primary, MRR and P@1 secondary | Metrics disagree on the classifier (MRR 0.788 vs NDCG 0.878) |
| D-16-03 | 16 | Character n-grams plus learned query classifier | NDCG@10 0.893 vs 0.776 fuzzy; zero-result 0% vs 10.8% |
| D-16-04 | 16 | Click-trained ranker behind an A/B test | 0.900 vs blend 0.893 (+0.007, small effect) |
| D-16-05 | 16 | Exploration arm and click de-biasing | Click odds at position 10 = 0.14 of position 1 |
| D-16-06 | 16 | No click replay as a decision metric | Spearman -0.31 with editorial NDCG |
| D-16-07 | 16 | Alternatives for unavailable dishes | NDCG 0.975 vs 0.505 (fuzzy) on 1,026 sessions |
| D-16-08 | 16 | ≈ ₹55 crore a year (₹25 to ₹88 crore); 17,851 sessions per arm | Assumed inputs; no published online lift |
| D-17-01 | 17 | Synthetic impressions with hidden click model and exploration bucket | Ads are 85% of impressions in slots 2 and 5, so exploration is needed |
| D-17-02 | 17 | One model with isAds flag and crosses, scored at slot 1 | Ad AUC 0.7215 vs 0.7153; ad log loss Holm p = 0.04 |
| D-17-03 | 17 | Calibrate per population, check the slope | Ad slope 0.78 without crosses, 0.996 with |
| D-17-04 | 17 | Unified ranking replaces pinned slots | +14.2% organic orders, +5.7% ad revenue at lambda = 1 |
| D-17-05 | 17 | Bid weight by "organic orders must not fall"; lambda = 3 as upper arm | +1.5% organic, +44.1% revenue; sponsored share 39.6% |
| D-17-06 | 17 | Safe default for failed scores; redesign breaker | Default 0.5 at 10% failed: -7.0% organic; breaker reverted 42% normally |
| D-17-07 | 17 | ₹ case: assumptions and scenarios | ₹128.5 crore a year base (₹40.8 to ₹224.7 crore) |
| D-17-08 | 17 | A/B design: size by metric, at least a week | 2,517 requests per arm for revenue, 2.81 million for organic orders |
| D-18-01 | 18 | Data source: synthetic users, clicks and widgets with hidden truth | Needed for oracle and paired tests |
| D-18-02 | 18 | Report that the single model beats the gated blend | 47.6% vs 47.0% hit rate |
| D-18-03 | 18 | Compare bandits against random exploration too | Thompson +8.5% vs 5% random |
| D-18-08 | 18 | ₹ business case assumptions | Widgets about ₹23 crore a year, wide range |
| D-19-01 | 19 | Two synthetic worlds with a hidden true effect | Lets bias and coverage be measured |
| D-19-02 | 19 | Sample-ratio check; exclude web days 5 to 6 | SRM p 1.7e-9 before, 0.262 after |
| D-19-03 | 19 | Ramp homepage on conversion; revenue holdback | Conversion +8.6% (p = 0.0004); revenue CI -₹0.8 to +₹9.5 |
| D-19-04 | 19 | Winsorise revenue at the 99.9th percentile | 25 users above ₹1 lakh drove the raw gap |
| D-19-05 | 19 | Linear ANCOVA by default; CUPAC adds nothing | Variance cut 7.6% vs 8.1% (conversion) |
| D-19-06 | 19 | O'Brien-Fleming boundaries if peeking | False positives 14.3% naive vs 5.1% |
| D-19-07 | 19 | Paired-random 53-min switchback with washout | A/B +7.2% vs truth +4.1%; coverage 92% |
| D-19-08 | 19 | ≈ ₹16 crore (homepage); naive A/B overstates ₹33 crore | Marketplace truth ₹44.5 crore a year |
| D-20-01 | 20 | Synthetic customers with hidden true value | Swiggy data not public; 40.0% zero 180-day value |
| D-20-02 | 20 | Drop refunds and bulk accounts, keep zeros | Bulk accounts hold 12.2% of value; 59,948 remain |
| D-20-03 | 20 | Log and hurdle models, rank-based metrics | Spearman 0.469 vs 0.228 segment mean; MAE misleads |
| D-20-04 | 20 | Calibrated model for any rupee decision | OLS-log predicts 6.8× actual; hurdle GBM 0.96 |
| D-20-05 | 20 | Bid on pLTV, not 30-day conversion | ROAS 49.1 vs 38.7 flat and 40.9 vendor-like |
| D-20-06 | 20 | Multi-task MLP for cost, not accuracy | Spearman 0.4489 vs 0.4495; half the parameters |
| D-20-07 | 20 | 30-day proxy as early indicator only | 23.2% of no-30-day-order customers order later |
| D-20-08 | 20 | ≈ ₹166 crore a year extra contribution (assumed) | CI ₹127 to ₹201 crore; 7,200 per arm for 10% |
| D-21-01 | 21 | Synthetic panel with hidden counterfactual | Evidence Weak; no public method |
| D-21-02 | 21 | Launch-month members vs never-members, windows 6-11 / 12-17 | 1,981 vs 8,594 customers |
| D-21-03 | 21 | Do not quote the naive uplift | +1.55 naive (+70%) vs +0.395 true (+11.7%) |
| D-21-04 | 21 | Matching and DiD as cross-checks only | +0.92 and +0.91 to +1.02 vs +0.395; placebo passed |
| D-21-05 | 21 | Randomised free-trial pilot as reference | +0.33 (CI 0.24 to 0.43), F = 3,437 |
| D-21-06 | 21 | Contribution margin as the metric | Matched +₹1.8 vs true −₹37.7; GOV +₹521 |
| D-21-07 | 21 | Persistent holdout, tested redesign | 911 per arm for ₹10; heavy users lose most |
| D-21-08 | 21 | ₹ range, not a forecast | ₹1.9 crore (−4.6 to 8.4) vs naive ₹97 crore |
| D-22-01 | 22 | Synthetic customers with hidden price response | Random-arm conversion 13.08% vs documented 12.93% |
| D-22-02 | 22 | Train on random traffic, keep a random slice | Logs: ₹9.02/user (-8.4%) vs random-traffic ₹10.13 (+2.9%) |
| D-22-03 | 22 | Isotonic calibration and monotone curves | Rising curves 5.2% to 0%; revenue ₹10.17 vs ₹10.26 raw |
| D-22-04 | 22 | Lagrangian solver with trisection | Within 0.08% of LP; ~10× faster |
| D-22-05 | 22 | Do not replace the incumbent group-level allocation | LDM-IR ₹0.108/user behind (CI -0.115 to -0.099); +3.3% vs random |
| D-22-06 | 22 | A/B test needs ~1 million customers per arm | 80,000 per arm: p = 0.13; power 3.5% to 12% |
| D-22-07 | 22 | ₹4.9 crore/yr vs random; -₹1.6 crore/yr vs incumbent | Assumed 2 crore exposed users a month, 10% variable cost |
| D-22-08 | 22 | Adopt PID budget control | Fixed lambda 1.5% under budget; PID 0.006% |
| D-25-01 | 25 | Synthetic COD orders with hidden risk and profiles | Needed to test selection bias and re-identification |
| D-25-02 | 25 | Train on the randomised holdout | Legacy RTO 27.1% vs 31.7%; FPR 4.65% vs 2.78% at a 3% cap |
| D-25-03 | 25 | Match threshold 0.6 for social features | 98.1% match precision, 86% of found profiles kept |
| D-25-04 | 25 | Gradient boosting with a 3% false-positive cap | AUC 0.8066, recall 25.9%, precision 81.6%; social adds +0.014 AUC |
| D-25-05 | 25 | Audit fairness before using social features | FPR 1.4% to 4.2% by type, p = 0.042, no pairwise gap after Holm |
| D-25-06 | 25 | Capped threshold before the cost rule | Cost rule flags 62.8% of orders; calibration slope 1.106 |
| D-25-07 | 25 | About ₹24.7 crore a year (capped, base) | Worst ₹12.2 crore, best ₹37.3 crore at 1 lakh COD orders a day |
| D-25-08 | 25 | A/B test of the nudge | 764 orders for a 35% effect; 2,193 for 20% |
| D-26-01 | 26 | Synthetic orders, returns and reviews with hidden fit | Needed for label noise and a tip counterfactual |
| D-26-02 | 26 | Noisy label from reason codes | 5.2% of 'fit' truly mismatched; 4.0% wrong direction |
| D-26-03 | 26 | mAP and calibration as the main metric | Always-fit macro-F1 0.325 vs boosting 0.356 |
| D-26-04 | 26 | Boosting with review features, no tuning | Reviews +0.008 mAP (Holm p = 0.040) |
| D-26-05 | 26 | Reviews only where a product has them | Gain +0.014 with 5+ reviews, none with 0 |
| D-26-06 | 26 | Platform-trained review classifier | Macro-F1 0.838 vs 0.724 public-only |
| D-26-07 | 26 | Calibrated cut-off, pilot at top 5% to 10% | Base ₹3.7 crore, worst -₹2.2 crore, best +₹10.6 crore |
| D-26-08 | 26 | A/B on triggered orders | 1,131 flagged orders per arm for a 20% drop |
| D-27-01 | 27 | Synthetic ratings with hidden fraud labels and honest look-alikes | Real labels are not public; 1.34% fraud simulated |
| D-27-02 | 27 | Own expected-KL NEST, global K = 1 | Dirichlet beats multinomial (LR 13,907) |
| D-27-03 | 27 | Time or max score instead of the plain sum | AP 0.713 / 0.719 vs 0.577 sum |
| D-27-04 | 27 | Bayesian shrinkage, not raw skew | Raw skew: 769 of 800 flags thin-evidence, 0 fraud |
| D-27-05 | 27 | Rank-depth queue, not an FDR cut-off | BH 5% flags 116, recall 10.8% |
| D-27-06 | 27 | Accept blind spots; add other signals | Skew-only recall 1.4%, stealth 4.7% |
| D-27-07 | 27 | Random labels and a supervised model with seller concentration | AP 0.732 at 500 labels, 0.967 at 40,000 |
| D-27-08 | 27 | Review the top 0.3% to 0.5% | Base net ₹2.6 to 4.0 crore a year; negative from 1% |
| D-29-01 | 29 | Data source: synthetic tickets with hidden truth and a randomised holdout | Needed for audit and a randomised control |
| D-29-02 | 29 | Define containment three ways and report true resolution | Naive 69.0% vs true 60.8% |
| D-29-03 | 29 | Keep a deterministic policy layer around the LLM | Daily SD 2.2 vs 12.6 pp; safety kept 4.5% vs 37.6% |
| D-29-04 | 29 | Judge CSAT against the randomised holdout, not before/after | CSAT +6 pp vs legacy, not 2x; holdout needed |
| D-29-05 | 29 | Route payment issues and weak intents to humans first | Payment issues -9.0 pp vs human-first |
| D-29-06 | 29 | Pilot model-based extra escalation at about 5%, in shadow mode | 5% extra escalation: cost ₹39.3 vs ₹41.4 |
| D-29-07 | 29 | ₹ business case assumptions | Base ₹148 crore a year (₹93 to ₹231) |
| D-30-01 | 30 | Data source: synthetic marketplace calibrated to the audit | Related win share 88.0% vs audit 87.74% |
| D-30-02 | 30 | Count survey shares per evaluation | 56.1% of 750 |
| D-30-07 | 30 | Report customer cost beside platform effect | Customers pay about ₹5,350 crore a year more |
