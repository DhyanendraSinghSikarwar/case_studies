# Lending to small businesses using their cash flow
Source: ml_industry_case_studies/finance/14_finance_msme_cashflow_lending.md

## In 30 seconds
Small businesses often lack a credit history. This case reads their tax returns, bank statements and invoices to judge risk and set a loan limit. The expected benefit is about 2.8 crore rupees a year, with faster decisions.

## The business problem
The company is Vyapar Capital, which is made up. It gets about 5,000 applications a year and approves 52 percent. About 7.2 percent of loans go bad, losing about 4.7 crore rupees. Each file needs a field visit costing about 3,500 rupees and takes six days.

## The data
This is a written case study with teaching numbers, not real data.
There are 6,500 loans over 30 months, but only about 3,900 have a full year of results, with about 280 bad ones. Bank data comes through the Account Aggregator system with consent.

## How we solved it
1. Define bad as 90 days overdue within a year.
2. Keep few features, about 10 to 12, because there are so few bad loans.
3. Use a simple regularised logistic regression, with shallow boosting as a challenger.
4. Report ranges, not single scores, using repeated resampling.
5. Size the limit on a weak month's cash flow, not on the festival peak.
6. Route files three ways: automatic approval, field visit, or decline.
7. Flag mismatches between tax turnover and bank deposits for a visit.
8. Start cautiously and widen as results prove out.

## What we found
These are targets. Lowering the bad rate from 7.2 to 5 percent saves about 1.4 crore. Skipping visits for 40 percent of files saves 0.7 crore. Approving 300 more loans adds about 0.66 crore. The total is about 2.8 crore, assuming these benefits simply add up.

## What the business should do
Run silently for three months, then use the model on 30 percent of files. Stop if early delinquency rises well above the control. Use officers on the uncertain middle group.

## Limits
Very small number of bad loans, so estimates are uncertain. Many small firms do not have electronic invoices, because these are compulsory only above 5 crore turnover. All figures are teaching numbers.

## Likely questions
Q: Can you trust a model with only 280 bad loans?
A: Not on its own. That is why it is simple, has confidence ranges and starts with a cautious cut-off.

Q: Why not deep learning on transactions?
A: It needs far more data and is hard to explain.

Q: Why not use the owner's bureau score?
A: It says little about the business. Cash flow says much more.

Q: How do you handle seasonal businesses?
A: Compare with the same period last year and size limits on weak months.

Q: What if the statement is faked or padded?
A: Data comes straight from the bank with consent, and sudden spikes or mismatches are flagged.

Q: Why test by time and by borrower?
A: So the model faces the future and cannot memorise repeat borrowers.

Q: What happens to credit officers?
A: They spend their time on the doubtful cases.

Q: What if weak month cash flow is negative?
A: The cash flow limit is zero, so no loan is sized from it.

## Words explained
MSME: micro, small and medium businesses.
Account Aggregator: a regulated, consent based way to share bank data.
Cash flow: money coming in minus money going out.
Regularised: a model held back from fitting noise.
