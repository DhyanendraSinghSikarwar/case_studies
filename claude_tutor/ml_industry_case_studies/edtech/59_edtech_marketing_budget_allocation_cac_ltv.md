# Spending the marketing budget where it really works
Source: ml_industry_case_studies/edtech/59_edtech_marketing_budget_allocation_cac_ltv.md

## In 30 seconds
The company gives credit to the last ad clicked, which flatters Google. Tests that switch spend down in some cities show what each channel truly causes. A model then moves money toward the channels that add enrolments, with the same total budget.

## The business problem
The company is VidyaVista, which is made up. It spends about 18 crore rupees a month across Meta, Google, YouTube, influencers and partnerships. Last click reports 9,000 enrolments. Much of Google's credit comes from people searching the company name, who may have come anyway.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data covers spend, clicks, leads, payments, calendar events and prices. There are only 87 weeks of reliable channel history. About 28 percent of conversions have no tracked click.

## How we solved it
1. Run geo holdout tests: reduce a channel in some city groups and compare with matched ones.
2. Build a marketing mix model, which links weekly enrolments to spend, with delayed and fading effects.
3. Anchor the model to the test results.
4. Predict each lead's two year value early.
5. Move money in small steps, at most 15 percent per channel per month.
6. Keep checking with new tests.

## What we found
These are the case's assumed test results.
Only 5,000 of the 9,000 enrolments are truly caused by ads. The real cost per extra enrolment is about 36,000 rupees. Two year value per enrolment is about 36,200, so marketing only just breaks even. Shifting 3 crore a month adds about 315 enrolments a month, worth about 21 crore a year of two year value.
One caution: the extra YouTube money returns less than it costs, about 1.56 crore back for 1.8 crore spent. It still beats brand search, but spending less overall is worth considering.

## What the business should do
Cut brand search and weaker spend in steps, add to partnerships and test each move. Report ranges, not single numbers. Send only consented data to ad platforms. Phase the change over about five months.

## Limits
History is short and channels rise together in exam season. Two year value must be projected, because no lead is that old yet. Adding to partnerships goes beyond the spend levels seen so far.

## Likely questions
Q: Why not trust the ad platforms' numbers?
A: Each platform claims credit for any sale it touched. Added up, they exceed real enrolments.

Q: Why not just last click?
A: It shows where credit lands, not what caused the sale.

Q: Why not the mix model alone?
A: With 87 weeks it can be very wrong. Experiments keep it honest.

Q: Why is marginal cost different from average cost?
A: Each extra rupee brings fewer new buyers. The next enrolment costs more than the average one.

Q: Is an experiment expensive?
A: Holding back Meta in a fifth of regions saves about 1.4 crore and loses about 1.24 crore of value. It is nearly free.

Q: Why not track individual paths with deep learning?
A: Privacy rules and phone settings hide many paths, so that data is fading.

Q: Why not minimise cost per lead?
A: A cheap lead may never buy or renew. Value matters, not just cost.

Q: Could value bidding exclude small towns?
A: It could. So we set a floor, keep some exploration and check reach.

## Words explained
CAC: the cost to win one customer.
LTV: what a customer brings over time, here two years of margin.
Incremental: would not have happened without the ad.
Adstock: an ad's effect carrying into later weeks.
Saturation: more spend giving less extra each time.
