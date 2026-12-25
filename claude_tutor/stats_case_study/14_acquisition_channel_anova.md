# Which channel brings the best credit card customers?
Source: stats_case_study/case_studies/14_acquisition_channel_anova/notebooks/01_analysis.ipynb, stats_case_study/case_studies/14_acquisition_channel_anova/README.md

## In 30 seconds
Someone proposed doubling spend on aggregator websites and cutting social media, because aggregator customers earn the bank the most. After adjusting for income and counting acquisition cost, the opposite is true. The partner co-brand channel is best and the aggregator is worst.

## The business problem
The bank gets customers through five channels: branch, search, social media, aggregator websites and a partner co-brand. It wants to move its marketing budget wisely.

## The data
The data is simulated. It is not real customer data. There are six thousand customers, with first year revenue, income and channel. Acquisition cost per customer is given for each channel.

## How we solved it
1. We did not run ten separate comparisons between pairs, because that raises the chance of a false alarm to about thirty percent.
2. We used analysis of variance, which tests all five groups at once.
3. Because the spread differed a lot between groups, we also used Welch's version, which does not assume equal spread.
4. We then compared pairs with a correction for multiple testing.
5. We compared customers at the same income, because channels attract different incomes.
6. We subtracted acquisition cost to find value per customer and per rupee.

## What we found
Average first year revenue was about three thousand three hundred rupees for the aggregator, about three thousand one hundred for search, about three thousand for branch and partner, and about two thousand two hundred for social media.
The differences are real, but channel explains only about one percent of the variation between customers.
Only social media is clearly lower, by roughly eight hundred and sixty to eleven hundred rupees.
At the same income, the aggregator earns about six hundred and sixty rupees less than branch, and partner about two hundred and ninety more.
After acquisition cost, value per customer was about two thousand one hundred and fifty for partner, thirteen hundred for search, eleven hundred for social, eight hundred and fifty for branch and only four hundred for the aggregator.

## What the business should do
Do not double the aggregator and do not cut social media. Grow the partner channel as far as it can go. Before moving much money, run a controlled test by region or by week.

## Limits
The data is simulated. Customers were not randomly assigned to channels. We know average cost and value, not the value of the next rupee spent. Only the first year is counted. The income adjustment assumes income matters the same way in every channel, and that was not tested.

## Likely questions
Q: Why not several t tests?
A: Ten tests give about a thirty percent chance of at least one false alarm. One overall test keeps that risk near five percent.

Q: Why Welch and not the ordinary analysis of variance?
A: The aggregator's spread was about twice the others. Welch does not need equal spreads. Both agreed here.

Q: The result is significant, so is it important?
A: Significance says the difference is unlikely to be chance. The size is small compared with differences between customers, but it still adds up across many customers.

Q: Why adjust for income?
A: The aggregator attracts richer customers, who spend more anywhere. Comparing at the same income shows what the channel itself brings.

Q: Why not a non parametric test instead?
A: The question is about average revenue, which drives total money, and the groups are large. Rank tests answer a different question.

Q: Will moving money to partner give the same return?
A: Not necessarily. The next customer may cost more or be worth less than the average one. That is why we suggest a test.

Q: Why keep social media if its customers earn less?
A: It is cheap to acquire them. Per rupee it returns more than the branch or the aggregator.

Q: What would you do next?
A: Run the budget shift experiment and extend the view to lifetime value.

## Words explained
Analysis of variance: a test of whether several group averages differ.
Effect size: how big a difference is, not just whether it exists.
Confounding: a third factor, like income, that muddles a comparison.
Marginal return: what the next rupee brings.
