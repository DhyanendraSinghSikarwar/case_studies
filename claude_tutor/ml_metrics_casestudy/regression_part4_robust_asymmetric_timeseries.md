# Part four: robust, lopsided and time series measures
Source: ml_metrics_casestudy/regression_part4_robust_asymmetric_timeseries.md

## In 30 seconds
This part covers Huber, log cosh, quantile, epsilon insensitive and Tukey losses, tracking signal, multi target averaging, count and skewed data deviances, and direction accuracy.

## The business problem
Real data has errors, costs are often lopsided, and forecasts drift over time.

## The data
Invented cases, mostly in Japan and East Asia.

## How we solved it
1. Robust losses, to limit the pull of bad records.
2. Quantile and tolerance losses, to match business cost.
3. Monitoring and direction measures for time series.
4. Averaging rules and deviances for special targets.

## What we found
In a packers case, planning to the right quantile cost 35 percent less than a robust middle forecast.
Choosing between two models by Huber score flips when its threshold changes.
Two estate level 90th percentiles add to 340, while the true combined value is 320.
A tracking signal raised an alert at week five while the percentage error still looked small.
A model with higher error but right direction made money, while the lower error one lost.

## What the business should do
Use quantile loss when being short and being over cost differently. Watch a tracking signal in production. Show each target separately before averaging.

## Limits
Very high percentiles need lots of data. Robust losses can ignore real extreme events that drive the money.

## Likely questions
Q: Why not MSE with sensor glitches?
A: One bad record pulls the fit very hard. Huber caps the pull.

Q: Why not Huber when costs are lopsided?
A: It treats both directions the same.

Q: How do you set the quantile?
A: Cost of being short divided by the sum of both costs.

Q: Why not add up percentiles across sites?
A: They rarely all peak together, so the sum usually reserves too much.

Q: Why not Tukey for real spikes?
A: It largely ignores them. On a big sale day that leaves you badly short.

Q: What is a tracking signal?
A: Running total of signed error divided by the average size of error. A large value means persistent lean.

Q: Which deviance for skewed amounts with many zeros?
A: Tweedie, with power between one and two.

Q: Why not direction accuracy alone?
A: One large wrong call can outweigh many small right ones.

## Words explained
Robust: not easily upset by odd values.
Epsilon: a tolerance band that costs nothing.
Deviance: an error measure built for a chosen kind of data.
