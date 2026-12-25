# Part two: combined scores and imbalanced data
Source: ml_metrics_casestudy/classification_part2_combined_and_imbalance.md

## In 30 seconds
This part covers F1, F beta, F0.5, F2, G mean, balanced accuracy, MCC, Cohen's kappa and quadratic weighted kappa, with five cases each.

## The business problem
Managers want one number, but each combined number hides an assumption about costs.

## The data
All examples are invented, mostly set in the United Kingdom and Europe.

## How we solved it
1. F scores, which blend precision and recall, with beta setting how much recall matters.
2. G mean and balanced accuracy, which give both classes a say.
3. MCC and kappa, which use all four counts and correct for luck.
4. Weighted kappa, for ordered grades where a big miss is worse than a small one.

## What we found
A rail bearing case shows two models with the same F1 of about 0.615, while their euro costs are about four million and one point six million.
In a delivery case F1 barely differs, 0.958 against 0.968, but MCC is zero for the lazy model and 0.546 for the real one.
Swapping which class is called positive changes F1 from 0.667 to 0.927, while MCC stays 0.600.
In a store comparison, accuracy is 0.90 in both, yet kappa is 0.80 in one and about 0.43 in the other.

## What the business should do
Use F1 only when both kinds of mistake cost about the same. Set beta from the real costs. Use MCC or balanced accuracy for rare events. If money is known, compare money.

## Limits
All of these depend on a chosen cut off. None of them knows the team's capacity.

## Likely questions
Q: Why not F1 for leak alerts where a miss is far costlier?
A: F1 treats both errors equally. An F beta with a high beta picked the cheaper model.

Q: When F0.5 and when F2?
A: F0.5 when false alarms are expensive or visible to customers. F2 when a miss costs about four times a false alarm.

Q: Why not F2 when the team can only check a set number of alerts?
A: F2 ignores capacity. Use precision and recall at that number.

Q: What is the difference between G mean and balanced accuracy?
A: Both use the hit rate on each class. G mean drops to zero if any class is completely missed.

Q: Why is MCC called honest?
A: It uses all four counts and gives zero to a model that always says the same thing.

Q: What is Cohen's kappa for?
A: Agreement beyond luck, such as two annotators or a model against an expert.

Q: Why not compare kappa across stores?
A: It changes with how common the class is, even when hit rates are identical.

Q: When use weighted kappa?
A: For ordered grades. It is weak when under grading and over grading cost different amounts.

## Words explained
Harmonic mean: an average pulled towards the smaller number.
Chance agreement: how often two would agree just by luck.
Ordinal: classes with a natural order.
