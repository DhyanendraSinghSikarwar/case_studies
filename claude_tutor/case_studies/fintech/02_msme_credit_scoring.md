# Scoring small businesses for loans

Source: case_studies/fintech/02_msme_credit_scoring.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 11, Lendingkart), case_studies/fintech/data/generate_case_2.py

## In 30 seconds
We built a credit score for small businesses using bank statements and tax filings. It separates good and bad borrowers well. At the same level of bad loans as a typical manual policy, it approves 63 percent more businesses. The data is simulated.

## The business problem
Many small businesses cannot get loans. Manual checking is slow, and many have little or no credit bureau history. But their bank statements show a lot: money coming in, low balances, bounced cheques and growth. We need a score, clear cut-off points, and a plan for a shock like COVID.

## The data
The main data is simulated, built around the kinds of signals that Lendingkart describes. We also used an old German credit data set only to check the method.

## How we solved it
1. We checked data quality, because wrong values give wrong scores.
2. We tested which signals differ between good and bad borrowers.
3. We built a scorecard using logistic regression. It is simple and every effect can be explained.
4. We tested it on unseen applicants, and also on later applicants from a shock period.
5. We compared it with a more complex model called XGBoost.
6. We turned scores into buckets from A to F and worked out profit at each cut-off.

## What we found
The strongest warning signs are bounced cheques and loans refused elsewhere. Each bounce raises the odds of default by 50 percent. Each refusal raises them by 32 percent. Higher bank balances, growing inflows and a better bureau score lower the risk. Businesses in smaller towns are riskier.

On unseen applicants the model scores 39 on a separation measure called KS, and 0.52 on Gini. The riskiest tenth of applicants contains 38 percent of all future defaulters. Bad rates run from 1.3 percent in bucket A to 27.5 percent in bucket F.

A typical manual policy approves 34.7 percent of applicants with a 2.6 percent bad rate. At that same bad rate, the model approves 56.4 percent. That is 63 percent more approvals.

XGBoost did worse on the test set, 0.738 against 0.762 on a measure called AUC. It memorised the training data.

In the shock period the model still ranked borrowers well, with KS of 38.5. But the type of applicants changed, and hotel and transport loans defaulted 26 to 60 percent more than predicted.

At a cut-off score of 575, about 87 percent are approved with a 4.4 percent bad rate. Per 10,000 applications that is about 52 crore rupees of expected profit, with a range of 22 to 65 crore.

## What the business should do
Use the simple scorecard. Auto approve buckets A and B. Send C and D to a person. Decline F, and E unless there is strong security. Watch every month whether the applicant mix is changing. If it shifts for two months in a row, raise the cut-off to 600 and add extra caution for the weak industries.

## Limits
The relationships were built by us, so real results will differ. Real lenders only see results for loans they approved, which biases models. We used about 20 features, while Lendingkart uses thousands.

## Likely questions
Q: Why not use XGBoost, which Lendingkart uses?
A: With only about 20 well made features, the simple model already captures the signal. XGBoost memorised the training data and did worse. With thousands of features it might win.

Q: What does KS mean?
A: It shows how far apart the scores of good and bad borrowers are. Higher is better, and above 30 was our bar.

Q: How did you set the cut-off?
A: We chose the most profitable score while keeping bad loans at or under 5 percent. Profit is quite flat between 550 and 600.

Q: What is population stability?
A: It checks whether today's applicants look like the ones the model was built on. Here it moved to 0.15, which means watch closely.

Q: Does it work for businesses with no bureau history?
A: Yes, it also works for them in this data, because bank statement signals carry information.

Q: How is profit worked out?
A: Interest earned on good loans minus losses on bad ones. We assume about 65 percent of the exposed amount is lost when a loan fails.

Q: What happens in a crisis like COVID?
A: Ranking stays useful but the predicted default levels go wrong for some industries. Raise the cut-off and recalibrate.

Q: Is it fair to use town size?
A: It carries real risk signal here, but approval rates by group should be watched so that people are not unfairly shut out.

## Words explained
Scorecard: a points system that turns facts about a borrower into a score.
Bad rate: the share of approved loans that default.
Cut-off: the lowest score that gets approved.
Calibration: whether a predicted risk matches what really happens.
AUC and Gini: measures of how well the model ranks risky above safe.
Out of time test: testing on a later period than the training data.
