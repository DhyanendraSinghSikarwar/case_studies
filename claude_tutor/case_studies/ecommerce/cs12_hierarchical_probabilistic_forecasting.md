# Forecasts that add up, from warehouse to nation

Source: case_studies/ecommerce/cs12_hierarchical_probabilistic_forecasting.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 12). Data folder: case_studies/ecommerce/data/cs12.

## In 30 seconds
A retailer forecasts for the nation, for regions, for warehouses and for product categories. If each is forecast separately, the numbers do not add up. We tested ways to make them agree and to give a range, not just one number. Making them agree cost nothing in accuracy. The money came from ordering a high point of the range instead of the average.

## The business problem
Planners waste time when the national plan differs from the sum of the warehouse plans. Stock decisions also need the chance of high demand, not only the expected demand. And warehouse demands move together, so the range for a region is not a simple sum.

## The data
The data is simulated. It has 4 regions, 16 warehouses and 6 categories over 208 weeks, with shared shocks that we chose. That gives 96 basic series and 117 forecast points in all. It is inspired by an Amazon research method called CLOVER and by Flipkart's planning platform, but it reproduces neither.

## How we solved it
1. We cleaned outages, typing errors and duplicate rows.
2. We made a simple forecast for every point, with 500 possible futures each.
3. We compared ways to make them add up: bottom up, top down, a least squares family including MinT, and a factor model in the spirit of CLOVER.
4. We scored the full range, not just the middle, on 13 past starting dates.
5. We checked whether 80 percent ranges really held 80 percent of actuals.
6. We turned the ranges into stock orders and costed them.

## What we found
The separate forecasts disagreed by up to 172 units in a week.

The factor model scored best, but only about half a percent better than the separate forecasts. That difference is not statistically reliable.

Top down was clearly worse, about 11 percent worse overall. It splits the national number using old average shares, which misses local changes.

Ignoring how warehouses move together made national ranges much too narrow. They held only 43 percent of actuals instead of 80. Keeping the links raised this to about 65 percent, still too low.

Ordering at the 79th percentile instead of the average cut stock cost by 25 percent, about 0.35 crore rupees a year on this small network. Reconciliation itself changed cost by almost nothing.

One shared regional buffer needs about 60 percent less safety stock than separate buffers everywhere, if stock can actually be moved.

A single machine learning model for all series did not beat one simple model per series.

## What the business should do
Use one coherent forecast at all levels. Never use top down here. Order at the service level percentile. Check and correct the ranges before using them for buffers. Claim pooling savings only where stock can be shared.

## Limits
The shared shocks were assumed. The base forecast is simple. The factor model is not the real CLOVER neural network. Only about six independent test windows were available. Costs of running short and over are assumptions.

## Likely questions
Q: What does coherent mean?
A: The parts add up to the whole, in every possible future. So all teams see the same plan.

Q: Why not just add up the bottom forecasts?
A: That is bottom up, and it did very well here. The other methods can help when bottom data is very noisy, which was not a big problem here.

Q: Why not top down, since national data is cleaner?
A: The split between warehouses changes over time. Fixed shares miss that, so lower levels become much worse.

Q: What is MinT?
A: It adjusts all forecasts together, trusting the more accurate ones more. It was close to the best here.

Q: Why can't we add warehouse percentiles to get the region percentile?
A: Not every warehouse has a bad week together. Adding their high points assumes they all do, so it overstates the need.

Q: Why were the ranges too narrow?
A: The simple model underrates how uncertain the future is. I would recalibrate the ranges on recent windows.

Q: If reconciliation saves no money, why do it?
A: It gives one consistent plan, so teams do not argue or adjust by hand. It also did not hurt accuracy.

Q: How would you test this in real life?
A: Run it beside the current process on rolling windows, and compare accuracy, coverage and stock cost by level.

## Words explained
Hierarchy: nation, region, warehouse, category.
Reconciliation: adjusting forecasts so they add up.
Probabilistic forecast: a range with chances, not one number.
CRPS: a score for how good a whole range is. Lower is better.
Coverage: how often actuals fall inside the range.
Pooling: sharing one safety stock across places.
