# Forecasting monthly digital payment volume
Source: stats_case_study/case_studies/25_digital_payments_time_series/README.md, stats_case_study/case_studies/25_digital_payments_time_series/notebooks/01_analysis.ipynb, stats_case_study/case_studies/25_digital_payments_time_series/data/monthly_volume.csv

## In 30 seconds
Volume has grown for years, but growth is slowing and there is a clear yearly pattern. A simple model of trend plus month effects forecast best. The rule of adding 20 percent happened to be close this time, but it cannot notice slowing growth.

## The business problem
Finance wants next year's plan and proposes last year plus 20 percent. Capacity planning wants to know about seasonal peaks, the effect of COVID, and how wrong a forecast could be.

## The data
The data is simulated. It has 108 months, from January 2016 to December 2024, in millions of transactions. A further year, 2025, was hidden to test the forecasts.

## How we solved it
1. We took logs, because the swings grow with the level.
2. We split the series into trend, season and leftover.
3. We tested whether it was stable over time, and removed trend and season by differencing.
4. We compared several simple forecasting models.
5. We tested each from nine past starting points, always forecasting 12 months ahead. This is called rolling origin testing.
6. We then checked them against the hidden year.

## What we found
Trend growth fell from 52 percent a year to 19 percent.
October runs about 9 percent above an average month, and February about 13 percent below, partly because it is short.
COVID cut volume to about 74 percent of expected for four months.
In past tests the trend and month model had a typical error of 4.2 percent. Damped Holt-Winters had 6.7, and SARIMA about 10.
For 2025 the actual total was 4,822 million, up 18.6 percent. The trend model was off by 0.1 percent, Holt-Winters by 0.5, the 20 percent rule by 1.2, and SARIMA by about 10.6 percent.

## What the business should do
Use the trend and month model, or damped Holt-Winters, as the baseline and show a range. Staff for October to December. Replace the fixed rule with growth scenarios of about 12 to 24 percent. Treat outages and pandemics as separate scenarios.

## Limits
Only nine years of seasons. The past test windows overlap. The range coverage rests on nine starting points. Simulated data is simpler than real life. The SARIMA test figures move a little with software versions.

## Likely questions
Q: Why can't we treat months like ordinary data?
A: Each month is linked to the one before. Ordinary formulas assume they are separate, so they sound too sure.

Q: Why not split the data randomly for testing?
A: The model would see the future. Always train on the past and test on later months.

Q: Why not use SARIMA, since it is more advanced?
A: It did worse here and tended to forecast too high, probably because growth is slowing.

Q: Why not last year's same month as the baseline?
A: It ignores growth. With fast growth it forecast far too low.

Q: What does stationary mean?
A: The level and spread stay the same over time. Many methods need this, so we remove trend and season first.

Q: Did the COVID adjustment improve the forecast?
A: No, not measurably. It did make the monthly pattern cleaner and closer to the truth.

Q: Is the 20 percent rule fine then?
A: It was close this year partly by luck. If growth keeps slowing it will overshoot.

Q: A range contained every actual month. Is the model good?
A: Not by itself. A very wide range can contain everything while the middle forecast is badly off.

## Words explained
Trend: the long run direction.
Seasonality: a pattern that repeats each year.
Differencing: looking at changes instead of levels.
Rolling origin: testing a forecast from several past dates.
Baseline: the simple forecast others must beat.
