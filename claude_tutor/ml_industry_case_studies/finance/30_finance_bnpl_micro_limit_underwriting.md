# Small first loans for people with no credit history
Source: ml_industry_case_studies/finance/30_finance_bnpl_micro_limit_underwriting.md

## In 30 seconds
A buy now pay later app rejects nearly everyone without a credit history, so it learns nothing about them. Start them with tiny limits, add a small random approval group, and raise limits as they repay. Net contribution is expected to rise from about 1.4 to about 8 crore rupees a year.

## The business problem
The company is SnapLater, which is made up, and a partner lender called Sahay Finance. It gets 10 lakh applicants a year. It approves 3 lakh at 4,000 rupees and rejects 7 lakh. Default is 9 percent.

## The data
This is a written case study with teaching numbers, not real data.
Today outcomes exist only for approved users. The new plan adds about 15,000 randomly approved users.

## How we solved it
1. Define bad as 90 days overdue on early bills.
2. Use early repayment as a quick signal and check it against the final result.
3. Approve a random 5 percent of the rest inside a safe risk band at 500 rupees.
4. Weight those users to stand for the rejected group.
5. Set each starting limit by expected loss, not just default chance.
6. Raise limits step by step after on time payments.
7. Follow digital lending rules: show full cost and move money directly with the lender.

## What we found
These are planned figures. About 4.5 lakh users at an average drawn 900 rupees and 8 percent default lose about 3.2 crore. Revenue is about 11.7 crore, so net is about 8.5 crore. The learning budget is about 12 lakh rupees. Extra collections work costs about 0.1 crore.

## What the business should do
Approve the learning budget with a hard stop. Keep a small group on the old rule. Watch default at each limit step.

## Limits
The new default rate and revenue are assumptions. Some users may build trust and then vanish. All figures are teaching numbers.

## Likely questions
Q: Why lend to someone the model doubts?
A: Without outcomes we never learn if the model is right. Small limits keep the lesson cheap.

Q: Why not reject inference instead?
A: It rests on guesses that cannot be tested. It can only supplement random data.

Q: Why not a bandit for limits?
A: It could come after the basic ladder is stable.

Q: Why is approved user AUC misleading?
A: Those users are already a safer group.

Q: Why weight the random users?
A: They are few but stand for many refused people.

Q: Why not use contacts or text messages?
A: That is not needed or consented data.

Q: Why limit the ladder step size?
A: Fraud and overborrowing show up when limits jump.

Q: Can early repayment be trusted?
A: Only after checking it against final default every month.

## Words explained
BNPL: buy now, pay later.
Thin file: little or no credit history.
Exploration: deliberately learning from a few uncertain cases.
Loan service provider: the app that works for the regulated lender.
