# Classification metrics, the full course
Source: ml_metrics_casestudy/1_classification metrics.md

## In 30 seconds
This is a long course on how to judge a model that sorts things into classes, such as fraud or not fraud. It starts with four counts, builds every metric from them, then covers probabilities, ranking, many classes and imbalanced data. It ends with industry examples and more than a hundred interview questions.

## The business problem
A single score can look great while the model is useless. You need the metric that matches the cost of each mistake.

## The data
The numbers are small invented examples, not real data. The main one has one hundred patients. Twenty are diseased. The model catches fifteen and misses five. It raises ten false alarms and correctly clears seventy. A second example has twenty scored samples, eight of them positive.

## How we solved it
1. Start with the confusion matrix, the four counts, because every yes or no metric comes from it.
2. Then basic scores: accuracy and error rate, to see why they can mislead.
3. Then precision, recall, specificity and the related rates, because each answers one business question.
4. Then combined scores such as F1, balanced accuracy and MCC, when one number is needed.
5. Then probability scores such as log loss, Brier score and calibration, when the probability itself is used.
6. Then ranking scores such as ROC AUC, precision recall AUC, lift and KS, when you work down a list.
7. Then averaging for many classes, scores for many labels, and how to choose the cut off.
8. Finally a decision guide, case studies, interview questions and a cheat sheet.

## What we found
On the hundred patients, accuracy is 0.85. Precision is 0.60, recall is 0.75, specificity is 0.875 and F1 is about 0.67. MCC is about 0.58.
On the twenty scored samples, ROC AUC is about 0.82, average precision about 0.77 and KS about 0.54.

## What the business should do
Ask three things. Which mistake costs more? How rare is the event? Do we act on a yes or no, on a ranked list, or on the probability? For rare events, report precision and recall or the precision recall curve, not accuracy. Choose the cut off from cost or team capacity, not from habit.

## Limits
The examples are tiny and invented. Some code snippets are sketches that need your own variables, such as a fitted model or your own scores. Rules of thumb about good and bad values depend on the field.

## Likely questions
Q: Why is accuracy risky on rare events?
A: With one percent fraud, saying nothing is fraud scores ninety nine percent and catches nothing. Use recall, precision and the precision recall curve.

Q: What is the difference between precision and recall?
A: Precision asks how many of your alarms were real. Recall asks how many of the real cases you caught. Lowering the cut off usually raises recall and lowers precision.

Q: Why does F1 use a harmonic mean?
A: The harmonic mean stays close to the smaller number. A model with perfect precision and almost no recall gets an F1 near zero.

Q: Why not ROC AUC for fraud?
A: It divides false alarms by the huge number of genuine cases, so they look small. The precision recall view shows how much analyst time is wasted.

Q: Why not just use a cut off of one half?
A: The right cut off depends on costs. If a false alarm costs five and a miss costs five hundred, and probabilities are well calibrated, the best cut off is about one percent.

Q: What is the difference between log loss and the Brier score?
A: Both judge probabilities. Log loss punishes a confident wrong answer without limit, while the Brier score is capped at one for each case.

Q: Can a model rank well and still have bad probabilities?
A: Yes. Ranking scores only look at order. Calibration can fix the probabilities without changing the order much.

Q: Macro, micro or weighted average?
A: Macro gives every class one vote, so rare classes count. Micro counts every case, and with one label per case it equals accuracy. Weighted follows class sizes.

Q: Why not SMOTE, meaning made up extra rare cases?
A: It changes the class mix the model learns, so probabilities come out too high. If you use it, recalibrate on data with the natural mix.

Q: How do you turn metrics into a business case?
A: Put a money value on each of the four counts. Then report net saving against what happens today.

## Words explained
Positive: the thing you are looking for.
Precision: share of alarms that are real.
Recall: share of real cases caught.
Specificity: share of genuine cases left alone.
Calibration: whether a thirty percent chance really happens about thirty percent of the time.
Threshold: the score above which you say yes.
