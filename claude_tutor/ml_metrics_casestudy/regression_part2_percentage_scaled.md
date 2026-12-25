# Part two: percentage and scaled errors
Source: ml_metrics_casestudy/regression_part2_percentage_scaled.md

## In 30 seconds
This part covers MAPE, symmetric MAPE, WAPE, median percentage error, mean percentage error, relative errors, MASE, Theil's U and the scaled root error.

## The business problem
To compare products or series of different size, errors must be made scale free. Each way has traps.

## The data
Invented cases, mostly in the United States and Canada.

## How we solved it
1. Percentage errors, simple to explain.
2. WAPE, which weights by volume and survives zeros.
3. Bias in percent, for direction.
4. Scaled errors, which compare with a naive rule.

## What we found
For blood platelets, MAPE prefers the plan that is short by 100 units at the biggest hospital, while WAPE prefers the better one.
The same forecasts give symmetric MAPE of 5.53 or 2.76 percent, depending on the definition.
A specialty pharmacy shows 7.2 percent overall WAPE but 80 percent on rare drugs.
A ski resort case looks brilliant with a plain naive baseline, and ordinary with a seasonal one.

## What the business should do
Use WAPE for reporting volumes and MASE to compare series. Show segments, not only the total. State the exact definition and the baseline.

## Limits
Scaled errors need time ordered history that is not flat. WAPE hides small items.

## Likely questions
Q: Why not MAPE with zero sales weeks?
A: It divides by zero.

Q: What does MASE below one mean?
A: The model beats repeating the last value, on the training scale.

Q: Why not symmetric MAPE?
A: It is not truly symmetric and has more than one definition. Use it only when a contract requires it.

Q: WAPE or MAPE?
A: WAPE when cost follows volume. MAPE when each item matters equally and actuals are well above zero.

Q: Is zero total bias enough?
A: No. Over and under errors cancel. In a wind case bias is zero while WAPE is 38.5 percent.

Q: What does Theil's U2 above one mean?
A: Worse than the naive forecast.

Q: Why use a seasonal baseline?
A: Against a plain baseline, almost anything looks good on seasonal data.

Q: When is relative error to the average useful?
A: For non time series data, to say how much better than guessing the mean the model is.

## Words explained
Naive forecast: repeat the last value.
Seasonal naive: repeat the same season last year.
Intermittent: many periods with zero.
