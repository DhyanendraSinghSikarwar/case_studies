# Forecasting when the shelf runs empty

Source: case_studies/ecommerce/cs07_quickcommerce_demand_forecasting.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 7). Data folder: case_studies/ecommerce/data/cs07.

## In 30 seconds
In a ten minute grocery store, sales stop when an item runs out. So past sales understate real demand. We corrected for that, then chose different stock levels for items that spoil and items that do not. Simulated profit rose by about 28 rupees per store, item and day.

## The business problem
Too little stock loses sales and trust. Too much spoils milk and bread. A forecast trained on sales makes the store order less and less.

## The data
The data is simulated, following ideas Swiggy Instamart has described. It is not their data. It covers 40 stores and 200 items over 105 days. The true demand is hidden.

## How we solved it
1. We measured how much demand sales miss on out of stock days.
2. We corrected sales using the share of the day the item was available.
3. We compared forecasts, judged both against sales and against true demand.
4. We tested grouping substitute items.
5. We set stock by the cost of running short against the cost of waste, separately for spoilable and other items.

## What we found
About 30 percent of store item days had a stock out. On those days sales showed only about 60 percent of true demand.

Judged against sales, the model trained on raw sales looked best. Judged against true demand, the corrected one was best. The two measures can point in opposite directions.

Correcting with availability cut the error on stock out days from about 40 to 17 percent. Using the daily sales pattern cut it to under 2 percent, but that used the simulator's own pattern.

Grouping substitute items did not improve accuracy.

One high service level for everything filled 96 percent of demand but wasted a lot and lost money. Separate levels filled 88.5 percent, up from 71.3, and waste of spoilable stock fell from about 12 to 10 percent. That added about 28 rupees per store, item and day.

Scaled to 1,000 stores and 200 items, that is about 206 crore rupees a year, or 97 in the cautious case.

## What the business should do
Train on corrected demand. Judge forecasts by true demand and availability. Use different stock levels by item class. Try it in some stores first.

## Limits
Demand patterns and costs are assumed. The best results are an upper bound. Each day was scored on its own, with no carry over of stock. Festivals were not tested.

## Likely questions
Q: Why are sales not demand?
A: When the shelf is empty, later customers leave no sale. So the record stops short.

Q: Why not just drop stock out days?
A: Stock outs happen more on busy days. Dropping them removes the high demand days and biases the forecast down.

Q: Why different service levels?
A: Leftover milk spoils, but leftover soap keeps. So carrying extra costs much more for some items.

Q: Why did the single high level lose money?
A: It over ordered spoilable items. The extra waste cost more than the extra sales.

Q: Is 206 crore realistic?
A: Treat it as an order of magnitude. It stretches 200 simulated items across a large chain.

Q: How would you know availability in real life?
A: From app logs showing when the item could be ordered. I would audit those logs, since errors in them flow into the forecast.

Q: What would you check before rollout?
A: A store level test where fill rate must rise and waste must not rise.

## Words explained
Censored demand: demand hidden because stock ran out.
wMAPE: total forecast error divided by total demand.
Critical ratio: the service level chosen from the two costs.
Fill rate: share of demand actually served.
