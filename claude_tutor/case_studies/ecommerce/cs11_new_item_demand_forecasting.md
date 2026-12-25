# Forecasting demand for a brand new fashion style

Source: case_studies/ecommerce/cs11_new_item_demand_forecasting.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 11). Data folder: case_studies/ecommerce/data/cs11.

## In 30 seconds
A fashion shop must order a new style before anyone has bought it. We forecast its sales from what it is and how it will be promoted. On simulated data, this was far better than using an average, and helped split the buying budget. It was poor at predicting the total volume.

## The business problem
Buy too few and you lose sales. Buy too many and you sell off at a loss. A new style has no sales history to copy.

## The data
The data is simulated, built on a published Myntra research paper but not using their data. It covers 9,000 styles of five types: shirts, casual shoes, kurtas, tops and T shirts. Each has attributes such as colour, material and price band, plus plans for discount and visibility.

## How we solved it
1. We cleaned duplicates, returns, early rows and bulk orders.
2. We trained on older launches and tested on newer ones, because that is what happens in real life.
3. We compared averages and several models.
4. We checked totals and ranges.
5. We grouped forecasts by type, colour and price band to guide budgets.
6. We checked which factors drive demand, and simulated a buying plan.

## What we found
The error measure used was weighted absolute percentage error, where lower is better. The best model, gradient boosting on the log of sales, scored 0.60, against 0.87 for the average.

A random train and test split made the model look about 0.05 better than it really is.

It ranked attribute combinations well. Its total was about 32 percent too low.

A simple driver model said visibility had three times its true effect, because the platform shows what already sells.

One week of early sales cut the error from 0.61 to 0.54.

Splitting the budget by forecast, not equally, raised sell through by about 16 points. The assumed value is about 27 crore rupees a year, range 9 to 54.

## What the business should do
Use the forecast to share the budget between styles. Set the total volume separately. Pilot with a few brands against the buyer's own plan. Refresh after the first week of sales.

## Limits
The drivers and costs are assumptions. The equal split we compared with is weaker than a real buyer, so the gain is an upper figure. Discount and visibility plans are assumed to be known and fixed.

## Likely questions
Q: Why not use time series forecasting?
A: A new style has no past sales. So we learn from similar attributes and from merchandising plans.

Q: Why split by launch date?
A: A random split lets the model see the same style or season in training. That flatters it.

Q: Why is the total too low when ranking is good?
A: Training on the log of sales aims at a typical value, not the average. A few big sellers then get missed in the total.

Q: Why not predict the average instead?
A: A Poisson style model gives less bias but a little more error. It is the fallback when totals matter.

Q: Is visibility a lever we can pull?
A: Not from this analysis. Visibility and popularity feed each other, so run an experiment first.

Q: Why not deep learning?
A: The paper found boosting beat its deep models on this kind of table. We did not test that claim ourselves.

Q: How would you prove the gain?
A: Test on real brands. To see a 7 percent gain in sell through, we need about 1,100 styles in each group.

## Words explained
Cold start: forecasting something with no history.
Sell through: share of bought units that get sold.
Out of time test: train on earlier launches, test on later ones.
Gradient boosting: many small decision trees, each fixing earlier mistakes.
