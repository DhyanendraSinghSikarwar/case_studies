# Choosing a replacement when an item is missing
Source: ml_industry_case_studies/qcommerce/41_qcommerce_item_substitution.md

## In 30 seconds
A picker cannot find an item after the order is paid. Today a simple rule suggests a replacement, and only 38 percent accept it. The plan blocks unsafe choices first, ranks the rest by acceptance, and refunds when nothing is good enough. The case expects about 3.5 crore rupees a year.

## The business problem
Jhatpat is a made up company. About 15,000 orders a day miss at least one item. Of offered replacements, 38 percent are accepted, 27 percent rejected and 35 percent get no reply within 60 seconds. The targets are 50 percent accepted and 18 percent rejected.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use item details, store stock, past accepted replacements, customer habits, the rest of the basket and margins.

## How we solved it
1. Apply hard rules: same diet mark, no new allergens, similar size, price limit, in stock.
2. Never charge more than the original price or the printed maximum.
3. Predict acceptance with a gradient boosted model.
4. Offer only if the expected value beats a refund.
5. Show a random other safe candidate in about 5 percent of cases, to learn without bias.
6. Treat no reply as unknown, not as rejection.
7. Fall back to a simple table if the model is slow.

## What we found
These are targets and assumptions.
Extra accepted lines add about 1.2 crore of margin. Fewer rejections save about 1.7 crore. Better repeat buying adds about 0.6 crore. Total is about 3.5 crore.
The review corrected the case's 5.4 crore. It had counted a retention gain on far more orders than actually change outcome.

## What the business should do
Run silently for 2 weeks, then test half of orders for 2 weeks. Keep hard rule violations at zero.

## Limits
Logs only show what the old rule offered. Product details can be wrong. The candidate may also be missing from the shelf.

## Likely questions
Q: Why not let the model learn the safety rules?
A: It will not learn them reliably, and one vegetarian mistake destroys trust. Rules are coded.

Q: Why not rank by margin?
A: It wins this week and loses customers later. Margin only breaks near ties.

Q: Why is plain AUC on logs misleading?
A: It measures agreement with what the old rule showed.

Q: Why show random candidates?
A: It tells us how people react to items the rule would never offer.

Q: Why not a large language model?
A: It is slow and costly at the picking screen. Use it only to check offline.

Q: When do we refund instead?
A: When the chance of acceptance is too low to cover the cost of a rejection, about 40 rupees.

Q: What about a brand new item?
A: Use similarity of name and picture, then learn from exploration.

Q: Why not use one minus acceptance as rejection?
A: Many people do not reply, so rejection is its own probability.

## Words explained
Hard rule: a limit that is never broken.
Selection bias: we only see results for what we chose to show.
Inverse propensity weighting: giving more weight to rarely shown choices.
Exploration slice: a small share used to try other options.
Embedding: numbers that capture what an item is like.
Expected value: average gain across possible outcomes.
