# Choosing the interest rate for each borrower
Source: ml_industry_case_studies/finance/13_finance_risk_based_loan_pricing.md

## In 30 seconds
A lender uses only four interest rates by credit score. The plan picks a rate for each approved person, based on cost, risk and how likely they are to accept. Profit per offer is expected to rise about 8 percent, around 5.8 crore rupees a year.

## The business problem
The company is RupeeWise Finance, which is made up. It makes about 40,000 approved offers a month and about a quarter are accepted. Each offer is worth about 1,500 rupees in lifetime profit. Customers differ a lot inside one score band.

## The data
This is a written case study with teaching numbers, not real data.
The imagined data is about 4.8 lakh offers a year with about 1.2 lakh accepted. Only a few rates have been tried, so there is little price variation.

## How we solved it
1. Estimate the chance of default and the loss if it happens.
2. Model the chance of accepting at each rate.
3. Include adverse selection: at higher rates, the people who accept are riskier.
4. Compute expected profit per offer at each rate and pick the best inside the board's limits.
5. Randomly vary rates within one point for 5 percent of offers to learn true price sensitivity.
6. Keep a group on the old bands for comparison.
7. Check that rate gaps are explained by cost and risk, not by protected traits.

## What we found
In the worked example, ignoring adverse selection suggests 21 percent interest. Counting it, the best rate is about 18 percent, earning about 1,764 rupees per offer against 1,512 at 21 percent. The profit curve is flat from 17 to 19 percent. Across the book, profit per offer rises from about 1,500 to 1,620 rupees.

## What the business should do
Use cost plus pricing as the anchor and let the model move within a set band. Cut rates only where customers are sensitive to price. Explain the rate and all charges before the customer accepts.

## Limits
The elasticity depends on the price test. Losses take one to three years to show. All figures are teaching numbers.

## Likely questions
Q: Why not charge the highest rate people accept?
A: Those people often have few choices and default more. Profit peaks at a lower rate than revenue does.

Q: Why not learn sensitivity from history?
A: With only four rates tied to score bands, price and risk are mixed up. A random test separates them.

Q: Why not just cost plus pricing?
A: It is easy to explain but ignores how customers respond. It serves as the floor.

Q: Why not bandit pricing?
A: Learning prices live raises fairness and governance risk. It could come later inside narrow bounds.

Q: Why is acceptance rate a misleading goal?
A: Cutting price raises acceptance but can lower profit.

Q: Can similar customers get different rates?
A: Yes, if cost, risk or channel differ and the gap can be explained.

Q: What if acceptance suddenly drops?
A: Check competitors, listing position and app problems before touching price.

Q: How big is the gain?
A: Modest and real, about 8 percent. Much of it comes from avoiding bad price moves.

## Words explained
Adverse selection: the riskier people are more likely to accept a high price.
Price elasticity: how much acceptance changes when price changes.
Cost of funds: what the lender pays for money.
Expected loss: chance of default times money lost.
