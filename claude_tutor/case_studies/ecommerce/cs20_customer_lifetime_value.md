# Predicting a new customer's future spend before the first order

Source: case_studies/ecommerce/cs20_customer_lifetime_value.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 20). Data folder: case_studies/ecommerce/data/cs20.

## In 30 seconds
We predict how much a new customer will spend in 180 days, and bid for ads using that. It buys better customers than paying the same for everyone, on simulated data.

## The business problem
A company pays to acquire customers. Paying the same for each wastes money on people who never order. Swiggy uses a predicted lifetime value for this.

## The data
The data is simulated new customers with a hidden true value. Forty percent spend nothing in 180 days and the top tenth hold 58 percent of value. Swiggy's data and lift are not public.

## How we solved it
1. We use only what is known before the first order, such as channel and city.
2. We compare several models, including a two part model that first predicts any spend and then how much.
3. We judge by ranking, and separately by whether the total rupee level is right.
4. We bid with each score using the same budget and compare the value bought.
5. We compare with a short term model that predicts an order within 30 days.
6. We size a live test.

## What we found
Ranking is moderate. The best model scored 0.47 on rank correlation, where 1 is perfect. A simple segment average scored 0.23 and the 30 day model 0.24.

The best ranker overpredicted the total by almost seven times. The two part model got the level about right.

At equal spend, return on ad spend was 38.7 for flat bids, 40.9 for the 30 day model and 49.1 for the value ranking. The share of bought customers who never order fell from 46 to 20 percent.

Assumed value is about 166 crore rupees a year of extra contribution on a 200 crore budget.

## What the business should do
Bid on a ranked value score. Use a calibrated model when a rupee figure is needed. Run a live holdout with about 7,200 customers per arm.

## Limits
Values and ad auction are simulated. The split in time is optimistic, because at training time the full 180 days would not yet be known for later signups. Do not quote the money figure as a forecast.

## Likely questions
Q: Why not predict orders in 30 days?
A: About 23 percent of customers with no order in 30 days order later, and they hold 20 percent of value.

Q: Why judge by ranking?
A: Bidding mostly needs the right order of customers. The level matters for budgets, so we check both.

Q: Why not use mean absolute error?
A: With many zeros and a long tail, a model that predicts near zero can look good on it.

Q: What is the two part model?
A: One model predicts whether the customer spends at all. A second predicts how much if they do.

Q: Did the multi task network help?
A: It used half the parameters and scored the same. The test had little power.

Q: Is the test split leaky?
A: It is optimistic, as said above. A real system would wait for labels to mature.

Q: How would you prove it live?
A: Split new traffic into flat, in house and vendor bidding, and compare spend after 180 days.

Q: What would you monitor?
A: Ranking quality by channel, predicted against actual totals, and a change in the channel mix.

## Words explained
Lifetime value: money a customer brings over a period.
Return on ad spend: order value for each rupee of ads.
Calibration: predicted totals match real totals.
Rank correlation: how well the predicted order matches the real order.
Holdout: a group kept on the old way for comparison.
