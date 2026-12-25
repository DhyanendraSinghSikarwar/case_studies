# Catching payment fraud in real time
Source: ml_industry_case_studies/finance/02_finance_fraud_detection.md

## In 30 seconds
A payments app must decide in a fraction of a second whether a payment is fraud. The plan is a model that scores each payment and chooses one of three actions: allow, ask for an extra check, or block. It aims to catch 75 percent of fraud money instead of 45 percent, while bothering half as many good customers.

## The business problem
The company is PayNest, which is made up. It handles about 10 lakh payments a day. Today's 140 hand written rules catch about 45 percent of fraud value. About 51 crore rupees of fraud still gets through each year. The rules also wrongly challenge about 1.1 percent of good payments, costing about 16 crore rupees a year.

## The data
This is a written case study with teaching numbers, not a real data set.
The imagined data has about 18 crore transactions over six months, with only about 0.04 percent fraud. Fraud is confirmed by complaints, chargebacks, analysts or known mule accounts. A mule account is one used to receive stolen money.

## How we solved it
1. Label fraud only after a 45 day waiting period, because complaints arrive late.
2. Make features about speed and newness, such as payments in the last ten minutes, a new device, or a new payee.
3. Start with the rules and a simple logistic regression as benchmarks.
4. Use gradient boosting, many small decision trees added together, as the main model.
5. Add an anomaly score to flag behaviour unlike anything seen before.
6. Keep the rules as a safety net. If the model does not answer in 60 milliseconds, the rules decide.
7. Test on later months, then run silently on live traffic before acting.
8. Retrain every two weeks, since fraudsters keep changing tactics.

## What we found
These are targets and planned figures. Catching 75 percent leaves only 25 percent of fraud money going through, about 28 crore less fraud. Since about a fifth would have been recovered anyway, the net saving is about 22 crore. False alarms fall from 1.1 to 0.5 percent, saving about 8 crore. The total is about 30 crore rupees a year, before the cost of extra checks and engineering.

## What the business should do
Treat the score cut-off as a business decision based on review capacity and cost. Ask for an OTP in unclear cases instead of blocking. Show analysts the top three reasons for each alert.

## Limits
Blocked payments never get a true label, so a small random sample must be reviewed. Customer liability rules are changing, with new RBI directions due from January 2027, so the current text should be checked. All figures are teaching numbers.

## Likely questions
Q: Why not use accuracy?
A: Calling every payment genuine would be 99.96 percent accurate and catch nothing. We use precision and recall, and the fraud money caught at a fixed alert rate.

Q: Why not ROC AUC?
A: With so few frauds it looks excellent even for weak models. The precision recall curve shows real quality.

Q: Why not a deep sequence model?
A: It is slower, costlier and harder to explain. Boosting on well built features is enough at first.

Q: Why not anomaly detection alone?
A: It raises too many false alarms by itself. It works well as a second signal.

Q: How do you handle the imbalance?
A: Keep every fraud row, sample about one in twenty good rows for training, then correct the probabilities. Never resample the test set.

Q: What if a brand new fraud trick appears?
A: Rules and anomaly scores react first. Analysts label the first cases quickly and the model is retrained.

Q: Why split the test by time?
A: Fraud patterns change. A random split would make the model look better than it will be.

Q: Can we reach 100 percent?
A: No. Each extra bit of fraud caught costs many more false alarms, so we balance the two.

## Words explained
Recall: the share of fraud we catch.
Precision: the share of alerts that are truly fraud.
Step-up: an extra check such as an OTP.
Latency: how long the decision takes.
