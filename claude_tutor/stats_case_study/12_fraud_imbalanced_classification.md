# Catching fraud when almost every payment is genuine
Source: stats_case_study/case_studies/12_fraud_imbalanced_classification/notebooks/01_analysis.ipynb, stats_case_study/case_studies/12_fraud_imbalanced_classification/README.md

## In 30 seconds
Only about half a percent of payments are fraud, but they cost money. Analysts can check only a small number of alerts. We built a model and ranked payments by the money at risk. On a later month it caught about a third of the frauds, and about seventy two percent of the fraud money, with three hundred alerts.

## The business problem
The current system uses two simple rules. It raises many alerts and catches little. The bank wants to save more money without giving analysts more work.

## The data
The data is simulated. It is not real customer data. There are one hundred and twenty thousand payments over four months. We trained on the first three months and tested on the fourth, because fraud happens over time and we must predict the future.

## How we solved it
1. We showed why accuracy is useless here. Saying everything is genuine gives over ninety nine percent accuracy and catches nothing.
2. We measured the old rules as a baseline.
3. We compared logistic regression with gradient boosting, using measures that focus on the rare frauds.
4. We tested rebalancing tricks, such as giving fraud more weight, and checked what they did to the probabilities.
5. We put rupee costs on each decision. A missed fraud loses eighty percent of the amount. Each alert costs one hundred and fifty rupees. Analysts can handle one percent of payments.
6. We ranked payments by probability times amount, so big risky payments come first.

## What we found
In the test month there were one hundred and fifty seven frauds in thirty thousand payments. The old rules made about twelve hundred alerts, caught thirty six frauds and saved about seven lakh rupees.
Logistic regression did better than gradient boosting on the rare class measure here.
Rebalancing did not improve the ranking. It made the predicted chances far too high.
The recommended policy used three hundred alerts, caught fifty two frauds and saved about nine point nine lakh. The range for that saving is wide, about five to sixteen lakh. The extra gain over the old rules is about two point eight lakh.
A version with no limit on alerts saved more, about ten point eight lakh, but needed about three times as many checks.
Fraud in online gaming was higher than the model expected in the test month.

## What the business should do
Replace the two rules with the model, rank by expected loss, and send the top one percent to analysts. Do not rebalance. Retrain every month and watch online gaming closely.

## Limits
The data is simulated. The costs are assumptions. There is only one test month with few frauds, so ranges are wide. The winning policy was chosen on that same month, so its saving is a little optimistic. We also assumed analysts stop every fraud they review.

## Likely questions
Q: Why not use accuracy?
A: With so little fraud, a model that does nothing is over ninety nine percent accurate. Accuracy hides the failure.

Q: Why not SMOTE or other oversampling?
A: Changing the class balance inflates the probabilities, and our money rule needs honest probabilities. In our tests rebalancing did not improve ranking.

Q: Why not gradient boosting?
A: We tried it. With only a few hundred frauds to learn from, logistic regression ranked better on the precision and recall measure.

Q: Why not use a cut-off of zero point five?
A: It raised only twenty nine alerts and saved about one point three lakh. The cost of missing fraud is much bigger than the cost of checking.

Q: Why rank by amount as well as probability?
A: A small chance on a very large payment can matter more than a high chance on a tiny one. It focuses analysts where the money is.

Q: Precision is only seventeen percent. Is that bad?
A: It means about one alert in six is real fraud, against about one in two hundred payments overall. Whether that is acceptable is a question of cost.

Q: How would you know the model is getting old?
A: Compare actual fraud with predicted fraud each month, by merchant type. A growing gap means retrain.

Q: What would you do next?
A: Handle the delay before fraud is confirmed, and confirm the result on a new month.

## Words explained
Precision: out of the alerts, how many are really fraud.
Recall: out of all frauds, how many we caught.
Expected loss: chance of fraud times the money that would be lost.
Drift: when behaviour changes and the model slowly stops fitting.
