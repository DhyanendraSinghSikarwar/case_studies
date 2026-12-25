# Predicting delivery time and what to promise

Source: case_studies/ecommerce/cs01_delivery_eta_prediction.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 1). Data folder: case_studies/ecommerce/data/cs01.

## In 30 seconds
A food app shows "delivers in 32 minutes" before you order. We built a model for that number, chose how cautious it should be, and checked the live arrival estimate after ordering. On simulated data, the typical error fell from 9.5 to 4.6 minutes.

## The business problem
Promise too little and many orders are late. Promise too much and people do not order. After ordering, the arrival time should improve without jumping around.

## The data
The data is simulated. It follows the structure Swiggy has described, not Swiggy's data. It has 220,000 shopping sessions, with about 146,000 usable orders. Each order has four parts: assigning a rider, riding to the restaurant, waiting for food, and riding to you. Some promises were randomly shifted by three minutes, to learn how the promise affects ordering.

## How we solved it
1. We removed duplicates and stuck app orders, and split by time, training on earlier days and testing on the last week.
2. We compared the old rule, a restaurant average, boosting, four separate part models and a joint network.
3. We predicted percentiles, because a promise should be a safe value, not the average.
4. We measured the effect of one promised minute using the random shifts.
5. We priced each percentile, counting lost orders and late orders.
6. We checked the live estimate at each stage and across groups such as peak hours.

## What we found
The last leg to the customer causes 54 percent of the uncertainty. Waiting at the restaurant causes 22 percent.

The old promise had an average error of 9.5 minutes. Boosting cut it to 4.6 minutes. Adding four separate part models was worse, at 5.0 minutes, because the parts offset each other.

The percentile models were well calibrated. A 70 percent promise was met about 70 percent of the time.

Each extra promised minute lowered the odds of ordering by about 4 percent.

A 50th percentile promise earned the most, about 2.20 rupees more per session, but one order in five was over five minutes late. The 70th percentile earned about 1.81 rupees more, with only about one in ten that late. We recommend the 70th.

The live estimate error fell to 2.2 minutes once food was picked up. Linking the stage models shrank jumps about 10 percent early on, and hardly at all at pickup, because pickup brings real new information.

The base value is about 60 crore rupees a year at the 50th percentile, and about 50 crore at the 70th.

## What the business should do
Ship the boosting promise at the 70th percentile. Remove the flat extra four minutes. Test by switching it on and off by city and hour, for about 24 days. Watch late orders, support calls and cancellations.

## Limits
Times, costs and customer reaction are simulated. The new promise is much shorter than anything tested in the random shifts, so the money is a stretch of the evidence. Rain could not be tested.

## Likely questions
Q: Why not promise the average delivery time?
A: About half of orders would be later than the average. A promise should be met much more often than that.

Q: Why not choose the model with the lowest error for the promise?
A: Error measures closeness to the middle. A promise is meant to sit above the middle, so we judge it by how often it is met and by money.

Q: Why recommend the 70th when the 50th earns more?
A: The 50th makes one order in five quite late. The ranking depends on the assumed cost of lateness, which we have not measured.

Q: Why did summing the parts do worse?
A: When a rider arrives early they wait longer, so the parts are linked. Separate models miss that link.

Q: Was there any leakage?
A: There was one. A speed feature was built from the full last leg time. We removed it, and the error after pickup rose from 1.4 to 2.2 minutes.

Q: Why a switchback test instead of a normal A B test?
A: Customers in the same city and hour share riders. Treating them as independent would overstate certainty.

Q: Why was 60 crore called an extrapolation?
A: The test only moved promises by three minutes. The new promise is about six minutes shorter, so we are guessing beyond the data.

## Words explained
ETA: estimated time of arrival.
Percentile promise: a time met a chosen share of the time.
Calibration: the promise is met as often as claimed.
Leakage: using information you would not have at prediction time.
Switchback: turning a change on and off over time blocks.
