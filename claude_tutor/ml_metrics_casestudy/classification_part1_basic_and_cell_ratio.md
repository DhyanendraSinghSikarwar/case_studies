# Part one: the four counts and the basic rates
Source: ml_metrics_casestudy/classification_part1_basic_and_cell_ratio.md

## In 30 seconds
This part covers the confusion matrix, accuracy, error rate, precision, recall, specificity, false positive rate, false negative rate and negative predictive value. Each has five business cases.

## The business problem
Each rate answers a different question. Using the wrong one can approve a bad model or reject a good one.

## The data
All examples are invented. Most are set in the United States and Canada.

## How we solved it
1. The confusion matrix first, because it holds all the raw counts.
2. Accuracy and error rate, which work when classes are balanced and mistakes cost about the same.
3. Precision and recall, for alarm quality and coverage.
4. Specificity, false positive rate, false negative rate and negative predictive value, for how we treat the innocent and the missed.

## What we found
A drug alert model is 95.2 percent accurate, yet always saying no scores 97.6 percent.
A lender's model looks worse than doing nothing on accuracy, 92 against 96 percent, but saves 648 thousand dollars.
A fake account detector with 99 percent specificity still has only 1.6 percent precision, because genuine users vastly outnumber bots.
The same pharmacy model has precision of 66.7 percent in city stores and 29.6 percent in rural stores, only because the problem is rarer there.

## What the business should do
Show the four counts with money attached. Use precision when false alarms are costly. Use recall when misses are costly. Recheck precision and negative predictive value when you move to a new population.

## Limits
Every rate here depends on one cut off. Small test sets give very wide uncertainty. For example, seven caught out of eight could truly be anywhere from about 53 to 98 percent.

## Likely questions
Q: What is in a confusion matrix?
A: Hits, false alarms, misses and correct rejections. All other basic rates come from these four.

Q: Why not accuracy for driver fatigue events on two trips in a hundred?
A: Saying never gets 98 percent accuracy and catches nothing.

Q: Why not the confusion matrix alone to compare two ranking models?
A: It shows one cut off only. If people work down a ranked list, use ROC AUC or precision at the top.

Q: Why can flagging everyone give perfect recall and still be bad?
A: It catches all cases but wastes money on everyone. In the mailing example a targeted list earned more profit.

Q: When is specificity the key number?
A: When wrongly flagging innocent people is the main harm, such as drug tests for athletes.

Q: What is the difference between false positive rate and false discovery rate?
A: The first is the share of genuine cases wrongly flagged. The second is the share of alarms that are wrong, and it can be huge even when the first is tiny.

Q: When do you use negative predictive value?
A: When you act on a clear result, such as sending a patient home or paying a claim without a check.

Q: Why not compare raw false alarm counts between two regions?
A: Bigger regions have bigger counts. Compare rates instead.

## Words explained
True positive: a real case that was caught.
False positive: a false alarm.
False negative: a miss.
True negative: a genuine case correctly left alone.
