# Predicting a loan amount from income
Source: stats_case_study/case_studies/06_loan_amount_simple_regression/notebooks/01_analysis.ipynb, stats_case_study/case_studies/06_loan_amount_simple_regression/README.md, data in stats_case_study/case_studies/06_loan_amount_simple_regression/data/

## In 30 seconds
We built a simple rule that suggests a loan amount from monthly income, with a realistic range. Customers borrow roughly in proportion to income. Ten percent more income goes with about nine percent more loan. A straight line in rupees gives misleading ranges, so we use a log scale model.

## The business problem
Branches want to enter a verified income and get a suggested offer and range. Planning also wants to know how much more people borrow per extra 10,000 rupees of income.

## The data
The data is simulated. It has 3,000 recent personal loans with income and loan amount. Two rows looked like annual income typed as monthly and were left out. A quarter of the loans was held back for testing.

## How we solved it
1. We checked the data and set aside test loans before modelling.
2. We fitted a straight line, to get rupees of loan per rupee of income.
3. We separated two ranges: one for the average customer, and a much wider one for a single new customer.
4. We checked the errors, and found the spread grows with income.
5. We examined a few very high earners stuck at the 20 lakh cap, because they have a big pull on the line.
6. We fitted a model on logs of both, so differences become percentages.
7. We tested the ranges on the held back loans, separately for each income group.

## What we found
On average, each extra 10,000 rupees of income goes with about 26,000 rupees more loan. Income explains about 59 percent of the variation.
In the log model, the elasticity is 0.92. A typical customer is within a factor of about one and a half of the suggestion.
The 80 percent range held between 73 and 86 percent of the time across income groups. With the straight line it ran from 99 percent for low earners down to 71 percent for high earners.
For an income of 60,000, the suggestion is about 1.6 lakh, with most customers between about 90,000 and 2.6 lakh.

## What the business should do
Use the log model table for incomes up to about 2.5 lakh a month. Above that there is very little data, so refer to a relationship manager. Show staff the range for one customer, never the range for the average. Add more drivers next.

## Limits
Only income is used. Only approved loans are seen. Product limits cut off both ends. It describes a link, not a cause.

## Likely questions
Q: What is the difference between a confidence interval and a prediction interval?
A: The first is about where the average customer sits. The second is about one new customer, so it includes personal variation and is much wider.

Q: Why use a log log model?
A: Customers vary by similar percentages, not similar rupee amounts. Logs make the spread even and the ranges sensible.

Q: What does elasticity mean?
A: It is the percentage change in loan for a one percent change in income. Here it is a little under one.

Q: R squared went up with the high earners included. Is that better?
A: No. A few extreme points lifted it from about 0.51 to 0.59. A higher number does not mean a better model.

Q: What is heteroscedasticity and why care?
A: It means the errors are not equally spread. The slope is still fine on average, but the standard errors and ranges are wrong.

Q: Why not use machine learning?
A: There is one predictor and a clear shape. A simple model is easier to explain and is enough.

Q: Why not predict for someone earning 8 lakh a month?
A: We have almost no such loans, and the product cap changes the rules. That would be extrapolation.

Q: Why show an 80 percent range and not 95?
A: A 95 percent range would be too wide to help a conversation. Eighty percent is still honest.

Q: Does higher income cause bigger loans?
A: We cannot say from this. Approval policy also shapes the amounts.

## Words explained
Regression: a line or curve used to predict one number from another.
Slope: how much the prediction changes for one unit more of income.
Residual: the gap between actual and predicted.
Leverage: the pull of an unusual point on the line.
Holdout: data kept aside to test the model.
