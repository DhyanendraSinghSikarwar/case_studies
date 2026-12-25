# Part three: log errors, fit and agreement
Source: ml_metrics_casestudy/regression_part3_log_and_goodness_of_fit.md

## In 30 seconds
This part covers log errors, median symmetric accuracy, R squared, adjusted R squared, explained variance, Pearson, Spearman and concordance correlation.

## The business problem
Targets that range from tiny to huge need relative errors. Fit scores sound impressive but can mislead.

## The data
Invented cases, mostly in Europe.

## How we solved it
1. Log errors, which judge percentage style misses.
2. R squared and its cousins, which compare with guessing the average.
3. Correlations, which judge co movement or order.
4. Concordance, which judges true agreement.

## What we found
In a station passengers case R squared is 0.965, yet the smallest station is missed by 33 percent.
A savings model that reports monthly instead of yearly has correlation of 1.0 but R squared of minus 6.56.
A water model that keeps the order perfectly has a total shortfall of 2,190 cubic metres.
In a loan case one giant loan lifts concordance to 0.9995, from 0.54 without it.

## What the business should do
Use log errors for wide ranging positive targets when running short is worse. Always pair fit scores with an error in units, and judge on held out data.

## Limits
Log errors fail with negative values. Correlations ignore scale or offset.

## Likely questions
Q: Why not RMSLE when surplus is the costly side?
A: It punishes being low more than being high. Use a quantile loss matched to the costs.

Q: Why not R squared to compare two vehicle segments?
A: It depends on how spread out each segment is, even when errors are identical.

Q: What does adjusted R squared add?
A: A penalty for extra features. It is not a full guard against overfitting.

Q: What if explained variance is much higher than R squared?
A: The model has a constant offset. Correct the bias.

Q: Why not Pearson correlation as accuracy?
A: It ignores wrong units and offsets, and one extreme point can inflate it.

Q: Pearson or Spearman?
A: Spearman when only the order matters.

Q: Why is Spearman not enough for billing?
A: The order can be perfect while the amounts are far too low.

Q: When use concordance correlation?
A: To show a new device agrees with a reference on the same scale.

## Words explained
Log error: error in ratio terms.
Held out data: data not used to build the model.
Offset: a constant shift.
