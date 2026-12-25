# Spotting cash on delivery orders that will come back

Source: case_studies/ecommerce/cs25_cod_rto_prediction.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 25). Data folder: case_studies/ecommerce/data/cs25.

## In 30 seconds
Some cash on delivery orders are refused and sent back. We predict which ones at checkout. History data works well and public social profile data adds a little.

## The business problem
A returned order costs delivery both ways. A false alarm annoys a good customer, so the model must be careful.

## The data
The data is simulated: 40,000 orders with a hidden risk, about 32 percent returned. It follows a study by Flipkart and two Indian institutes, whose data is private.

## How we solved it
1. We build features from each buyer's order history.
2. We try logistic regression, random forest and gradient boosting.
3. We limit flags so that only about 3 percent of good orders are disturbed.
4. We add features from a matched public social profile, only for strong matches.
5. We train with a random group that was never blocked, so labels stay honest.
6. We check calibration and fairness, and put a rupee value on it.

## What we found
With history alone the ranking score was 0.79. With social features it was 0.81. At the 3 percent limit, the full model caught 26 percent of returns and about 82 percent of its flags were correct.

The gain from social data was bigger for people with little history. Matches at our chosen strictness were right 98 percent of the time.

A model trained only on the old system's logs looked similar in ranking but flagged more good orders than planned.

The assumed saving is about 24.7 crore rupees a year. A pure cost rule showed 64.6 crore but flagged 63 percent of all orders, which is not acceptable.

## What the business should do
Start with the history model and the 3 percent limit. Add social data only after legal and privacy review. Keep a random 5 percent untouched and run a live nudge test.

## Limits
Data is simulated, and our catch rate is lower than the paper's. Calibration was not perfect and false alarm rates differed between job groups. The saving rests on assumed cost and how well the nudge works.

## Likely questions
Q: Why not block all risky orders?
A: You lose good sales and upset customers. A gentle nudge to prepay is safer.

Q: Why cap false alarms?
A: It protects good customers. Without a cap, the cheapest rule flags most orders.

Q: Why not deep learning?
A: With this tabular data, boosted trees are strong and easier to explain.

Q: Is using social data ethical?
A: It raises privacy and consent questions. It should pass legal review, and the gain is small.

Q: Why keep a random holdout?
A: Blocked orders never show their result, so the model would learn from a biased sample.

Q: Why not use accuracy?
A: Most orders are not returned, so accuracy can look high while catching little.

Q: Is the model fair?
A: False alarms ranged from 1.4 to 4.2 percent across job groups. No single pair was clearly different, but it needs watching.

Q: How is it tested live?
A: Nudge some flagged orders and not others. About 764 orders can detect a 35 percent cut in returns.

## Words explained
RTO: return to origin, when an order comes back.
Recall: the share of real returns we catch.
Precision: the share of our flags that are right.
False positive rate: the share of good orders wrongly flagged.
Holdout: orders we do not act on, to see what really happens.
