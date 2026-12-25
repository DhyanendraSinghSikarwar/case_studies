# Setting delivery, handling and small cart fees
Source: ml_industry_case_studies/qcommerce/42_qcommerce_delivery_fee_optimisation.md

## In 30 seconds
Fees are set once a quarter and are the same for everyone. The plan uses controlled tests to learn how fees change buying, then sets them where profit improves without losing customers. The case expects about 11 crore rupees a year, with a wide range.

## The business problem
Jhatpat is a made up company. It charges 20 rupees on carts below 99, 25 rupees delivery below 199, 5 rupees handling on every order and 12 rupees in rain or peak on about 12 percent of orders. Fees bring about 115 crore a year. Many carts sit just above 199, and people complain about fees appearing late.

## The data
This is a written case study with teaching numbers. No data or experiment is run.
It would use the fee each customer saw, whether they ordered, basket value, history, rain and rider supply, and orders in the next 28 and 90 days.

## How we solved it
1. Treat it as a cause and effect question. Fees were high at peak times, so old data would say higher fees raise orders.
2. Randomise fees by user within each city.
3. Measure net money per cart session: item margin plus fees, minus delivery costs and late order costs.
4. Keep 3 percent of users on old fees for 90 days, to see the long run effect.
5. Estimate effects by segment with a causal forest.
6. Set approved fee tiers per segment and zone. Show the total at the cart, and never use income or similar signals.
7. If the fee service fails, charge the standard fees.

## What we found
These are targets and assumptions.
Raising one fee by 5 rupees for less sensitive users adds about 2.4 crore. A better targeted rain fee adds about 2.9 crore, and the review notes this one is an upper estimate. Moving the free delivery line from 199 to 249 in three cities adds about 6 crore. Total is about 11.3 crore.

## What the business should do
Test in steps of 5, 25 and 50 percent of users. Agree rules with legal first. Judge by money per cart plus later orders, not by fee income.

## Limits
Long run effects take months. A high fee may push people to another app. Small segments have too little data.

## Likely questions
Q: Why not raise every fee by 5 rupees?
A: Some customers would leave. Tests show where it is safe.

Q: Why not fit a model on past fees and conversion?
A: Fees moved with weather and time, so the model confuses them with the effect of the fee.

Q: Why not reinforcement learning?
A: Long run effects are hard to learn and the risk is high.

Q: Is a free delivery nudge always good?
A: No. At 22 percent margin, the added items must be worth about 114 rupees to cover a 25 rupee waived fee.

Q: Why not use the cart just below and just above 199?
A: People add small items to cross the line, so the two groups are not alike.

Q: Why randomise by user and not by session?
A: A person seeing two different fees would be confused and would spoil the test.

Q: Why the 90 day holdout?
A: Customers may order less next month, which a two week test misses.

Q: What is a dark pattern here?
A: Showing fees only at the last step to stop people leaving.

## Words explained
Elasticity: how strongly buying reacts to price.
Threshold: the cart value where delivery becomes free.
Bunching: carts piling up just above the threshold.
Causal forest: a tree method that estimates different effects for different people.
Holdout: users left on the old setup.
Net contribution: money left after the direct costs.
