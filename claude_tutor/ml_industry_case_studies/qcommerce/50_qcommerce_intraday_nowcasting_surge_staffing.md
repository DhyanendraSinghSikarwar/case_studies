# Predicting the next half hour and calling extra help in time
Source: ml_industry_case_studies/qcommerce/50_qcommerce_intraday_nowcasting_surge_staffing.md

## In 30 seconds
The morning plan can be wrong when rain or a match arrives. The plan updates it every 5 minutes and triggers action when the risk justifies the cost. The case plans on about 4 crore rupees a year.

## The business problem
Jhatpat is a made up company with about 256 surges a day across 320 stores. A surge is when a store has more orders than it can handle. The current rule catches about 55 percent, is late, and 40 percent of its alerts are false. A miss costs about 2,400 rupees and a false alarm about 1,100.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use the daily forecast, live orders, app visits, weather, match times, planned messages and staff on duty.

## How we solved it
1. Start from the daily plan and correct it with the latest orders. Small counts move it only a little.
2. Add early signs such as app visits and rain.
3. Turn the forecast into a chance of going over capacity.
4. Act when that chance passes about 0.31, which is the false alarm cost divided by both costs.
5. Use two levels, on and off, so alerts do not flicker.
6. Test against control store clusters.

## What we found
These are targets and assumptions.
Catching 80 percent instead of 55 lowers daily cost from about 3.79 lakh to 2.19 lakh, about 5.8 crore a year. The review notes that extra actions cost money, which gives about 4.4 crore. So plan on about 4 crore.

## What the business should do
Try the simple ratio correction first. Run silently for 3 weeks, then pilot in 40 stores. Fall back to simple rules if data is stale.

## Limits
Small counts are noisy. Random chance alone gives about 17 percent error for 22 orders. Weather timing can be off.

## Likely questions
Q: Why not roster more riders every evening?
A: You would pay on many nights when it is not needed.

Q: Why not a new short term model from scratch?
A: It throws away the daily plan and chases noise.

Q: Why not deep learning?
A: The noise is high, so gains are small and costs are higher.

Q: Why a probability and not a number?
A: The decision depends on the risk of going over capacity.

Q: Why use orders placed, not delivered?
A: Delivered orders are limited by capacity and hide true demand.

Q: Plan 4.8 orders and 6 arrive. Should we trigger?
A: No. The update raises the estimate only about 8 percent.

Q: Why does success lower future surges in the data?
A: Our actions change what happens, so we log them.

Q: What is hysteresis?
A: Turn on at 0.35 and off only below 0.20, so the alert stays steady.

## Words explained
Nowcast: a forecast for the very near future.
Prior: what we believed before the new data.
Shrinkage: pulling a noisy number towards the plan.
Recall: share of real surges caught.
WAPE: total error divided by total orders.
Switchback or split test: comparing different rules across times or store groups.
