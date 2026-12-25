# Which insurance customers will not renew
Source: ml_industry_case_studies/finance/29_finance_insurance_renewal_persistency.md

## In 30 seconds
One in five new policies lapses before the second year. A model ranks policies so reminders, auto payment nudges and calls go where they matter. Raising renewal from 80 to 82 percent protects about 36 crore rupees of premium a year.

## The business problem
The company is Suraksha Life, which is made up. It sells about 5 lakh policies a year with average premium of 36,000 rupees. About 1 lakh lapse, losing about 360 crore of second year premium.

## The data
This is a written case study with teaching numbers, not real data.
Three years give about 15 lakh policies at first renewal and about 3 lakh lapses.

## How we solved it
1. Define lapse as unpaid by the end of the grace period.
2. Score 60 days before the due date, then again later.
3. Use payment method, first year payment behaviour, premium against income and sales quality signals.
4. Use boosting, with a monthly survival model for timing.
5. Test on later policy groups and keep each agent on one side.
6. Call high risk high value customers, nudge medium ones, remind the rest.
7. Keep a random group without extra outreach.

## What we found
These are planned figures. Calls to the top fifth save about 8,000 policies and auto payment about 2,000. That is about 36 crore of premium. Cost is about 1.4 crore. In margin terms, about 4.3 crore before cost and 2.9 crore after, in the first renewal year.

## What the business should do
Push auto payment. Send sales quality warnings to compliance. Use fixed, approved call scripts.

## Limits
Recent policies are not mature. The effect of calls is assumed until tested. All figures are teaching numbers.

## Likely questions
Q: Why not call everyone?
A: Calls cost about 90 rupees and many would renew anyway.

Q: Is it not just about the agent?
A: Agents matter, but payment method and past payments matter too.

Q: Why not a random split?
A: The model would learn agents and campaigns and look too good.

Q: Why not Cox regression?
A: It is used for comparison. Monthly hazard models are easier to run.

Q: Why not uplift modelling?
A: It needs randomised outreach data first.

Q: Why is accuracy useless?
A: Saying nobody lapses is 80 percent accurate.

Q: Will agents feel watched?
A: Agent views are for coaching with human review, not automatic penalties.

Q: What if a customer always pays late in grace?
A: Do not call it lapse. Send a reminder earlier.

## Words explained
Persistency: share of policies still paid.
Grace period: extra time to pay after the due date.
Lapse: policy stops because premium was not paid.
Mis-selling: selling something unsuitable or not understood.
