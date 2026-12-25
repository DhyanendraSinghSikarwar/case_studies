# A fraud alert fired. How worried should we be?
Source: stats_case_study/case_studies/24_bayes_fraud_alert/README.md, stats_case_study/case_studies/24_bayes_fraud_alert/notebooks/01_analysis.ipynb, stats_case_study/case_studies/24_bayes_fraud_alert/data

## In 30 seconds
The fraud rule catches 85 percent of frauds. Yet when it fires, only about 12 percent of those alerts are fraud. This is because fraud is very rare. Two alerts together change the picture completely.

## The business problem
Fraud operations wants to block a card whenever the rule fires. Customer experience says genuine customers are being blocked. What should happen on an alert, and which small merchant groups are truly worse?

## The data
The data is simulated. There are 150,000 transactions, each with a rule alert, a machine learning alert and a confirmed result. There are also 14 small merchant groups. About 0.42 percent of transactions are fraud.

## How we solved it
1. We counted how often the rule fires for fraud and for genuine payments.
2. We turned that into the chance of fraud given an alert, using Bayes' theorem.
3. We repeated this for each payment channel.
4. We checked whether the two alerts are independent, then combined them.
5. We set action levels from costs.
6. For small merchant groups, we pulled noisy rates towards the average.

## What we found
In 100,000 transactions there are about 360 true alerts and 2,630 false ones.
The chance of fraud after an alert is 17 percent for card not present, 12 percent for UPI and 6 percent for card present.
When both screens fire, about 87 percent are fraud. One alone gives about 2.5 percent.
With assumed costs of 300 rupees per check, 12,000 per fraud and 1,500 per wrongly blocked customer, we should check above 2.5 percent, and block without checking only above 80 percent.
Blocking every rule alert costs about 70.7 lakh rupees and blocks 3,950 genuine customers. Checking every rule alert costs about 24.9 lakh. Our probability based policy costs about 18.8 lakh and blocks 41 genuine customers.
Among merchant groups, the chance of a fraud rate above 1 percent is 55 percent for group N, 44 for J and 21 for G, although G has the highest raw rate.

## What the business should do
Do not block on one alert. Check it where the chance is high enough. Block outright only when fraud is very likely, such as both screens firing on card not present or UPI. Report how many alerts are false. Judge small groups with probabilities, not league tables.

## Limits
Costs are assumptions, and a check is assumed to stop the fraud in time. The action levels were tested on the same data, so savings are a bit optimistic. The screens are independent by design here. Real ones often overlap. The data is simulated.

## Likely questions
Q: How can a good rule be wrong most of the time?
A: Genuine payments vastly outnumber frauds. Even a small false alarm rate on them creates more alerts than the frauds do.

Q: What is the difference between catching 85 percent and being right 12 percent of the time?
A: The first asks, of the frauds, how many did we flag. The second asks, of the flags, how many are fraud.

Q: Why not block every alert to be safe?
A: Each wrongly blocked customer costs money and goodwill. It costs almost as much as doing nothing here.

Q: Why can you multiply the two alerts together?
A: Only because they are independent once you know whether it is fraud. We tested that. If they overlapped, the combined chance would be much lower.

Q: Why is card present lower?
A: Fraud is rarer there, so the same alert means less.

Q: What is shrinkage for merchant groups?
A: A group with few transactions can look extreme by luck. We blend its rate with the overall rate, more so when it is small.

Q: Does shrinkage always help?
A: No. On this one set it did worse than raw rates. Across 3,000 simulated sets it won 71 percent of the time.

Q: Why not a machine learning model for the chance of fraud?
A: That is a good next step. It must be checked that its probabilities are accurate, and you still need costs to decide.

## Words explained
Base rate: how common the thing is to begin with.
Sensitivity: share of real frauds that get an alert.
Predictive value: share of alerts that are real frauds.
Likelihood ratio: how much an alert raises the odds.
Prior: what you believe before seeing a group's data.
