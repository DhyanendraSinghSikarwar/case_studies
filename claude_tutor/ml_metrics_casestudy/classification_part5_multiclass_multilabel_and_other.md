# Part five: many classes, many labels and other scores
Source: ml_metrics_casestudy/classification_part5_multiclass_multilabel_and_other.md

## In 30 seconds
This part covers macro, micro and weighted averages, Hamming loss, Jaccard, exact match accuracy, Youden's J, diagnostic odds ratio, Dice and top K accuracy.

## The business problem
With several classes or tags, one headline can hide total failure on the class that matters most.

## The data
All examples are invented, from many countries.

## How we solved it
1. Three ways to average class scores.
2. Scores for items with several tags.
3. Cut off and test quality measures from medicine.
4. Overlap scores for images, and top K for suggestion lists.

## What we found
A nurse phone line is 87 percent accurate, but macro F1 is only about 0.63 because it finds one emergency in five.
A forged ID class with a score of zero still sits inside a weighted F1 of about 0.91.
With 25 tags and 96 percent per tag accuracy, only about 36 percent of items are fully right, if tag errors are independent.
An image overlap score for one and the same model can be 0.48, 0.80 or 0.88, depending on how empty images are counted.

## What the business should do
Always show results per class. Use macro when rare classes matter. Use micro when every decision costs the same. State the rule for empty images and the number of suggestions shown.

## Limits
Rare classes with very few examples make macro averages jumpy. Overlap scores do not say where the errors are.

## Likely questions
Q: Macro or weighted?
A: Macro gives each class equal say. Weighted follows how often each class appears.

Q: Why is micro F1 the same as accuracy?
A: With one label per item, every error is one false alarm and one miss together. With many labels this is not so.

Q: Why not Hamming loss with thousands of possible tags?
A: Predicting nothing already looks almost perfect.

Q: How do Jaccard and Dice differ?
A: Both measure overlap and ignore correct negatives. Dice is never lower, and they rank models the same way on a single case.

Q: Why not Youden's J to set a fraud cut off?
A: It treats both errors as equal. When a miss costs a hundred times more, the best J point can cost far more.

Q: Why not the diagnostic odds ratio to decide deployment?
A: It hides the balance between catching and clearing, and says nothing about precision.

Q: When is top K accuracy right?
A: When a person sees K options and picks. Not when the system acts on the first guess.

Q: When is exact match useful?
A: When a partly right answer is worthless, such as automatic approval.

## Words explained
Support: number of true examples in a class.
Multi label: one item can have several tags.
Sensitivity: share of real cases caught.
