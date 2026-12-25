# Spotting riders who may stop working, to help them
Source: ml_industry_case_studies/qcommerce/48_qcommerce_rider_attrition.md

## In 30 seconds
Many riders stop working each month and replacing them is costly. The plan finds those at risk and offers help, never punishment. The case expects about 2.5 crore rupees a year.

## The business problem
Jhatpat is a made up company with about 48,000 active riders. About 11 percent drop out each month. Replacing one costs about 7,000 rupees, about 44 crore a year. About 38 percent of leavers go in their first 30 days.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use earnings, bonuses missed, shifts, payout disputes, support tickets and joining group. No off duty tracking or social media.

## How we solved it
1. Define leaving as 14 days with no delivery.
2. Remove riders the company itself removed, since that is a different problem.
3. Study joining groups to see when people leave.
4. Predict leaving in the next 21 days with boosted trees.
5. Show support staff plain reasons, not scores.
6. Offer a call, a payment fix or better slots.
7. Test with a random group that is not contacted, after an ethics review.

## What we found
These are targets and assumptions.
Supporting 5,000 flagged riders a month costs about 7.5 lakh. If 400 more stay, that saves about 28 lakh, so about 2.5 crore a year net. Monthly leaving falls from 11 to about 10.2 percent.

## What the business should do
Write down that the score is only for support. Fix the first 14 days of onboarding too.

## Limits
Work for other apps is invisible. The 8 point drop is assumed. Festivals can look like leaving.

## Likely questions
Q: Why not raise incentives for everyone?
A: It costs far more, and most riders would have stayed.

Q: Why not use days since last delivery?
A: It is almost the same thing as the answer. That is leakage.

Q: Why not a deep sequence model?
A: It is hard to explain to field staff and not needed here.

Q: Why survival analysis?
A: Many riders are still active, so their final length is unknown.

Q: Why not use accuracy?
A: Saying nobody leaves is already about 89 percent right.

Q: When is a 600 rupee bonus worth it?
A: When it lowers the chance of leaving by at least 8.6 points.

Q: Can the score reduce a rider's orders?
A: No. That is blocked and audited.

Q: What if a rider goes home for a festival?
A: Use a festival calendar and treat approved leave as unknown, not leaving.

## Words explained
Attrition: people leaving.
Censoring: not yet knowing when someone will leave.
Cohort: people who joined at the same time.
Hazard: the chance of leaving at a point in time.
Lift: how much better the top list is than picking at random.
Firewall: a rule that keeps the score away from pay and order systems.
