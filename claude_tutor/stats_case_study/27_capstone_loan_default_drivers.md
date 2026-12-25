# What really drives loan default
Source: stats_case_study/case_studies/27_capstone_loan_default_drivers/README.md, stats_case_study/case_studies/27_capstone_loan_default_drivers/notebooks/01_analysis.ipynb, stats_case_study/case_studies/27_capstone_loan_default_drivers/data/loan_applications.csv

## In 30 seconds
A dashboard blamed agent sales, high interest rates and low income for defaults. Once we compare similar borrowers, those three mostly fade away. The real drivers are debt burden and credit history. A model based approval rule would earn far more than the proposed fixes.

## The business problem
Default was 7.5 percent against 6 percent planned. Management wants to stop agent lending, raise the minimum income and charge more on high rate groups. Before signing, what actually drives default, and what policy is best?

## The data
The data is simulated. There are 24,060 rows of personal loan applications from 2022 and 2023, including 60 duplicates. The 2022 loans build the model. The 2023 loans test it. Default means 90 days or more overdue within a year.

## How we solved it
1. We cleaned duplicates, messy labels, impossible ages and typing errors in income.
2. We looked at why values were missing. A missing credit score itself signals risk.
3. We checked each variable alone.
4. We compared each dashboard claim before and after allowing for other factors.
5. We built a logistic regression model that leaders can read.
6. We tested it on the later year.
7. We chose an approval cut-off from the money earned and lost.

## What we found
Agent loans looked 1.85 times the odds of default. After adjusting it was 1.15, which may be nothing. Agent borrowers simply have weaker credit scores, 627 against 660.
The interest rate is set from the credit score, so it adds nothing new. Income works through debt and loan size.
Real drivers are debt to income, loan size against income, card use, past missed payments, credit score and job type.
On 2023 loans the model ranked risk well, with a score of 0.79, where 0.5 is guessing and 1 is perfect. The credit score alone scored 0.73.
With 6,000 rupees earned on a good loan and 60,000 lost on a bad one, approve only when the chance of default is below about 9 percent.
Profit on 2023 loans: approving all gives 135 lakh rupees, banning agents 191, a credit score rule 237, and the model 334.
The model captures about 98 percent of the best possible profit.

## What the business should do
Do not ban agents, raise minimum income or raise prices by rate group. Use the model cut-off somewhere between 9 and 13 percent. Limit debt and loan size against income. Review thin credit files more carefully. Watch the model every quarter.

## Limits
This shows links, not proven causes. Every loan is assumed to earn and lose the same amount. A real lender only sees outcomes for loans it approved. Only one later year was tested, with no recession. The data is simulated.

## Likely questions
Q: If agent loans default more, why not stop them?
A: The borrowers are weaker, not the channel. The model rejects risky ones and keeps the good ones.

Q: Why leave out the interest rate?
A: It is mostly the credit score in another form. It also is something the lender sets, not a borrower trait.

Q: Why logistic regression and not a gradient boosting model?
A: It is easy to explain and already sits close to the best possible here. A challenger model is a sensible next step.

Q: Why test on a later year?
A: It shows whether the model survives change. Here the agent share rose from 22 to 29 percent and it still held up.

Q: What is calibration?
A: When the model says 10 percent risk, about 10 percent should default. Ours was close, slightly on the high side.

Q: Why use a money based cut-off and not 50 percent?
A: One bad loan loses as much as ten good loans earn. So even a small chance of default matters.

Q: Why not choose variables only by p-value?
A: With this much data, many things look significant. We judge by size, meaning and whether they survive adjustment.

Q: What should be checked before using it for real?
A: Fairness, legal rules on the inputs, and a small controlled trial.

## Words explained
Confounding: a third factor that makes two things look linked.
Proxy: a variable that stands in for another.
Odds ratio: how many times the odds change.
Out of time: tested on a later period.
Thin file: a borrower with no credit score.
