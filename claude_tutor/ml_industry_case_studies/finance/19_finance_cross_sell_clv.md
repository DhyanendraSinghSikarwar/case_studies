# Choosing the next product to offer a bank customer
Source: ml_industry_case_studies/finance/19_finance_cross_sell_clv.md

## In 30 seconds
A bank blasts offers to large lists. Instead, pick at most one offer per person, based on the chance of buying and the profit it brings. With the same contacts, sales are expected to rise from about 8,000 to 19,000 a month.

## The business problem
The company is Kaveri Bank, which is made up. About 52 lakh customers can lawfully be contacted. It makes 10 lakh contacts a month at about 6 rupees each. Only 0.8 percent buy, and some people get several offers in a week.

## The data
This is a written case study with teaching numbers, not real data.
Eighteen months of campaigns give about 1.8 crore contact records and 1.4 lakh purchases.

## How we solved it
1. For six products, estimate the chance of buying within 30 days.
2. Estimate each sale's three year profit in today's money.
3. Subtract money merely moved from the bank's own other products.
4. Multiply chance by value and pick the best offer, or none.
5. Apply consent, do not disturb rules, eligibility and contact limits.
6. Keep a group with no contact to see who would have bought anyway.
7. Test on later months.

## What we found
These are targets. Conversion moves from 0.8 to about 1.9 percent, 11,000 extra sales a month. At 4,500 rupees each that is about 59 crore a year. Removing 20 percent moved from other products leaves about 47 crore, or about 45 crore after build and run cost.

## What the business should do
Cap contacts at two a month. Rank by value, not only by chance. Watch opt outs and complaints after every wave.

## Limits
Three year value is estimated early, so it is uncertain. The figures assume the planned conversion is achieved. All figures are teaching numbers.

## Likely questions
Q: Why not offer the product most likely to be bought?
A: A likely product may earn little. Expected profit weighs both.

Q: Why not one campaign per product as before?
A: It repeats contacts and ignores which offer suits each person.

Q: Why not uplift modelling?
A: It needs a randomised group first. It is a good next step.

Q: Why not bandits or reinforcement learning?
A: They are complex to set up and govern at this stage.

Q: What is cannibalisation?
A: A new sale that takes money from another product of the same bank.

Q: How do you handle a new product?
A: Borrow a similar model or run a small random pilot first.

Q: What about risky borrowers?
A: Apply credit checks and subtract expected loss before ranking.

Q: How do you know the lift is real?
A: Compare with the no contact group.

## Words explained
Propensity: the chance of buying if offered.
Customer lifetime value: total profit expected over time.
Next best product: the single best offer now.
DND: the do not disturb registry.
