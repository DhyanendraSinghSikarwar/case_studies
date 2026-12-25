# Choosing each customer's credit card limit
Source: ml_industry_case_studies/finance/11_finance_credit_card_limit_assignment.md

## In 30 seconds
A card bank gives the same limit to everyone in an income and score band. The plan is to estimate, for each customer and each possible limit, the spend, the unpaid balance and the chance of default. Then pick the limit with the most profit inside risk rules. The expected gain is about 10 crore rupees a year.

## The business problem
The company is NovaCard Bank, which is made up. It has 20 lakh cards and an average limit of 90,000 rupees. Credit losses are about 173 crore rupees a year. Today's yearly increase programme earns only about 3 crore.

## The data
This is a written case study with teaching numbers, not real data.
The imagined history is about 7.2 crore account months of spend, balance, payment and bureau information.

## How we solved it
1. Treat the limit as a decision, because the customer reacts to it.
2. Build three models: default within 12 months, spend, and unpaid balance.
3. Estimate the profit at each possible limit: card fees plus interest, minus expected loss.
4. Add caps: income multiples, total borrowing with other lenders, and a loss budget.
5. Run a randomised test giving 0, 15 or 30 percent increases, so we know that higher limits cause more spend.
6. Get the customer's consent before raising any limit.
7. Stress test with higher default rates and lower incomes.

## What we found
These are planned figures. For one account moving from 1 lakh to 1.5 lakh, extra revenue is about 1,500 rupees and extra expected loss about 950, a net gain of about 550. Across 2.5 lakh approved increases that is about 13.7 crore a year, against 3 crore today. After a haircut for uncertainty, plan on about 10 crore more.

## What the business should do
Keep the old grid as a ceiling. Test on 20 percent of customers with a control group. Stop if delinquency in the increased group rises clearly above the control.

## Limits
History is biased because good customers already got higher limits, so the test is essential. The worked example assumes the customer accepts, and capital cost is still to be deducted. All figures are teaching numbers.

## Likely questions
Q: Why not give everyone a higher limit, since it drives spending?
A: It also raises the loss when someone defaults. For some people the extra loss is larger than the extra income.

Q: Why not just a default score?
A: A score ranks people. It does not say how behaviour changes when the limit changes.

Q: Why not reinforcement learning?
A: It is hard to govern and audit. Models plus an optimiser are clearer.

Q: What is the warning sign for no increase?
A: Using almost the whole limit and paying only the minimum for months. That suggests stress.

Q: What about festival spending?
A: Compare with the same month last year, and offer a temporary limit that expires.

Q: Why must the default model be well calibrated?
A: The profit formula multiplies the probability by money, so a biased probability gives a biased loss.

Q: What if a customer says no?
A: Record it and do not ask again for six months.

Q: What if the economy turns?
A: Raise a stress multiplier on default risk and the optimiser tightens limits.

## Words explained
Utilisation: the share of the limit in use.
Interchange: a fee the merchant's side pays on each card purchase.
Exposure at default: how much is owed when default happens.
Calibration: predicted probabilities match what happens.
