# Are some branches slower, and does the new workflow help?
Source: stats_case_study/case_studies/15_branch_processing_nonparametric/notebooks/01_analysis.ipynb, stats_case_study/case_studies/15_branch_processing_nonparametric/README.md

## In 30 seconds
Loan processing times have a few very long cases that distort averages. A usual test of averages found no difference between branches. A test based on typical times found that two branches are clearly slower. The new workflow saves a typical officer about a day.

## The business problem
Management asks two things. Do branches differ in how long they take to process loans? Did a new workflow make officers faster?

## The data
The data is simulated. It is not real data. There are one hundred and ninety loans from five branches. A separate pilot covers twenty officers, before and after the new workflow.

## How we solved it
1. We plotted the times and saw a long tail, with a few loans stuck for weeks.
2. We decided the business cares about the typical loan, so we chose methods about typical values.
3. For five branches we used the Kruskal Wallis test, which works on ranks, so one extreme value cannot dominate.
4. We then compared pairs of branches with a correction for multiple testing.
5. For the workflow, each officer was compared with themself, using the Wilcoxon signed rank test and the sign test.
6. We ran simulations to see which tests work best when the data has outliers.

## What we found
The typical, or median, time was about six days in Andheri and Vashi, seven in Borivali, about eight in Thane and about ten in Panvel.
The test of averages gave no clear difference. The rank test gave a clear one.
A Panvel loan is slower than a loan from another branch roughly three times out of four or more. Thane is slower about two times out of three.
In the pilot, eighteen of twenty officers got faster. The typical gain was about one point one days, around twelve percent.
One officer became sixteen days slower because of a system migration. That one person made the usual paired test say nothing had changed.

## What the business should do
Roll out the workflow, after fixing the migration problem. Review how Panvel and Thane work. Track stuck loans separately, because they are a different problem from typical speed.

## Limits
The data is simulated. Branches may handle different kinds of cases. The pilot has no comparison group, covers only twenty officers and lasts one month.

## Likely questions
Q: Why not a t test or analysis of variance?
A: A few very long loans inflate the spread and hide the differences. Rank methods are much less affected.

Q: Why not just delete the outliers?
A: They are real stuck loans and real experiences. It is better to use a method that handles them and report them.

Q: Why not take logs?
A: Logs also worked here and agreed with the rank test. Rank tests need fewer assumptions.

Q: Does Kruskal Wallis compare medians?
A: Strictly it checks whether one group tends to give larger values than another. It matches a comparison of medians only when the shapes are similar.

Q: Why pair the officers?
A: Officers differ a lot from each other. Comparing each with their own past removes that noise.

Q: Are rank tests always better?
A: No. With clean bell shaped data the t test is slightly stronger. With heavy tails or outliers, the rank tests did better in our simulation.

Q: Can we say the workflow caused the gain?
A: Not for certain. There was no comparison group, so other changes that month could play a part.

Q: What about the officer who got slower?
A: The cause was a system migration, not the workflow. We report that case openly and fix the migration.

## Words explained
Median: the middle value.
Non parametric: methods that do not assume a particular shape for the data.
Paired test: comparing the same person before and after.
Outlier: a value far from the rest.
