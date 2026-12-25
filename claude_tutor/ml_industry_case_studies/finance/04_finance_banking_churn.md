# Which savings customers are quietly leaving
Source: ml_industry_case_studies/finance/04_finance_banking_churn.md

## In 30 seconds
Bank customers rarely close accounts. They move their salary and slowly stop using the bank. A model gives relationship managers a monthly list of likely leavers. It aims for 3 in 10 of the list to be real leavers, against about 2 in 10 today.

## The business problem
The company is Aarambh Bank, which is made up. It has about 18 lakh valuable customers, and about 14 percent leave each year. Only 12 percent of that is a formal closure. The retention budget is about 12 crore rupees, enough for 3 lakh offers. Today's rule, a balance drop of half in two months, is late and only about 18 percent correct.

## The data
This is a written case study with teaching numbers, not real data.
The imagined data is monthly snapshots of customers: salary credits, balances, spending, logins, complaints and products. About 3.7 percent leave in any three month window.

## How we solved it
1. Define leaving. For salaried people it means no salary for two months. For others it means balance and activity falling sharply. Or they ask to close.
2. Look back from a fixed date and leave a 14 day gap, so there is time to act.
3. Predict leaving in the next three months or so.
4. Compare against simple rules, such as days since last salary and last login.
5. Use gradient boosting with trend features.
6. Test on later months with a gap between training and testing.
7. Rank by expected money at risk, not just probability.
8. Keep 10 percent of the high risk list without an offer, to measure the real effect.

## What we found
These are planned figures with an assumed save rate of 20 percent. A list of 25,000 a month with 30 percent real leavers reaches about 90,000 people a year and saves about 18,000. At 18,000 rupees each, that is about 32 crore, or about 20 crore after the 12 crore cost. The old rule nets about 7 crore. Random targeting would lose about 8 crore.

## What the business should do
Give each manager three plain reasons per customer. Treat only customers where the offer is worth its cost. Measure the save rate with the control group before trusting the figures.

## Limits
The 20 percent save rate is an assumption until tested. Signals can come too late. All figures are teaching numbers.

## Likely questions
Q: How do you define churn?
A: Someone who stops using us as their main bank. Closures alone would miss most of the loss.

Q: Why not offer everyone something?
A: At 400 rupees each, all 18 lakh customers would cost 72 crore. Targeting 3 lakh costs 12 crore.

Q: Why not a survival model?
A: It helps with new customers and timing. A simple fixed window classifier is easier for monthly action.

Q: Why not a sequence model on raw activity?
A: It is hard to explain and maintain, and is not worth it in the first version.

Q: Why is high ROC AUC not enough?
A: Many easy non leavers inflate it. We care about precision at the list size the budget allows.

Q: Why is there a 14 day gap?
A: People who leave immediately cannot be saved, and the team needs time to call.

Q: Do we need two models?
A: Salaried and non salaried customers leave in different ways, so two segments are worth it.

Q: Can we use social media data?
A: No. We use only banking data within the consent given.

## Words explained
Attrition or churn: customers leaving.
Censoring: we have not yet seen whether a recent customer leaves.
Lift: how much better than random the top of the list is.
Control group: customers deliberately left alone for comparison.
