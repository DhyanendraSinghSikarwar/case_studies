# Choosing a regression metric, the guide
Source: ml_metrics_casestudy/regression_metrics_case_studies.md

## In 30 seconds
This is the index and selection guide for 44 regression metrics, with five cases each, 220 in total. 119 show a good fit and 101 a bad fit. They sit in five part files.

## The business problem
Managers must choose how to judge a number forecast so the choice matches business cost.

## The data
All case numbers are invented.

## How we solved it
1. Grouped metrics into absolute and squared, percentage and scaled, log and fit, robust and time series, and probabilistic and model choice.
2. Gave each good and bad cases.
3. Added a comparison table, a decision flow, common mistakes and a cheat sheet.

## What we found
Start with what you judge: a single value forecast, a range, or a choice between models. Then ask about the kind of target and whether errors in the two directions cost the same.
Four metrics were added beyond the source course: mean bias error, scaled root error, deviance and directional accuracy.

## What the business should do
Pick the metric from the cost of errors before modelling and write it down. Report it with bias and a naive baseline.

## Limits
The table and flow are rules of thumb.

## Likely questions
Q: What should executives see?
A: The typical miss in plain units, such as MAE, or RMSE when big misses are very costly.

Q: What for demand across many products?
A: WAPE for reporting and a scaled error to compare products.

Q: What when running out costs more than overstock?
A: Quantile loss, with the level set from the two costs.

Q: What for data with typos or broken sensors?
A: A robust training loss such as Huber, and report the median error.

Q: How do you check agreement with a reference instrument?
A: The concordance correlation, plus bias. Ordinary correlation misses a constant offset.

Q: Why not only R squared?
A: It can look high while the model is biased. Show an error in units too.

Q: Which metric for counts such as claims?
A: Poisson or Tweedie deviance.

Q: How do you choose between models of different size?
A: Cross validated error, or information scores on the same data.

## Words explained
Scale free: not tied to the units.
Baseline: a simple rule to beat.
