# Part four: ranking scores and curves
Source: ml_metrics_casestudy/classification_part4_ranking_and_curves.md

## In 30 seconds
This part covers the ROC curve and AUC, the precision recall curve and its area, average precision, lift, cumulative gain, KS and Gini.

## The business problem
Teams often work down a ranked list with limited time. The score must tell them how good the top of the list is.

## The data
All examples are invented, mostly set in East and South East Asia.

## How we solved it
1. ROC measures, for overall ordering before a cut off is chosen.
2. Precision recall measures, for rare events.
3. Lift and gain, for campaigns and audits.
4. KS and Gini, common in credit scoring.

## What we found
A fraud style model with a good looking ROC point gives precision of only 0.083.
Two counterfeit detectors share an AUC of 0.78, but their average precision is 0.78 and 0.48.
Cutting genuine borrowers out of a test set made precision jump from 0.14 to 0.94, which is false comfort.
A coupon campaign has lift of 4 in the top tenth. A retention case shows high lift can still lose money if those customers would have bought anyway.

## What the business should do
For rare events show precision at your real capacity, with the base rate beside it. Never resample the test set. For offers, measure the extra effect of contacting, not only lift.

## Limits
Precision, average precision and lift change with how common the event is. KS and AUC are noisy on tiny samples.

## Likely questions
Q: What does AUC mean?
A: The chance that a random positive is scored above a random negative.

Q: Why not ROC AUC for rare fraud?
A: False alarms are divided by a huge number of genuine cases, so they look harmless.

Q: What is the baseline for the precision recall area?
A: The share of positives. A value of 0.35 can be excellent if only 3 percent are positive.

Q: Why not lift to compare two campaigns?
A: The highest possible lift depends on how rare the event is.

Q: What does a gain of 0.70 at 30 percent mean?
A: Contacting the top 30 percent reaches 70 percent of the real cases.

Q: What is KS?
A: The widest gap between the hit rate and the false alarm rate over all cut offs.

Q: Why not use the KS cut off in production?
A: It assumes both mistakes matter equally. When a miss is very costly, another cut off can be far cheaper.

Q: How is Gini linked to AUC?
A: Gini is twice AUC minus one.

Q: Do these scores check that probabilities are right?
A: No. They only check order. Use calibration for that.

## Words explained
Ranking: sorting cases from most to least likely.
Decile: one tenth of the list.
Uplift: the extra result caused by your action.
