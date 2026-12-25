# How much discount to give, and on what
Source: ml_industry_case_studies/qcommerce/07_qcommerce_dynamic_discount_optimization.md

## In 30 seconds
The company spends about 110 crore rupees a year on its own discounts. About a third goes to people who would have bought anyway. The plan is to measure what a discount really changes, then pick discounts that earn the most within the same budget. The case expects about 24 crore rupees a year.

## The business problem
Jhatpat is a made up quick commerce company with 320 dark stores. Managers set discounts with simple rules, once a week. Today each rupee of discount adds about 40 paise of extra margin. The target is about 58 paise. In India, goods cannot be sold above the printed maximum retail price, so the decision is only how big a discount to give.

## The data
This is a written case study with teaching numbers. No data or code is run.
It would use sales, price, discount and cost per item per store per day, rival prices, stock, shelf life, baskets and past experiments. Most items have seen only 3 to 6 discount levels.

## How we solved it
1. Notice the trap. Discounts often run on festivals and on trending items. So a plain model credits the discount with sales it did not cause.
2. Run a randomised price test. For example, 40 stores and 200 items for 6 weeks, with discounts switched at random by store and day.
3. Keep some stores on one level for longer, to see whether people just stock up early.
4. Estimate price elasticity. That is how strongly units respond to price. The main method is double machine learning, which first removes the effect of other causes.
5. Pool sparse items with similar items and stores, so estimates are stable.
6. Look at the whole category and basket, because one discount can steal from a neighbour or bring extra items.
7. Choose discounts with an optimiser under rules: budget cap, margin floor, limit on daily change, never above the printed price, and never a different price for different people.
8. Handle near expiry stock with its own clearance rule.

## What we found
These are assumed results from the case.
Snacks have an elasticity of about minus 2.1, so a 10 percent price cut lifts units by about a quarter. Milk is about minus 0.4, so it barely responds. Moving discount money to responsive items lifts return from 40 to 58 paise, worth about 20 crore rupees. Better clearance adds about 4 crore.
The review added a sanity check. On one item alone, a price cut adds margin only if the margin is larger than 1 divided by the elasticity. For snacks that means about 48 percent, which is very high for groceries. So the gain must come from cutting wasted discounts, extra basket items, clearance or brand funded offers.

## What the business should do
Run the small experiment first. Then test the optimiser against manager rules in matched stores for 4 weeks, plus 2 weeks of follow up. Roll out only if return is at least 50 paise per rupee with no fall in basket size or repeat buying. Keep about 5 percent on the old rules forever, to keep measuring.

## Limits
The experiment costs some money. Rivals and festivals change how people react. Daily switching can carry over into the next day. Many items have too little price variety to learn alone.

## Likely questions
Q: Why not just predict sales with price as one input?
A: Past prices followed demand, so the model mixes up cause and effect. It can forecast well and still get the price effect wrong.

Q: What does double machine learning do?
A: One model predicts sales from the other factors, another predicts price from them. Then we relate what is left over. That leftover link is a cleaner price effect.

Q: Why not use a bandit from day one?
A: A bandit learns while selling, but it needs guardrails and a trusted starting estimate. It is a second phase.

Q: What is pull forward?
A: Shoppers buy now what they would have bought next week. So we watch sales for 14 days after the offer.

Q: Why not judge by units or revenue?
A: A deep discount raises both and can still lose money. The goal is extra margin after the discount cost.

Q: What about milk and bread as traffic drivers?
A: Their value is bringing people in. Judge them by the margin of the whole basket, not the item alone.

Q: Is it fair that stores differ?
A: Prices can differ by store, item and time. They never differ by customer.

Q: How do we know the model is right?
A: Compare its estimates with the randomised test, check that future discounts show no effect on past sales, and keep a holdout group.

## Words explained
Elasticity: percent change in units for a 1 percent change in price.
Confounding: another cause moves both price and sales.
Cannibalisation: one item's gain is another item's loss.
Halo: extra items bought in the same basket.
Markdown: a price cut to clear stock.
Holdout: a group left on the old method for comparison.
