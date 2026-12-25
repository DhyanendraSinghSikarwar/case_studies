# Which product should the home screen show

Source: case_studies/fintech/cs20_propensity_ltv_ranking.ipynb, case_studies/fintech/data/cs20, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 20)

## In 30 seconds

A payments app has a banner on its home screen. It can show one of eight things, from recharge to personal loan. Showing what people will most likely click gives many clicks and little money. Showing what is most likely times most valuable earns far more, but needs guard rails.

## The business problem

What should each user see, and should we aim for clicks or value?

## The data

The data is simulated, built on a design PhonePe described on its tech blog. PhonePe published no impact numbers. There are about 200,000 users and eight categories.

## How we solved it

1. We built two models for each category: first time use, and repeat use. They behave differently.
2. We estimated the twelve month value of a conversion in each category.
3. We ranked categories by chance times value.
4. We ran a simulated experiment comparing random, popular unused category, click ranking and value ranking.
5. We checked guard rails: enough conversions, enough new categories, and no single category dominating.
6. We added small bonuses to fix the broken guard rails.

## What we found

Ranking by chance alone converted 61 percent but made only about 10 rupees per user. Ranking by chance times value converted only about 6 percent but made about 43 rupees, about 4.6 times the old popular category rule.

But it broke two guard rails. It converted less than a random banner, which got about 17 percent. And it brought few new categories.

Adding 50 rupees for any conversion and 100 rupees for a new category fixed the guard rails. It gave about 27.5 percent conversion and about 36.6 rupees per user. New categories reached 5.5 percent, above random but well below the old rule's 15.7 percent. A bigger new category bonus of 200 rupees reached 11 percent, for about 3 rupees less.

For one crore users in one cycle, this is about 27 crore rupees of extra twelve month margin over the old rule.

## What the business should do

Rank by chance times value, with the bonuses, and let business leaders choose the bonus sizes. Test it live against the old rule with at least 20,000 users in each group. Keep 5 percent of traffic random for learning. Filter loans and insurance to suitable users, and count expected credit losses.

## Limits

The data and values are simulated. Value estimates are uncertain where few people convert. The bonus sizes were chosen on the same simulated users, so a live test must confirm them.

## Likely questions

Q: Why not just maximise clicks?
A: Clicks favour things people already do, such as recharge, which earn little.

Q: What is lifetime value here?
A: The margin a user brings over twelve months after converting in that category.

Q: Why separate new and repeat models?
A: Someone who already uses a product behaves very differently from a first time user.

Q: Why not use gradient boosting?
A: It did worse than logistic regression in all eight categories. There were too few conversions for it to learn from.

Q: Why does calibration matter?
A: The chance is multiplied by rupees. If chances are wrong, the ranking is wrong.

Q: Does value ranking always beat click ranking?
A: On revenue, yes here. On bringing new categories, pure value ranking did not. It needed the bonus.

Q: Why keep a random share of traffic?
A: It gives unbiased data for retraining and catches things the model never shows.

Q: Is it fair to push loans because they are valuable?
A: Only to suitable users. Apply eligibility filters and count losses before ranking.

## Words explained

Masthead: the large banner at the top of the home screen.
Propensity: the chance a user takes the action.
Expected value: chance times value.
Guard rail: a limit a new rule must not break.
Categories per customer: how many different services one person uses.
