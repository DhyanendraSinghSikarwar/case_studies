# Testing one campaign across 40 customer groups
Source: stats_case_study/case_studies/19_multiple_testing_segments/README.md, stats_case_study/case_studies/19_multiple_testing_segments/notebooks/01_analysis.ipynb, stats_case_study/case_studies/19_multiple_testing_segments/data/campaign_results.csv

## In 30 seconds
Marketing tested an SMS campaign in 40 customer groups and found seven "winners". With 40 tests, some winners appear by pure luck. After correcting for this, only two groups are solid and four more are worth testing again. The campaign works overall, but the lift is small.

## The business problem
The Head of Cards Marketing wants to keep the campaign only in the seven groups that looked significant, and drop the other 33. The question is how many of those seven are real.

## The data
The data is simulated. It is not real customer data. It covers 40 groups, made of 8 customer types in 5 regions. The test ran in two waves, with about 258,000 customers. Inside each group, half got the SMS and half did not, at random. The outcome is whether the customer took up the product.

## How we solved it
1. We compared SMS and no SMS in each group, because the random split makes this a fair comparison.
2. We simulated a campaign that does nothing, to see how many false winners appear by chance.
3. We applied Holm and Bonferroni, which guard against even one false winner.
4. We applied Benjamini-Hochberg, which limits the share of false winners in the list.
5. We picked winners from wave one and checked them in wave two, to see if they stayed strong.
6. We shrank extreme estimates towards the average, to get more realistic sizes.
7. Because the data is simulated, we could finally compare every method with the truth.

## What we found
Pooled across everyone, the SMS adds about 0.22 percentage points, with a likely range of 0.04 to 0.40.
Seven groups passed the usual 5 percent cut-off.
If the campaign did nothing at all, about two groups would still look like winners, and at least one would in about 87 percent of campaigns.
Holm, Bonferroni and Benjamini-Hochberg at 5 percent all keep only two groups. A looser 10 percent screen keeps six.
Six groups won in wave one with an average lift of 2.39 points. In wave two they averaged 0.88, and only one stayed significant.
Against the truth, eight groups really respond. The uncorrected list found five of them but also two false ones. The strict methods found two, with no false ones.

## What the business should do
Keep the campaign broad. Target the two confirmed groups. Run another wave on the four promising ones. Plan budgets using the shrunken estimates, not the raw ones. Agree the list of tests before looking at results.

## Limits
The data is simulated and this is a single run, so small counts are noisy. Groups overlap in real life. Each group is too small to detect modest effects: the typical group can reliably detect only about 1.65 points.

## Likely questions
Q: What is the multiple testing problem?
A: Each test has a small chance of a false alarm. When you run many tests, those chances add up, so some winners appear by luck.

Q: Why not just use the usual cut-off of 5 percent?
A: It is fine for one planned test. Here we looked at 40 groups and picked the best ones, so the cut-off no longer means what people think it means.

Q: Why not Bonferroni alone?
A: Holm controls the same risk and is never worse. So there is little reason to use plain Bonferroni.

Q: When would you choose Benjamini-Hochberg?
A: When you are screening and can accept a few false finds. You then confirm the shortlist with a new test.

Q: What is the winner's curse?
A: The groups that look best are partly the lucky ones. So their measured effect is usually too high, and it falls in fresh data.

Q: Does "not significant" mean the group does not respond?
A: No. Most groups are too small to detect a modest effect. It means we have no evidence either way.

Q: Why is the overall result trustworthy when the groups are not?
A: It is one planned test on all customers, so it has much more data and no selection from many tries.

Q: A group shows a negative effect. Is the SMS harming it?
A: We cannot say that. No corrected test supports harm.

Q: What is shrinkage?
A: It pulls noisy estimates towards the average. Small groups get pulled more, which usually gives better forecasts of size.

## Words explained
p-value: how surprising the result would be if there were no real effect.
Family-wise error: the chance of at least one false winner in the whole set.
False discovery rate: the expected share of false winners among the winners you report.
Percentage point: the plain difference between two percentages.
Power: the chance of detecting an effect that is really there.
