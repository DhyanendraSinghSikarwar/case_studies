# Suggesting add ons on the cart page
Source: ml_industry_case_studies/qcommerce/32_qcommerce_cart_addon_recommendation.md

## In 30 seconds
The cart page shows six "forgot something" items. Today it shows best sellers, so many add ons would have been bought anyway. The plan ranks items by the extra money they create, and measures that against shoppers who see no suggestions. The target is about 8.7 crore rupees a year, or about 6 crore to be cautious.

## The business problem
Jhatpat is a made up company with about 3 lakh orders a day. About 14 percent of orders accept an add on worth about 55 rupees. Only about 45 percent of those are truly extra. So today the strip creates about 3.47 rupees per order. The target is about 7.44 rupees.

## The data
This is a written case study with teaching numbers. No data or experiment is run.
It would use cart contents, past orders, user history, product details, stock, weather and time, and a permanent group that never sees the strip.

## How we solved it
1. Choose the right goal: extra margin because the strip was shown, not taps.
2. Find candidates that go together, using a score that discounts items popular everywhere. It is called normalised PMI.
3. Remove substitutes, such as a second milk, plus out of stock and age restricted items.
4. Build training examples at every step of a growing cart, because at serving time the cart is only half full.
5. Rank with a small gradient boosted model using cart fit, restock timing, price fit, margin and context.
6. Add limits, such as how often one item or sugary items may appear, and one slot for new products.
7. Cache candidates for speed, with a simple fallback.

## What we found
These are targets, not measured results.
The target is a 20 percent attach rate, 62 rupee add ons and 60 percent truly extra. That gains about 3.97 rupees per order. Across about 11 crore orders, that is 43.5 crore rupees of extra sales and about 8.7 crore of margin. At 70 percent of target it is about 6 crore.

## What the business should do
First compare against the simple "goes together" baseline. Keep a 10 percent holdout forever. Test by user for 3 weeks. Watch cart abandonment and complaints.

## Limits
The extra value is small per order and needs a large test to see. Position affects taps. New products have no history. Pushy suggestions can damage trust.

## Likely questions
Q: Why not predict which item will be tapped?
A: People tap things they already meant to buy. That gives nothing extra.

Q: Why keep a holdout when it loses sales?
A: It costs about a tenth of the add on gain, and it is the only way to know what is real.

Q: Why not the best sellers?
A: Milk and bread go with everything, so they look strong but add little.

Q: Why not a transformer model on the session?
A: Sessions are short, about 8 to 10 items, so the gain is small and serving is heavier.

Q: Why not an uplift model at once?
A: It targets the right thing but needs randomised data and volume. It comes as a second step.

Q: Why is testing on the final basket wrong?
A: The model would see items the customer had not added yet. The score would look better than real life.

Q: How are substitutes avoided?
A: Each product has a function group. We do not suggest from a group already in the cart.

Q: What about brands that pay for slots?
A: They get clearly labelled fixed slots. The relevance model does not see the payment flag.

## Words explained
Attach rate: share of orders that accept at least one add on.
Incremental: extra, would not have happened otherwise.
Holdout: a group that does not get the feature.
Complement: goes well together.
Substitute: used instead of the other.
Cold start: a new item with no history.
