# Early warning for loans that may get into trouble
Source: ml_industry_case_studies/finance/15_finance_portfolio_early_warning.md

## In 30 seconds
A lender usually acts after a payment is missed. This model ranks paying customers by their chance of serious delay in the next three months, leaving time to help. The expected net benefit is about 16 crore rupees a year.

## The business problem
The company is Bharat Finserv, which is made up. It has 12 lakh accounts. About 42,000 a year become bad loans, losing about 191 crore rupees. The team can call 15,000 accounts a month and send automatic messages to 60,000.

## The data
This is a written case study with teaching numbers, not real data.
The imagined history is about 4.3 crore account months: payment timing, salary credits, balances, card use and bureau data.

## How we solved it
1. Define the target as 60 days overdue between day 16 and day 90. The first 15 days are too soon to act.
2. Score only accounts that are not already late.
3. Compare against simple rules and logistic regression.
4. Use gradient boosting, with a hazard model for timing.
5. Require signals to persist, so one bad month does not cause an alert.
6. Use tiers: calls for the top group, messages for the next.
7. Suppress repeat alerts and keep a random group with no action.

## What we found
These are planned figures. The top 15,000 a month capture about 30 percent of future bad accounts, and 75,000 capture about 60 percent. Calls save about 3,150 accounts and messages about 1,000. That is about 19 crore of benefit against about 2.6 crore of cost, so about 16 crore net. Only about 1 in 5 alerted accounts would really go bad.

## What the business should do
Offer gentle help first, such as a new due date or a payment plan. Freeze credit lines only where several stress signals appear. Use the random group to learn which action works.

## Limits
The prevention rates of 25 and 8 percent are assumptions until tested. Training data always lags by three months. All figures are teaching numbers.

## Likely questions
Q: Why 90 days and not 30?
A: Thirty days leaves no time to help. Six months is too noisy.

Q: Why not alert everyone who looks risky?
A: The team can handle only so many, so we rank and cap the list.

Q: Why not a sequence model like an LSTM?
A: It is heavy and hard to audit.

Q: Why measure precision and recall at the budget?
A: Those match what the team actually does. Accuracy would be 99 percent by flagging nobody.

Q: What if layoffs hit a city?
A: The ranking still works. Recalibrate the level and keep the budget fixed.

Q: Why keep a group with no action?
A: Without it we cannot know whether outreach changed anything.

Q: What is leakage here?
A: One account appears in several overlapping windows, so all its months go on one side of the split.

Q: Will good customers be treated as defaulters?
A: Most alerted ones will not default, so the first actions are kind and helpful.

## Words explained
Early warning system: flags trouble before a missed payment.
Days past due: how late a payment is.
Hazard: the chance of trouble in each coming month, given none so far.
Holdout: a group left without action.
