# Setting money aside for future loan losses
Source: ml_industry_case_studies/finance/25_finance_expected_credit_loss_stress_testing.md

## In 30 seconds
Accounting rules require a lender to provide for losses before they happen. The model estimates chance of default, share lost and amount owed, under three economic scenarios. The weighted provision is about 888 crore rupees, and 948 crore with a documented adjustment.

## The business problem
The company is Kaveri Capital, which is made up. It lends about 25,000 crore rupees. Today's method is old and the economic adjustment is a guess with no data behind it.

## The data
This is a written case study with teaching numbers, not real data.
About 9 lakh loans over 7 years give 2 crore monthly rows and 38,000 defaults. Only about 3,100 defaults have finished recovering. There are just 28 quarters of economic data.

## How we solved it
1. Put each loan in a stage. Healthy loans use 12 month loss. Weaker ones use lifetime loss.
2. Model the chance of default month by month.
3. Model loss after default, including unfinished recoveries.
4. Model the amount owed from the repayment schedule.
5. Link defaults to one or two economic measures, with sensible signs.
6. Weight base, good and bad scenarios.
7. Add a small overlay for what the model cannot see, with an owner and a review date.
8. Check predicted against actual defaults.

## What we found
These are teaching figures. Base loss is 805 crore, good case 709, bad case 1,146. With weights of 50, 20 and 30 percent, the answer is about 888 crore, higher than the base. A 60 crore overlay for a textile cluster gives 948 crore. Removing a 20 percent overestimate of default in healthy loans would free about 29 crore.

## What the business should do
Run quarterly, run old and new methods side by side for two quarters, and show the board the bad case.

## Limits
Short economic history and one extreme pandemic shock. Scenario weights are judgement. All figures are teaching numbers.

## Likely questions
Q: Why is calibration more important than ranking?
A: The provision depends on the level of default risk, not just the order.

Q: Why not a regression with many economic variables?
A: With 28 quarters it would fit noise.

Q: Why is the weighted figure above the base?
A: Losses rise faster in bad times than they fall in good times.

Q: Why not through the cycle probabilities?
A: The accounting rule wants today's conditions and forecasts.

Q: Why not deep learning?
A: A simple hazard model is accurate enough and explainable.

Q: Why not drop unfinished recoveries?
A: They are often the bad ones, so losses would look too small.

Q: What moves a loan to stage two?
A: Thirty days overdue, or a large rise in default risk since lending.

Q: Is there a live A B test?
A: No. It is an accounting estimate, so we use a parallel run.

## Words explained
Expected credit loss: chance of default times share lost times amount owed.
Stage: how far ahead we look for losses.
Overlay: a documented manual adjustment.
Calibration: predicted rates match actual ones.
