# Who will fail to repay a personal loan
Source: ml_industry_case_studies/finance/01_finance_credit_default_scoring.md

## In 30 seconds
A lender gives instant personal loans and loses money when people do not repay. Today it uses a simple rule on credit score and income. A model estimates each applicant's chance of default. At the same approval rate, the bad rate is expected to fall from 7.5 percent to about 6.1 percent, saving about 13.7 crore rupees a year.

## The business problem
The company is QuickRupee Finance, which is made up. It gives loans of 50 thousand to 5 lakh rupees. It gets about 53,000 applications a month, approves about 45 percent, and lends about 1,500 crore rupees a year. About 7.5 percent of loans go 90 days overdue within a year. The lender never recovers about 65 percent of that money, so the yearly loss is about 73 crore rupees. The chief executive wants to cut the loss by 10 crore or more without approving fewer people.

## The data
This is a written case study with teaching numbers. No real data set comes with it.
The imagined data has 8.6 lakh loans with known results, and about 10.5 lakh rejected applications with no result. Inputs come from the credit bureau, bank statements and the application form.

## How we solved it
1. Define a bad loan as 90 days overdue within 12 months, because that is the regulator's language.
2. Use only information known at application time, so the model does not see the future.
3. Keep the probability model separate from the approval policy, so cut-offs can change without retraining.
4. Compare against the current rule and against the bureau score alone.
5. Build a scorecard as a benchmark, then a gradient boosting model with rules that keep the logic sensible. For example, a better bureau score never raises risk.
6. Test on later months, not a random split.
7. Give every rejected person clear reasons.
8. Use early delinquency at three months to watch new loans, since final results take a year.

## What we found
These are the case's planned results. Gini, a measure of how well the model orders good and bad borrowers, should be 0.48 or more, against about 0.38 for the bureau score alone. At 45 percent approval the bad rate is 6.1 percent instead of 7.5. That is 21 crore less defaulted money, or about 13.7 crore less loss. Or the lender could keep 7.5 percent and approve about 52 percent, which is about 230 crore more lending.

## What the business should do
Pick a point on the trade-off between growth and loss. Start with 10 percent of traffic and expand only if real results match. Check approval and bad rates across cities, ages and incomes every month.

## Limits
We never see what rejected people would have done. A small controlled approval test of borderline applicants is the best way to learn that. The savings take about a year to confirm. All figures are teaching numbers.

## Likely questions
Q: Why not just use the CIBIL score?
A: We do use it, and it is the strongest input. Adding salary stability and existing debts separates good from bad borrowers noticeably better.

Q: Why not use a deep neural network?
A: It is hard to explain and easy to overfit, and it is expensive to validate. Lenders must be able to defend every rejection.

Q: Why not logistic regression only?
A: A logistic scorecard is the benchmark and is easy to audit. Boosting captures patterns the scorecard misses, as long as we constrain it to sensible directions.

Q: Why is accuracy a bad measure here?
A: Approving everyone would be about 92 percent accurate and completely useless. We care about ordering borrowers and the bad rate at a fixed approval rate.

Q: What is reject inference?
A: It means guessing what rejected applicants would have done. A tiny randomised approval with a loss limit gives real answers instead of guesses.

Q: What if a customer has no bureau score?
A: Build a separate model on bank statement features and cap the loan size. Do not fill a zero into the score.

Q: What if the model suddenly looks much better than expected?
A: Suspect leakage, which means information from after the decision slipped in. Check the date of every input.

Q: How will you see trouble early?
A: Watch the share of loans 30 days overdue at month three for each monthly group of loans.

## Words explained
Default: not repaying a loan, here 90 days overdue.
Gini and KS: scores for how well a model separates good from bad borrowers.
Loss given default: the share of money lost after recovery efforts.
Scorecard: a simple points system for risk.
