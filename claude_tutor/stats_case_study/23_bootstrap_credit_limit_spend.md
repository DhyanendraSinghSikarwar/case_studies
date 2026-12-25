# What a higher credit limit does to card spending
Source: stats_case_study/case_studies/23_bootstrap_credit_limit_spend/README.md, stats_case_study/case_studies/23_bootstrap_credit_limit_spend/notebooks/01_analysis.ipynb, stats_case_study/case_studies/23_bootstrap_credit_limit_spend/data

## In 30 seconds
A 25 percent higher limit raised typical spending by about 9 percent. Average spending also seemed higher, but that number is very uncertain because a few very big spenders dominate it. We used the bootstrap to put honest ranges on each measure.

## The business problem
Finance wants to know what a limit increase does to spending, with ranges, for the average, the typical customer, big spenders and spending per rupee of limit. A small Western region pilot wants the same answers.

## The data
The data is simulated. The main test has 5,000 customers, split at random into 2,500 with the increase and 2,500 without. The pilot has 60 and 60. Spending is very uneven. About 5 percent spend nothing, and the top 1 percent hold about 15 percent of all spending.

## How we solved it
1. We looked at the shape of spending. It is heavily skewed, with a few giant spenders.
2. We used the bootstrap. We redraw customers from our own sample thousands of times and recalculate each measure.
3. We resampled each group separately, to respect the random split.
4. We compared interval methods, including one called BCa that corrects for bias and skew.
5. We repeated the work on the tiny pilot.
6. We simulated to test how often the ranges really contain the truth.

## What we found
The median, meaning the middle customer, spent about 1,382 rupees more a month, range about 250 to 2,500.
The average rose about 2,000 rupees, range about minus 1,100 to plus 5,700. That includes zero.
Spending per rupee of limit fell by about 3.2 points.
The share spending over 50,000 rupees rose 1.5 points, but the range includes zero.
The pilot showed a 12,600 rupee rise in the average, far too high. Its ranges contained the truth for only 4 of 7 measures. The main test managed 7 of 7.
For skewed data with 30 points, common 95 percent ranges for the average contained the truth only about 85 to 88 percent of the time. A method called bootstrap-t did better, at 91.

## What the business should do
Report the typical spending rise and the lower use of the limit as firm findings. Always show the range with the average. Do not decide anything from the small pilot. Track missed payments before rolling out.

## Limits
Spending was measured for only three months. The money view ignores credit losses. The data is simulated. Customers are assumed to behave independently.

## Likely questions
Q: What is the bootstrap in simple words?
A: Treat your sample like the population. Draw from it again and again, with repeats, and see how much your answer moves.

Q: Why not just use a t-test range?
A: It works for the average in a large sample. It does not easily give ranges for medians or ratios.

Q: Why report the median and the average both?
A: The median shows the typical customer. The average drives total spending and revenue.

Q: Why is the average so uncertain?
A: A handful of very big spenders can fall into one group by chance and move it a lot.

Q: Can the bootstrap fix a small sample?
A: No. It can only reuse what is in the sample. If the big spenders are missing, it cannot invent them.

Q: When does the bootstrap fail?
A: It fails for the maximum value, for very tiny samples, and for data linked over time unless you resample blocks.

Q: What did extra revenue look like?
A: About 385 rupees per customer a year from card fees, with a range from about minus 220 to plus 1,100. So it is not proven.

Q: Why is lower spending per rupee of limit important?
A: Spending grew less than the limit. The lender now has more money at risk for each rupee spent.

## Words explained
Median: the middle value.
Skewed: lopsided, with a long tail of very large values.
Bootstrap: resampling your own data to measure uncertainty.
BCa: a bootstrap range adjusted for bias and skew.
Utilisation: how much of the limit gets used.
