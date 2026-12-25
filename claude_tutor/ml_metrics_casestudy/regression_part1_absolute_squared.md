# Part one: absolute and squared errors
Source: ml_metrics_casestudy/regression_part1_absolute_squared.md

## In 30 seconds
This part covers mean absolute error, median absolute error, maximum error, sum of squared errors, mean squared error, root mean squared error and mean bias error.

## The business problem
Should a few large misses count a little or a lot? The answer changes which model wins.

## The data
Invented cases, mostly in India, in units such as pickers, hours and rupees.

## How we solved it
1. Absolute errors, for plain average or typical misses.
2. Maximum error, for hard safety limits.
3. Squared errors, which punish large misses.
4. Bias, to see whether the model leans high or low.

## What we found
In a payout reserve case, the model that wins on mean absolute error falls 90 lakh short on the total.
In a wind farm case, two models share a mean absolute error of 5, but squared error reveals penalties of 100 thousand against 292 thousand rupees.
A single typing error in a hospital bill makes up almost all of the squared error.
A tea forecast with a steady lean drops from a mean squared error of 10.8 to 0.56 after a simple offset.

## What the business should do
Report MAE or RMSE in business units with bias beside it. Set a maximum error limit where one bad miss is unsafe. Clean data before using squared errors.

## Limits
These depend on units, so do not compare them across products of very different size.

## Likely questions
Q: MAE or RMSE?
A: MAE for straight line costs. RMSE when large misses hurt disproportionately.

Q: Why not the median error alone?
A: It ignores the tail. In a gold loan case the typical miss is 2 lakh while one miss is 60 lakh.

Q: When is maximum error the right metric?
A: When there is a written tolerance that no case may break.

Q: Why not sum of squared errors to compare models on different data?
A: It grows with the number of rows.

Q: Why report RMSE rather than MSE?
A: RMSE is in the original units. MSE is in squared units.

Q: Is zero bias good enough?
A: No. Big over and under errors cancel. Check the size of errors too.

Q: Which error aims at the average, and which at the middle?
A: Squared error aims at the average. Absolute error aims at the middle value.

Q: Why not RMSE when promising a delivery date?
A: The promise is about being late how often, so use a percentile.

## Words explained
Median: the middle value.
Outlier: a value far from the rest.
Bias: average lean.
