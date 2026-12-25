# Regression metrics, the full course
Source: ml_metrics_casestudy/2_regression_metrics.md

## In 30 seconds
This is a long course on how to judge a model that predicts a number, such as a price or demand. It covers error size, percentage errors, log errors, fit scores, robust and lopsided losses, uncertainty, model choice, time series, residual checks and interview questions.

## The business problem
Different error scores reward different behaviour. Pick the wrong one and you may pick the wrong model, or train it to predict too low.

## The data
The numbers are invented. The main example is ten house prices in thousands of dollars. Nine are predicted within twenty. The tenth, a nine hundred thousand dollar house, is two hundred too low. There is also a small time series and an example with uncertainty ranges.

## How we solved it
1. Start with the residual, which is actual minus predicted, because every metric summarises it.
2. Absolute and squared errors, to see how much weight big misses get.
3. Percentage and scaled errors, to compare things of different size.
4. Log errors, for targets that span small to very large values.
5. Fit scores such as R squared, to compare with simply guessing the average.
6. Robust and quantile losses, when data has errors or one direction costs more.
7. Scores for forecast ranges, and rules for choosing between models.
8. Time series checks and residual plots, because one number can hide a pattern.

## What we found
On the ten houses, mean absolute error is 36 thousand dollars. Root mean squared error is about 65.6 thousand, much larger because of the one bad house. The median miss is 20. R squared is about 0.89.
The model predicts too low by 18 thousand on average.
The course also shows a leave one out style score of about minus 0.72, using assumed leverage values, to show how one unusual point can flatter the fit.
On the time series, the model beats the simple repeat the last value rule by 25 percent, yet R squared is negative.

## What the business should do
Report one headline error in business units, plus the direction of bias, plus a naive comparison. Choose the metric from the cost of errors before modelling. Always look at the worst cases and the residual plots.

## Limits
Examples are tiny and invented. Some code snippets are sketches that need your own data or model. The leverage values in the cross validation example are illustrative, not computed from real features.

## Likely questions
Q: Why not report only MAE?
A: It shows the average miss but hides direction and rare big misses. Add bias and a high percentile of the error.

Q: MAE or RMSE?
A: Use MAE when cost grows in a straight line with the error. Use RMSE when big misses are much more costly. RMSE is never smaller than MAE.

Q: What does a negative R squared mean?
A: The model does worse than always guessing the average. Check for overfitting, a changed data mix or a bug.

Q: Why not MAPE for slow selling items?
A: It divides by the actual value, so zeros break it and small values explode it. Use WAPE or MASE.

Q: Does MAPE push forecasts in one direction?
A: Yes. Over forecasting can cost more than a hundred percent, under forecasting cannot. A model tuned on MAPE tends to forecast low.

Q: When is quantile loss the right choice?
A: When running short and having too much cost different amounts. Set the level from the two costs.

Q: Why can totals come out low after modelling the log of the target?
A: Turning the log back gives something close to the middle value, not the average. For skewed data the average is higher, so apply a correction.

Q: Why not use in sample R squared to choose features?
A: It never goes down when you add features, even useless ones. Use cross validation, adjusted R squared, AIC corrected or BIC.

Q: AIC or BIC?
A: AIC aims at good prediction. BIC charges more per extra feature and prefers smaller models.

Q: How do you check a forecast range?
A: Check how often actual values fall inside it, and how wide it is. The interval score combines both.

## Words explained
Residual: actual value minus predicted value.
Bias: leaning too high or too low on average.
Naive forecast: just repeating the last value.
Quantile: the value that a chosen share of results fall below.
Leverage: how strongly one row pulls the fitted line.
