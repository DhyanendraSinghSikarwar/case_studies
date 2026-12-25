# What really drives the loan amount customers ask for?
Source: stats_case_study/case_studies/07_loan_amount_drivers/notebooks/01_analysis.ipynb, stats_case_study/case_studies/07_loan_amount_drivers/README.md, data in stats_case_study/case_studies/07_loan_amount_drivers/data/

## In 30 seconds
Income is the main driver, then loan purpose and existing monthly repayments. City and age do not matter once income is known. Customers who already have more repayments ask for less, not more.

## The business problem
The product team believed metro, older, indebted and high score customers ask for more. It also wanted a better forecast of requested amounts for Finance.

## The data
The data is simulated. It has 5,000 loan applications with the amount requested, before any credit decision. Twenty percent was held back for testing.

## How we solved it
1. We looked at each factor alone, to see the dashboard view.
2. We modelled the log of the amount with all factors together, so each effect is measured with the others held equal.
3. We added factors in steps, to watch which effects change and why.
4. We tested groups of variables together, to see what adds real information.
5. We let the income effect differ by job type.
6. We left out requested tenure, because customers choose it together with the amount.
7. We checked prediction accuracy on the held back applications.

## What we found
For salaried customers, ten percent more income goes with about nine percent more requested. For self employed customers it is about ten percent.
Each extra 1,000 rupees of existing repayment goes with a request about 1.2 percent smaller. Looked at alone it seemed to be 0.6 percent bigger.
Compared with debt consolidation, weddings ask about 45 percent more, home renovation 34 percent more, travel 25 percent less.
City and age add nothing. Credit score adds a little, about 5 percent per 50 points.
Explained variation on new applications rose from about 47 to 69 percent, and the 80 percent range became about 20 percent narrower.

## What the business should do
Build offer levels on income, repayment headroom, purpose and job type. Drop city and age. Stop treating indebted customers as hungry for credit. Give Finance the fuller model.

## Limits
These are links, not causes. Only measured factors are held equal. It covers what people ask for, not what gets approved.

## Likely questions
Q: Why did the existing repayment effect change direction?
A: Richer people carry bigger repayments and also ask for bigger loans. Once income is held equal, extra repayments reduce what people ask for.

Q: What is omitted variable bias?
A: Leaving out a related factor distorts the effect of the ones you keep. Without repayments, the income effect looked too small.

Q: Why does city matter alone but not in the model?
A: Metro customers earn more. City was standing in for income.

Q: What is an interaction?
A: It means one effect depends on another factor. Here income matters more for the self employed than for the salaried.

Q: Tenure raises the model's fit a lot. Why leave it out?
A: It is decided along with the amount, so it is part of the answer rather than a cause. It is also not known when we need the forecast.

Q: Why not use a tree based machine learning model?
A: The team wanted to understand drivers, and regression explains them clearly.

Q: How do you test a variable with several categories?
A: With one joint F test for the whole group, not one test for each category.

Q: Is multicollinearity a problem here?
A: No. The variance inflation factors are all below about 1.7.

Q: Would cutting someone's repayments make them ask for more?
A: We cannot say. That is a cause question and needs a different design.

## Words explained
Holding constant: comparing customers who are alike on the other factors.
Dummy variable: a yes or no column that stands for a category.
F test: a test of whether a group of variables adds anything.
Proxy: a variable that stands in for another one.
