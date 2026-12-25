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
