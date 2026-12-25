# What correlation can and cannot tell us about card spending
Source: stats_case_study/case_studies/05_correlation_card_spend/notebooks/01_analysis.ipynb, stats_case_study/case_studies/05_correlation_card_spend/README.md, data in stats_case_study/case_studies/05_correlation_card_spend/data/

## In 30 seconds
Three growth ideas were each built on a correlation, and none holds up. Raising everyone's card limit would add very little spend. App users do not really spend less. Age does matter. A fourth claim, that marketing drives spend, rests on two things that simply both grew.

## The business problem
The cards team proposed raising all limits by 30 percent, cutting the app budget, and stopping age based targeting.

## The data
The data is simulated. It has 6,000 cardholders and 36 months of marketing and spending totals. It includes 15 spends typed in the wrong unit and 12 corporate style cards.

## How we solved it
1. We fixed the unit errors and set the corporate cards aside, because a few extreme rows can swing a correlation.
2. We compared the usual correlation with the rank correlation, which resists extreme values.
3. We held income fixed, to see whether limit and spend are linked beyond that.
4. We checked who got limit increases, and how many customers are near their limit.
5. We looked inside each customer segment for the app question.
6. We plotted age against spend to find curved patterns, and compared monthly changes for marketing.

## What we found
The limit to spend correlation moves from about 0.41 to 0.86 depending on those unusual rows. The rank measure stays near 0.70.
With income held fixed it drops to about 0.23.
Only about 4.9 percent of customers use 85 percent or more of their limit. Reading the correlation as cause suggests 27 percent more spend. The simulated true effect is about 1.5 percent.
Across all customers, more logins go with less spend, at minus 0.12. Within each segment it is positive, from 0.36 to 0.58.
Age has almost no straight line correlation, but spending peaks in the early forties.
Marketing and spend correlate at 0.91 in levels, but only 0.17 in month to month changes, which is not clearly different from zero.

## What the business should do
Do not raise all limits. Test increases on near limit, low risk customers at random. Keep app spending and test app campaigns. Keep age targeting. Fix the dashboard.

## Limits
The data is a snapshot. Engagement is measured only by logins. There are only 36 months. The true limit effect is known only because the data is simulated.

## Likely questions
Q: The correlation is 0.7. Why will raising limits not raise spend?
A: Income drives both limit and spend, and the bank also raises limits for big spenders. Most customers are nowhere near their limit anyway.

Q: What is the difference between Pearson and Spearman?
A: Pearson measures a straight line link and is sensitive to extreme values. Spearman uses ranks, so one huge value counts no more than being the largest.

Q: What is a partial correlation?
A: It is the link between two things after removing what a third thing explains. Here we removed income.

Q: How can the pooled app result be negative when every group is positive?
A: Mass card customers log in a lot and spend little. Mixing them with richer segments creates a false downward pattern. This is Simpson's paradox.

Q: Why does zero correlation not mean no relationship?
A: Correlation only measures straight lines. A rise followed by a fall cancels out.

Q: Why not just remove all outliers?
A: They are of two kinds. The unit errors are mistakes to fix. The corporate cards are real but a different group, so we analyse them separately.

Q: Why not use a regression instead?
A: Regression helps hold income fixed, but it still cannot prove cause from this data. An experiment can.

Q: Why is the marketing correlation spurious?
A: Any two series that grow over time will look linked. Comparing changes removes the shared trend.

Q: With thousands of customers, what does a significant correlation mean?
A: Only that it is probably not zero. Age is significant here yet explains almost nothing as a straight line.

## Words explained
Correlation: how closely two numbers move together, from minus one to one.
Confounder: a third thing that drives both.
Reverse causality: the effect runs the opposite way to what you assumed.
Spurious: a link with no real connection behind it.
