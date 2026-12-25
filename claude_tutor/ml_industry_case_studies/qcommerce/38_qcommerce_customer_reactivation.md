# Winning back customers who are going quiet
Source: ml_industry_case_studies/qcommerce/38_qcommerce_customer_reactivation.md

## In 30 seconds
Today everyone quiet for 30 days gets a 100 rupee coupon, and it loses money. The plan sets a different quiet point by habit, scores who is likely to leave, and spends coupons only where they pay. A group that is never contacted shows the true effect.

## The business problem
Jhatpat is a made up company with about 38 lakh monthly buyers. About 2.28 lakh lapse each month. The blanket coupon costs about 15.8 crore rupees a year and brings about 12.9 crore of extra margin, so it loses about 2.9 crore.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use order history, order gaps, baskets, delivery problems, app activity, coupon history, messages and consent.

## How we solved it
1. Define lapse by group. Heavy buyers after 21 quiet days, regular after 35, light after 75.
2. Score people at the moment they become at risk, for example 8 quiet days for heavy buyers.
3. Train a gradient boosted model on recency, falling frequency, service problems and browsing.
4. Send people with a bad recent order to care, not marketing.
5. Try a free nudge first, then a coupon, with a cap of one in 60 days.
6. Keep a group with no contact, and read results at 30, 60 and 90 days.

## What we found
These are assumed results.
The top 40 percent by expected value are targeted, about 1.68 lakh a month. Their lapse rate falls about 7 points, keeping about 1.4 lakh more customers a year, worth about 10.8 crore. Cost is about 4.3 crore, so net is about plus 6.5 crore at full effect.
Plan on an improvement of about 7 crore against today, which means ending near plus 4 crore. The review corrected the case, which had called that a 7 crore gain.

## What the business should do
Launch with the holdout from day one. Start with the simple habit based rule, then add the model. Watch for customers waiting for coupons.

## Limits
A risk score does not say who will change because of the offer. That needs randomised data. Seasons such as hostel holidays look like leaving.

## Likely questions
Q: Why not one 30 day rule?
A: A daily milk buyer is lost long before 30 days. A rare buyer is normal at 30.

Q: Why not send the coupon to the highest risk people?
A: Some will leave anyway and some would return anyway. We need risk, value, cost and response.

Q: Why keep a holdout?
A: It is the only way to see who came back because of us.

Q: Why not a survival model?
A: It is a good second view that gives time to return. It is harder to explain, so boosted trees come first.

Q: Why is redemption rate misleading?
A: A high rate can mean we paid people who would have ordered anyway.

Q: What is coupon training?
A: Customers learn to wait for a discount before ordering.

Q: What about privacy?
A: Message only people who opted in, and use no sensitive guesses.

Q: What about new customers?
A: They have too little history. The new customer flow handles them.

## Words explained
Lapse: stopping for good, by the rule used.
At risk point: the quiet period that triggers a score.
Holdout: a group left alone for comparison.
Incremental: caused by our action.
Uplift: the change in behaviour from an offer.
AUC: how well a model ranks leavers above stayers.
