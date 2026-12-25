# Predicting which new customers will be valuable
Source: ml_industry_case_studies/qcommerce/39_qcommerce_new_user_conversion_early_ltv.md

## In 30 seconds
The company pays for app installs, but it really wants customers who keep ordering. The plan predicts each new customer's 90 day value from the first week, so ad spend and first order offers can follow value. The case plans on about 7 crore rupees a year.

## The business problem
Jhatpat is a made up company with about 9 lakh installs a month. About 36 percent order within a week. Total cost to win a customer is about 314 rupees, while 90 day margin is about 298. About 45 percent never reorder, and the top 10 percent give about half the value.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use acquisition channel, first basket, first week activity, delivery experience, store area and consent flags.

## How we solved it
1. Use three scores: chance of first order, value on day 0, and a better value score on day 7.
2. Define value as margin after discounts, delivery and refunds, not sales.
3. Use two parts: the chance of any repeat, times the value if they repeat.
4. Cap huge buyers and keep bulk resellers apart.
5. Check that predicted totals match actual totals for each channel.
6. Send only grouped value levels to ad platforms, with consent.
7. Prove the gain with holdout tests.

## What we found
These are targets and assumptions.
Better bidding lifts 90 day value about 6 percent, about 7 crore. A smaller offer of 50 rupees for the likeliest 20 percent saves about 3.1 crore net. The gross is about 10 crore, and about 7 crore is planned.

## What the business should do
Start with a simple table of value by channel, city and basket size. Ship the model only if it beats it. Test bids between paired campaigns and offers between users.

## Limits
True labels arrive 90 days late. New channels have no history. High value does not mean the marketing caused it.

## Likely questions
Q: Why two parts instead of one regression?
A: Almost half have no repeat and a few are huge. Splitting handles the zeros and the long tail.

Q: Why not minimise squared error on value?
A: It chases a few big buyers and predicts much the same for everyone else.

Q: Why not wait for real 90 day numbers?
A: The money is already spent. Early scores are checked against real values later.

Q: Why check calibration by channel?
A: Budgets are set per channel. A good average can hide one channel that is far too high.

Q: Why not a probability model for repeat buying?
A: It is a strong benchmark, but it does not use the rich first week signals.

Q: Is cutting the offer risky?
A: Yes. So some similar users keep 100 rupees, and we compare.

Q: What is the smearing correction?
A: Predicting in log form and converting back gives too low an average. The correction scales it back up.

Q: What data goes to ad platforms?
A: Only a value level, for people who agreed.

## Words explained
Lifetime value: the margin a customer brings over a period.
CPI: cost per install.
Cohort: customers who joined in the same period.
Calibration: predicted totals match actual totals.
Decile lift: how much better the top tenth is than average.
Proxy: an early stand in for a late result.
