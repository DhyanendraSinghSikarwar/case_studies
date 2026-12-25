# Part five: forecast ranges and choosing models
Source: ml_metrics_casestudy/regression_part5_probabilistic_and_model_selection.md

## In 30 seconds
This part covers Gaussian log likelihood, CRPS, interval coverage and width, interval score, PIT histogram, AIC, corrected AIC, BIC, Mallows' Cp and cross validation.

## The business problem
Decisions often need a range, not one number. And teams need a fair way to choose between models.

## The data
Invented cases, mostly in Africa, the Middle East and Oceania. Some include small simulations.

## How we solved it
1. Scores for full probability forecasts.
2. Scores for forecast ranges.
3. A shape check for calibration.
4. Penalised fit scores and cross validation for model choice.

## What we found
In a tailings pond case the common probability score barely separates two forecasts, while the tail score differs by several hundred times.
Two ranges can both cover 90 percent while one misses a crash far more badly.
Comparing information scores between a raw and a log target looks like a huge win for the log model, until a correction reverses it.
Shuffled cross validation on a growing order series gave an error of 9.3, while honest time ordered testing gave 14.7.

## What the business should do
Score the part of the range that drives the decision. Report coverage with width. Split data the way it will be used: by time, group or place.

## Limits
Range checks need many cases. Information scores need the same data and target. They do not suit tree ensembles well.

## Likely questions
Q: Why not coverage alone?
A: Very wide ranges get perfect coverage and are useless.

Q: Why not CRPS when only extreme risk matters?
A: It averages over the whole range. Use quantile loss at the chosen level.

Q: What does a U shaped PIT histogram mean?
A: Ranges are too narrow. The model is over confident.

Q: Why not Gaussian likelihood for flood claims?
A: Claims are skewed and cannot be negative, but a normal curve allows negative values.

Q: AIC or corrected AIC?
A: Use the corrected one when rows per parameter are fewer than about forty.

Q: Why can BIC and AIC disagree?
A: BIC penalises extra features more, so it prefers smaller models.

Q: Why not AIC for a random forest?
A: There is no clear parameter count. Use cross validation.

Q: Why is the winning model's cross validation score too optimistic?
A: It was chosen for that score. Confirm on a fresh test set.

## Words explained
Coverage: share of actual values inside the range.
Calibration: stated chances match reality.
Cross validation: repeated train and test splits.
