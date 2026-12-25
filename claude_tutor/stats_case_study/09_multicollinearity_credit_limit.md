# When two income signals say the same thing
Source: stats_case_study/case_studies/09_multicollinearity_credit_limit/notebooks/01_analysis.ipynb, stats_case_study/case_studies/09_multicollinearity_credit_limit/README.md, data in stats_case_study/case_studies/09_multicollinearity_credit_limit/data/

## In 30 seconds
A card spending model had coefficients that jumped every quarter and even turned negative. The cause is two income columns that are almost copies. Predictions were fine for salaried customers. They failed for the self employed, where the two columns disagree.

## The business problem
The model sets card limits. The team asked why the income effects swing, whether income still matters, and whether the model can be used for a self employed pilot.

## The data
The data is simulated. It has 4,000 salaried customers over four quarters and 600 self employed pilot customers. Signals include declared income, salary credits into the account, balance and other card limits.

## How we solved it
1. We refitted the model each quarter to see the swings.
2. We checked correlations and the variance inflation factor, which measures how much overlap blurs an estimate.
3. We simulated rising correlation and resampled the data, to see why the split is unstable.
4. We compared predictions from the quarterly models.
5. We tested the model on the self employed pilot.
6. We compared fixes: drop one column, average them, or use ridge regression.

## What we found
The two income columns correlate at 0.996. Each has a variance inflation factor above 100.
One coefficient ranged from 0.24 to 0.86, the other from 0.60 to about minus 0.04. Their sum stayed close to 0.8, so ten percent more income goes with about eight percent more spend.
In one quarter neither was significant alone, though together they were very strong.
For salaried customers, predictions barely changed.
For self employed customers, actual spend was about 18 percent above the prediction. Models fitted on single quarters ranged from 3 percent below to 43 percent above.

## What the business should do
Replace the two columns with one income index in the salaried model. Remove a redundant obligations column. Do not use this model for the self employed. Build or recalibrate a model for them. Monitor how closely the income signals agree.

## Limits
This studies spending, not default risk. The pilot has only 600 customers. In real life declared income may be inflated, so do not simply switch to it.

## Likely questions
Q: Does multicollinearity ruin predictions?
A: Usually not, if new customers look like the old ones. It does when the two signals stop agreeing, as with the self employed.

Q: Neither income variable was significant. Does income not matter?
A: It matters a lot. Each test asks what one adds beyond its near copy. Test them together.

Q: What does a variance inflation factor of 115 mean?
A: The standard error is about eleven times larger than it would be without the overlap.

Q: Why was one coefficient negative?
A: It is noise. Its likely range ran from well below zero to well above it.

Q: Why not ridge regression?
A: It predicted as well as the others, but its coefficients were still unstable. It helps prediction, not explanation.

Q: The declared income only model worked on the pilot. Why not use it?
A: In this simulated pilot people declared honestly. Real self reported income may not be, so it needs checking first.

Q: Would the income index fix the self employed problem?
A: No. It still under predicts them by about 26 percent. It fixes the unstable coefficients for salaried customers.

Q: Why not principal component analysis?
A: Its first part is almost exactly the average of the two, so the simple average is easier to explain.

Q: Are high inflation factors on squared terms a problem?
A: No. Centring the variable removes them and the model stays the same.

## Words explained
Multicollinearity: predictors that carry almost the same information.
Variance inflation factor: how much overlap widens the uncertainty.
Ridge regression: a method that gently shrinks coefficients.
Recalibrate: adjust a model so it fits a new group.
