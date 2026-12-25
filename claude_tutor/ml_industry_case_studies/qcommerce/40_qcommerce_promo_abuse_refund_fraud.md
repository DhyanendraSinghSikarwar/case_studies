# Stopping coupon abuse and false refund claims
Source: ml_industry_case_studies/qcommerce/40_qcommerce_promo_abuse_refund_fraud.md

## In 30 seconds
Some people open many accounts for new user offers, or claim items are missing when they were not. Strict rules catch some but upset honest customers. The plan compares each claim with what is normal for that store, and uses the mildest action that works. The case plans on about 3.5 crore rupees a year of gain.

## The business problem
Jhatpat is a made up company. Total abuse is estimated at about 13 crore rupees a year. Current rules stop about 3.2 crore but wrongly act on about 31,000 honest customers, costing about 4.9 crore. So the rules lose money.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use account, device, address and payment links, claim history, pick scans and weights, store error rates, and a random audit of 1 percent of unflagged claims.

## How we solved it
1. Work out expected claims by store, item and hour. Only the excess counts against a customer.
2. Link accounts on two or more strong signals. A shared hostel address is not enough.
3. Train a gradient boosted model using review labels and the random audit.
4. Choose actions by cost: approve, ask for a photo, warn, limit, or block after human review.
5. Offer an appeal within 48 hours.
6. Keep the checkout safe: if the service is slow, only log, never block.

## What we found
These are targets and assumptions.
Prevented abuse rises to about 7 crore. Wrongly actioned customers fall to about 18,000. Net is about plus 3.3 crore, a swing of about 5 crore from today. The case plans on 70 percent of the swing, about 3.5 crore.

## What the business should do
Start with expected claims and strict linking rules. Test by linked group against the old rules. Read results over 12 weeks, because abusers adapt.

## Limits
Labels are biased toward what old rules caught. Devices and addresses can be changed. Harm to honest customers is an estimate.

## Likely questions
Q: Why not block everyone with many refunds?
A: Many are in stores that often miss items, so the fault is ours.

Q: Why not a graph neural network?
A: It is heavy, hard to explain and can link innocent people. Weighted links come first.

Q: Why not judge by AUC?
A: It can look high while the top flags still include honest heavy claimers. We check precision where we act.

Q: Why is a random audit needed?
A: Without it we only see what old rules flagged.

Q: Why not use pin code as a signal?
A: It can stand in for income or community, which is unfair.

Q: What if abusers change tricks?
A: Use several signals, vary thresholds, keep rules private and watch for new linked accounts.

Q: Are honest refunds slower?
A: No. Low risk claims are still instant.

Q: What is shrinkage here?
A: With few orders, a customer's rate is pulled towards the normal rate, so one bad week does not condemn them.

## Words explained
Multi account abuse: one person using many accounts.
Serial refunder: someone who claims far more than expected.
Graph: accounts joined by shared things.
Hub: something many accounts share, like a hostel address.
Precision: share of actions that were justified.
Displacement: abuse moving to a new route.
