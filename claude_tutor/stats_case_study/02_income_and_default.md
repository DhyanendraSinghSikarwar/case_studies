# Do higher earners default less?
Source: stats_case_study/case_studies/02_income_and_default/notebooks/01_analysis.ipynb, stats_case_study/case_studies/02_income_and_default/README.md, data in stats_case_study/case_studies/02_income_and_default/data/

## In 30 seconds
Yes, lower income customers default more. But raising the minimum income from 20,000 to 30,000 rupees a month would probably lose money, because most of the people it turns away would have repaid.

## The business problem
The Head of Risk Policy heard from collections that low income customers are the problem. The idea was to raise the income floor to 30,000 rupees. The questions were: do higher earners default less, by how much, and is the new floor worth it?

## The data
The data is simulated. It has 6,000 personal loans from 2024, each watched for twelve months. 59 loans had missing or zero income and were left out, leaving 5,941.

## How we solved it
1. We turned the data into a table of income band against default, because policy is written in bands.
2. We compared the incomes of defaulters and repayers in three ways: averages, typical values and ranks, because each answers a slightly different question.
3. We used Welch's t test rather than the ordinary t test, because the two groups have very different spreads and sizes.
4. We used a chi-square test to check whether income band and default are linked by more than chance.
5. We measured the size of the effect with risk ratios, because a tiny p value says nothing about size.
6. We replayed 2024 as if the new floor had applied, counting losses saved and profit lost.

## What we found
Default falls steadily with income, from about 13.8 percent in the 20 to 25 thousand band to about 2 percent above 1 lakh a month.
Customers under 30 thousand default at 13 percent against 5 percent for others, about 2.6 times as often.
A defaulter's typical income is about 26 percent lower.
Under Finance's assumptions, the floor would avoid 175 defaults but turn away 1,171 good customers, about 7 good ones for each default. The net result is a loss of about 0.29 crore rupees.
The floor would only pay if the profit margin on good loans were below about 9.5 percent.

## What the business should do
Keep the floor at 20,000 for now. Use income to set price, loan size or tenure instead of refusing people. Build a model that uses income together with credit score and debt. Confirm the margin with Finance, because the answer depends on it.

## Limits
We only see approved loans, so we know nothing about people below 20,000. Income moves together with credit score and debt, so these are links and not proven causes. The loss and margin figures are assumptions.

## Likely questions
Q: If 43 percent of defaulters earn under 30 thousand, do low earners have a 43 percent chance of default?
A: No. The chance that a low earner defaults is 13 percent. The 43 percent answers the reverse question, and mixing them up is very common.

Q: Why Welch's t test and not the ordinary one?
A: The ordinary test assumes both groups have the same spread. Here repayers spread much more widely, and the group sizes are very unequal, so the ordinary standard error would be wrong.

Q: Income is skewed. Why not only use the Mann-Whitney test?
A: With thousands of loans, comparing averages is still valid. Mann-Whitney answers a different question about ranks, so we used it alongside the others. All three agree.

Q: Why compare incomes on a log scale?
A: It turns differences into percentages. That matches how people think about income, and it stops very high earners from dominating.

Q: Why is the effect strong but the floor a bad idea?
A: The risk ratio is relative. In absolute terms 87 percent of low income customers still repay, so the floor throws away far more good business than bad.

Q: What is Cramer's V telling us?
A: It is about 0.14, which means a modest link. Income matters, but it does not by itself decide who defaults.

Q: Could credit score explain the income effect?
A: Partly. Within the same score band the income effect is flatter, so income is standing in for score and debt to some degree.

Q: Why not logistic regression?
A: It is the right next step, to see what income adds beyond score and debt. It is covered in later cases.

Q: When would you change your recommendation?
A: If the true margin is below about 9.5 percent, or the loss on a default is around 85 percent or more, the floor roughly breaks even or pays.

## Words explained
Default: here, a payment more than 90 days overdue within a year.
Conditional probability: the chance of something, given something else is already true.
Risk ratio: how many times more likely an outcome is in one group.
Chi-square test: a check of whether two categories are related.
Loss given default: the share of a loan lost when the customer defaults.
