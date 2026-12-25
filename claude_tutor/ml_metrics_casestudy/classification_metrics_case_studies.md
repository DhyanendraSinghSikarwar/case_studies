# Choosing a classification metric, the guide
Source: ml_metrics_casestudy/classification_metrics_case_studies.md

## In 30 seconds
This is the index and selection guide for 45 classification metrics. Each has five business case studies, 225 in total. 126 show where the metric fits and 99 show where it misleads. The cases sit in five part files.

## The business problem
Managers need to pick or question a metric without reading formulas all day.

## The data
All case numbers are invented for teaching.

## How we solved it
1. Grouped the metrics into five parts: basic counts, combined scores, probability scores, ranking scores, and many class scores.
2. Gave each metric good and bad cases, because knowing when not to use it matters most.
3. Added a comparison table, a decision flow, common mistakes and a business cheat sheet.

## What we found
The key split is what the business consumes. A yes or no action needs precision, recall or cost. A ranked list needs lift, gain or precision recall scores. A probability used in a calculation needs log loss, Brier score and calibration. Many classes need macro, micro or weighted averages.
Four metrics were added beyond the source course: quadratic weighted kappa, expected cost, Gini and top K accuracy.

## What the business should do
Write down the decision the model drives and the cost of each mistake. Then choose the metric. Choose the cut off on validation data and report once on untouched test data.

## Limits
The comparison table gives rules of thumb, not laws.

## Likely questions
Q: Which metric for rare dangerous events?
A: Recall, or F2 which leans towards recall. Watch precision so the review team is not flooded.

Q: Which metric when blocking a good customer is very bad?
A: Precision, F0.5 or specificity.

Q: Which for a campaign with a fixed budget?
A: Lift, cumulative gain or precision at the number you can contact.

Q: Which for credit scorecards?
A: KS, Gini or ROC AUC for ranking. Add calibration if the probability is used for pricing.

Q: Why not micro average when rare classes matter?
A: The big classes dominate it, so a failing rare class hardly shows.

Q: Why not exact match accuracy for tagging?
A: One wrong tag fails the whole item. Hamming loss or Jaccard shows partial success.

Q: Is F1 always good for imbalance?
A: No. It treats a miss and a false alarm as equally bad and ignores correct negatives. If costs differ, use expected cost or F beta.

Q: What is the most common mistake?
A: Reporting accuracy on imbalanced data.

## Words explained
Prevalence: how common the event is.
Lift: how much better than random picking.
Calibration: whether stated chances match what happens.
