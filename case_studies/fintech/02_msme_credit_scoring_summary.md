# My notes: Scoring small businesses for loans

Simple notes in my own words. The case study is not finished yet. More will be added.

## Session 1: 25 December 2026

### 1. What is the goal?
- Many small businesses cannot get loans. Manual checking is slow and many have little credit history.
- I need: a risk score for each business, a cut-off, and a plan for a shock like COVID.
- The model predicts the **probability of default**. So it is a **classification** problem.

### 2. Features I would build
- Income and expense trends over 2 to 3 years, profit or loss.
- Transaction categories (where money comes from and where it goes).
- Bounced cheques, low balances, growth (strong signals).
- Tax filing vs bank inflow. A mismatch is a red flag.
- Cash vs online: **only test it**. Many honest small shops use cash.

### 3. Labels: who is good, who is bad?
- Use past loans and their repayment.
- Fix **one rule for everyone**.
- Example: more than 90 days late within the first 12 months = defaulter.

### 4. Splitting the data
- Train, validation, test. Tune on validation, check on test.
- Split **by time**: learn from the past, test on the future.
- Threshold: giving a bad loan costs more than missing a good one.

### 5. Selection bias (I was confused here)
- Only **approved** businesses have a repayment result.
- **Rejected** businesses never got a loan, so they are missing from training.
- It is not about new vs old businesses.
- Example: the old process rejected 100 shops. Maybe some would have repaid. The model never learns this.

**Fix: reject inference**
1. Train on approved businesses.
2. Score the rejected ones (a guess, not a test).
3. Give them estimated labels.
4. Train a **new model from scratch** on both groups. Give guessed rows a lower weight.
5. Judge the model only on approved businesses (real labels).

The cleanest fix: approve a small pilot of borderline cases and watch them.

### 6. Shock like COVID
- Check drift (has the data changed?) with **KS** or **PSI**.
- Also check the size of the change, not only the test result.
- Repayment results come late, so retraining cannot be immediate.

Meanwhile:
1. Give smaller loans and limit total lending.
2. Make the cut-off stricter.
3. Watch early warnings: bounced cheques, falling inflows, first late payment. Alerts flag them, people review them.

Before any shock: **stress test**. Example: "If inflows fall 30%, how many businesses become risky?"

## Session 2: 26 December 2026

### 7. Which model?
- **Scorecard** (logistic regression): points add up to a score. Easy to explain. Start here as the baseline.
- **XGBoost**: many trees, captures non-linear patterns. Harder to explain. **SHAP** helps.
- Do not use plain k-fold on time data. It trains on the future. Use rolling windows: train Jan-Jun, test Jul; train Jan-Jul, test Aug.
- Rule of thumb, not a law: AUC gain of 0.01 to 0.02 is usually not worth it. 0.03 to 0.05 or more is worth thinking about.
- Also check money: at the same bad-loan rate, how many more businesses get approved?
- Production: backtest, then **shadow mode** (new model scores silently), then a small share of real applicants (**champion vs challenger**).

### 8. Precision and recall (defaulter = positive)
- **Recall**: of all real defaulters, how many did I catch?
- **Precision**: of those I called defaulters, how many really are?
- Example: 100 real defaulters. I flag 80, and 30 are real. Recall = 30/100. Precision = 30/80.
- Higher threshold: precision usually goes up, recall goes down.
- Lower threshold: recall goes up, precision usually goes down.
- They are equal when the number I flag = the number of real defaulters.
- The **PR curve** helps me pick the threshold.

### 9. ROC and AUC
- **ROC curve**: true positive rate (recall) on the y-axis, false positive rate (good ones wrongly flagged) on the x-axis. Each point is one threshold.
- **AUC**: area under that curve.

**How to get AUC step by step**
1. Give every business to the model. It returns a default probability.
2. I already know who really defaulted.
3. Make every pair of one defaulter and one good business.
4. If the defaulter has the higher number, the pair is correct. A tie counts half.
5. AUC = correct pairs / total pairs.

**Small example**
- Defaulters: A = 0.8, B = 0.7
- Good: X = 0.1, Y = 0.2, Z = 0.3
- Pairs = 2 x 3 = 6. All correct, so AUC = 6/6 = 1.0
- If Z = 0.75, pair B-Z is wrong. AUC = 5/6 = 0.83

**Big example**: 100 defaulters x 900 good = 90,000 pairs. 72,000 correct = AUC 0.8.

**Meaning**: 1.0 perfect, 0.5 random, below 0.5 backwards. Around 0.7 is a usual minimum. Above 0.9, check for **data leakage** (a feature that secretly knows the answer).

### 10. Three uses of AUC

**Use 1: compare models**
- Same test data for both. Scorecard 0.75, XGBoost 0.85: XGBoost ranks 10 more pairs correctly out of 100.
- Why not accuracy? With 100 defaulters in 1,000, a model saying "all good" gets 90% accuracy. Its AUC is 0.5.

**Use 2: trust the ranking**
- Line up businesses from low risk to high risk.
- Good model: defaulters sit mostly at the high end, so cut-offs and grades (A to F) work.
- Poor model (0.5 or 0.6): defaulters are spread everywhere, so the "safe" group still has many of them.
- AUC does not choose the cut-off. It only checks the order.

**Use 3: watch the model over time**
- Example: January 0.80, March 0.79, May 0.65. The model is failing.
- Drift tests warn early. AUC confirms later, when repayment results arrive.

### 11. What to do after drift (not always retraining)
1. **Change cut-off and loan limits.** Same model, stricter rules. Fast.
2. **Recalibrate.** Same model, correct its probabilities.
3. **Retrain** on newer data (old data can be included).
4. **Rebuild** with new features.

### 12. Recalibration
- The model says 10% risk, but now 20% of such businesses default.
- Threshold change moves the decision line. Recalibration changes the **probability itself**.

Steps:
1. Take recent businesses with known results.
2. Group them by model score.
3. Count the real default rate in each group.
4. Learn a correction from score to real rate.

**Platt scaling**: a small logistic regression on the score. Smooth S-shape. Works with less data.

**Isotonic regression** (I was still unclear)
- Only rule: a higher score must never get a lower corrected risk.
- If a group breaks the rule, merge it with its neighbour and average them.

| Score group (100 businesses each) | Real defaults | After isotonic |
|---|---|---|
| 0.10 | 20% | 20% |
| 0.20 | 40% | 35% |
| 0.30 | 30% | 35% |
| 0.40 | 50% | 50% |

- 0.20 and 0.30 are in the wrong order (40% then 30%), so both become 35%.
- The result looks like steps. It needs more data than Platt.

## Still left
- Grades A to F and decisions (approve, review, reject)
- Profit and the best cut-off
- Final results and limits of the case study
