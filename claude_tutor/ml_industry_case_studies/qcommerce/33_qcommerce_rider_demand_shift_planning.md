# Planning how many delivery riders are needed
Source: ml_industry_case_studies/qcommerce/33_qcommerce_rider_demand_shift_planning.md

## In 30 seconds
Too few riders means late orders. Too many means paid idle time. The plan forecasts orders for each store area and hour, converts them into rider numbers, and leans above the middle forecast when being short costs more. The case expects about 41 crore rupees a year.

## The business problem
Jhatpat is a made up company. Riders cost about 478 crore rupees a year, about 110 rupees per rider hour. Riders are busy about 56 percent of the time. About 14 percent of area hours have too few riders, and that costs about 66 crore. Managers plan in spreadsheets today.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use orders by area and hour, app opens and carts, calendar, matches, weather, rider logins and incentive history. When riders are short, recorded orders understate true demand.

## How we solved it
1. Forecast the range of orders per area and hour with one LightGBM model for all areas.
2. Use app opens and carts to recover demand lost when riders were short.
3. Build a capacity curve: how many orders one rider handles, which changes with rain, distance and batching.
4. Plan to a chosen quantile. At peak, shortage costs about 250 rupees against 110 for idle time, so plan near the 70th percentile. Off peak, plan near the 39th.
5. Turn that into shift slots with rules on hours, rest and minimum earnings.
6. Use different forecasts for hiring, slot booking and same day incentives.
7. Test city by city with matched control cities.

## What we found
These are assumed results.
Cutting idle time saves about 26 crore. Halving shortage hours saves about 23 crore. Incentives cost about 8 crore. Net is about 41 crore. Note that the 26 crore captures only half the idle time, so riders would be busy about 59 percent, not the full 63 percent target.

## What the business should do
Start with a two city pilot for six weeks. Let city managers override with a reason. Never trade away welfare limits. Refit the capacity curve after every dispatch change.

## Limits
Weather forecasts can be wrong by hours. Small areas are noisy. Riders may not show up for booked slots. Better forecasts cannot make storms safe.

## Likely questions
Q: Why not divide orders by a fixed riders number?
A: Capacity changes with rain, batching and distance. Most planning error hides in that division.

Q: Why plan above the average at peak?
A: Being short costs more than being idle, so we accept some idle time.

Q: How is 70th percentile found?
A: Divide shortage cost by shortage plus idle cost. 250 over 360 is about 0.69.

Q: Why not a separate Prophet model per area?
A: That is 320 models to look after, and they handle rain and matches poorly.

Q: Why not minimise RMSE?
A: It treats over and under equally, but their costs differ.

Q: Why not use incentives for everything?
A: Each extra rider costs more that way, and riders may start waiting for them.

Q: Why test by city rather than by customer?
A: Riders are shared, so two groups of customers would compete for the same riders.

Q: What about rider welfare?
A: Hour caps, rest and earnings floors are hard limits. If demand cannot be met, the app accepts longer delivery times.

## Words explained
Utilisation: share of logged in time spent on an order.
Capacity curve: orders per rider hour under given conditions.
Censored demand: demand we could not see because supply ran short.
Newsvendor rule: balancing the cost of too little against too much.
Difference in differences: comparing the change in pilot cities with the change in control cities.
