# Part three: judging probabilities and costs
Source: ml_metrics_casestudy/classification_part3_probability_and_calibration.md

## In 30 seconds
This part covers log loss, binary and categorical cross entropy, hinge loss, calibration curves, calibration error, Brier score and expected cost.

## The business problem
When a probability sets a price, a provision or a bid, getting the order right is not enough. The number itself must be right.

## The data
All examples are invented, mostly set in India, with rupee amounts.

## How we solved it
1. Log loss and cross entropy, which punish confident wrong answers.
2. Hinge loss, used by support vector machines, which works on raw scores, not probabilities.
3. Calibration curves and calibration error, to see where probabilities are too high or too low.
4. Brier score, a capped probability error.
5. Expected cost, to choose a cut off in money.

## What we found
Two models can rank perfectly and still price very differently. In a hail insurance case one implies a premium of 28,500 rupees and the other 14,550, against a fair 30,000.
One wrong label raised log loss from about 0.10 to 1.34, while the Brier score stayed capped.
A loan model says 60 percent risk in the top band where only 40 percent default.
In a loan approval case, moving the cut off from 0.5 to 0.1 lowers accuracy from 88 to 77 percent, but cuts cost per applicant from 4,200 to 2,350 rupees.

## What the business should do
Check calibration before using probabilities in money calculations. Choose cut offs from costs. Report a skill score against the base rate for rare events.

## Limits
Calibration checks need many cases per band. A perfect calibration score can come from a model that says the same thing for everyone and ranks nothing.

## Likely questions
Q: What is the difference between binary and categorical cross entropy?
A: Binary treats each label as its own yes or no, so labels can overlap. Categorical makes classes compete, and exactly one is right.

Q: Why not cross entropy for ordered grades?
A: It only looks at the probability of the true grade, so it cannot see how far off the other guesses are.

Q: Why not hinge loss to compare two vendors?
A: It changes with the scale of the scores even when the ranking is identical.

Q: What does a calibration curve show?
A: For each band of predicted chance, the share that really happened.

Q: Can calibration error be zero while the model is wrong for groups?
A: Yes. Opposite errors inside one band can cancel.

Q: Log loss or Brier score?
A: Log loss when confident misses are dangerous. Brier when you want a bounded, stable report number.

Q: Why does oversampling hurt probabilities?
A: It teaches the model that the rare class is common, so predictions come out too high.

Q: How do you choose the cut off from costs?
A: Divide the cost of a false alarm by the total of both costs. This needs good probabilities.

Q: What if review capacity is fixed?
A: Take the top of the ranked list up to capacity, not the cost cut off.

## Words explained
Cross entropy: minus the log of the chance given to the right answer.
Base rate: how often the event happens overall.
Calibration: stated chances matching real frequencies.
