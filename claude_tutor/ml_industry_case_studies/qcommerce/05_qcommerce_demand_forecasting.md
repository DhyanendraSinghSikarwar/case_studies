# Forecasting demand for every product in every dark store
Source: ml_industry_case_studies/qcommerce/05_qcommerce_demand_forecasting.md

## In 30 seconds
A quick commerce app must decide how much of each item each small store should hold tomorrow. Order too much and fresh food spoils. Order too little and shelves go empty. The plan is one model that forecasts a range of demand for every store and item. The order quantity is then picked from that range, based on what a mistake costs. The case expects about 26 crore rupees a year of benefit.

## The business problem
The company is Jhatpat, which is made up. It has 320 dark stores, about 3 lakh orders a day and yearly sales of about 5,200 crore rupees. Perishable waste costs about 57 crore rupees a year. Empty shelves lose about 59 crore rupees of margin. Today, store managers order using the last 7 day average plus a manual buffer.

## The data
This is a written case study. All figures are teaching numbers. No data set or code comes with it.
The imagined data covers sales, hourly stock flags, prices and promotions, the calendar, weather, events, store type, product details and app searches. There are about 14 lakh store and item series. About 60 percent of them have many days with zero sales.

## How we solved it
1. Turn sales into demand. When an item is out of stock, sales show zero but people still wanted it. So we mark those days and adjust them or give them less weight.
2. Set simple baselines first: last 7 day average, same weekday last week, and a method built for slow items. This shows how much value the model really adds.
3. Train one global LightGBM model across all series. It learns from similar items, which helps sparse ones. It also uses promotions and weather.
4. Forecast quantiles, not one number. The 90th percentile is a level demand stays under 9 days in 10.
5. Choose the order quantile by economics. Milk is ordered near the top of the range. Fragile bakery items are ordered lower.
6. Handle new stores using similar mature stores and a ramp up curve. Handle new items using similar items.
7. Test with rolling backtests. Train up to a date, forecast the next few days, move forward and repeat. Then simulate orders to see waste and availability.
8. Shift every rolling feature by one day, so the model never sees the day it is predicting.

## What we found
These are the case's assumed results, not a real experiment.
Weighted error at store and item level falls from 48 percent to 39 percent. That is about 19 percent better. Over ordering bias drops from plus 6 percent to about plus 1 percent. Waste falls 20 percent, worth about 11 crore rupees. Availability rises from 91 percent to 94 percent, worth about 15 crore rupees. Running cost is about 1.5 crore rupees a year.

## What the business should do
Run the new forecast in one of each pair of similar stores for at least 4 weeks. Compare availability, waste and how often managers override. Keep the 7 day average as a fallback. Let managers override, log why, and check whether their changes help.

## Limits
Demand is noisy, so single item forecasts stay rough. Stock out correction is only an estimate. Rare festivals have little history. Stores share a warehouse, so one test group can take stock from another.

## Likely questions
Q: Why not use MAPE, the usual percentage error?
A: It breaks when sales are zero, and it explodes when sales are tiny. We use weighted error, bias and pinball loss instead.

Q: Why not one ARIMA model per item and store?
A: That is about 14 lakh models to maintain. They do poorly on sparse data and cannot easily share learning. One global model is simpler and usually stronger.

Q: Why not deep learning?
A: It costs more and is harder to debug. It is kept as a challenger for the top earning items only.

Q: Why is sales different from demand?
A: If the shelf is empty at 4 pm, no more sales are recorded. A model trained on raw sales would learn to repeat the stock out.

Q: How is the order quantity chosen?
A: We compare the cost of losing a sale with the cost of wasting a unit. A costly lost sale means ordering higher in the range. This is called the newsvendor idea.

Q: Does a Poisson objective give quantiles?
A: Not by itself. It gives the average. You need a quantile objective, or you assume a count distribution and read quantiles from it.

Q: How do you handle a brand new store?
A: Borrow from 5 to 10 similar stores and scale down at first. For example, 40 percent of mature volume in week one, rising to 80 percent by week eight.

Q: Availability goes from 91 to 94, so why count only a quarter of lost margin?
A: Out of stock time falls by a third. We count less than that on purpose, because some shoppers buy a substitute anyway.

Q: How would you know the quantiles are honest?
A: Actual sales should fall below the 90th percentile forecast on about 90 percent of days. Much more or much less means the range is wrong.

## Words explained
Dark store: a small warehouse for online orders, closed to walk in shoppers.
SKU: one product in one pack size.
Censored demand: true demand hidden because stock ran out.
Quantile: a level that demand stays under a chosen share of the time.
Pinball loss: the score used to judge quantile forecasts.
Bias: whether forecasts are too high or too low on average.
Backtest: replaying the past to test a forecast.
Cold start: no history yet.
