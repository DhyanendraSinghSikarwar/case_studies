# What to do when income is missing from loan applications
Source: stats_case_study/case_studies/17_missing_income/notebooks/01_analysis.ipynb, stats_case_study/case_studies/17_missing_income/README.md

## In 30 seconds
About a quarter of loan applications have no income, and the gap is not random. Deleting them or filling in the average both give wrong answers. For understanding the effect of income, use multiple imputation that includes the outcome. For scoring new applicants, fill the gap and add a flag saying income was missing.

## The business problem
The credit team wants to delete applications without income, or fill in the average, and asks if that is enough.

## The data
The data is simulated. It is not real customer data. There are eight thousand applications with a known default result. A separate answer key holds the true incomes, used only at the end to grade the methods.

## How we solved it
1. We measured how much is missing. Income was missing for about twenty three percent.
2. We checked who leaves it out: more gig and self employed workers, agent and online applications, and people who later default.
3. We tried several fixes: deleting, filling with averages, predicting the value, and multiple imputation.
4. Multiple imputation fills the gaps many times with plausible values, analyses each copy and combines them, so the uncertainty stays honest.
5. We tested what happens if low earners hide income more, by lowering the filled values step by step.
6. We repeated the whole exercise on one hundred and fifty new datasets.
7. Separately, we tested which fix predicts best for new applicants.

## What we found
Applicants without income defaulted about thirty one percent of the time, against about fifteen percent for others.
Over many datasets, deleting rows weakened the effect of income by about fourteen percent, and its ninety five percent range held the truth only fifty six percent of the time. Filling with the average weakened it by forty three percent, and the range never held the truth.
Multiple imputation with the outcome included was best, with about eight percent error and the truth inside the range ninety one percent of the time. Leaving the outcome out was as bad as a single fill.
The effect of income stayed strong even under different assumptions about hidden low incomes.
For scoring, filling plus a missing flag scored about zero point seven seven on A U C, against about zero point seven four for filling alone.

## What the business should do
Do not delete these applications or silently fill the average. Use multiple imputation for reporting the effects. In live scoring, keep the missing income flag, and review it for bias against channels or groups. Fix collection at the source and track the missing rate by channel.

## Limits
The data is simulated and simpler than real life. Only income was imputed for the analysis. Nobody can prove from the data whether low earners hide income more, so we can only show a range.

## Likely questions
Q: Why not delete the rows?
A: The people with missing income are different, including in how often they default. Deleting them gives a biased picture and throws away data.

Q: Why not fill with the average?
A: It squeezes the spread and weakens the link between income and default. It also pretends we know values we do not.

Q: Why include the outcome when filling income? Is that cheating?
A: For explaining effects it is needed, otherwise the filled values show no link with default. It is not used when scoring new applicants, where the outcome is unknown.

Q: Why not use a single predicted value?
A: One guess ignores how unsure we are. The results look more precise than they are.

Q: What is missing not at random?
A: It means the chance of being missing depends on the hidden value itself, like low earners not giving proof. No method fixes it without assumptions.

Q: Why use a missing flag for scoring but not for explaining?
A: For prediction the fact that income is missing is a useful signal. In an explanation model it distorts the income effect.

Q: Does not giving income cause default?
A: No. It only goes together with higher default.

Q: What would you do next?
A: Chase documents for a random sample of missing cases, to measure the real gap.

## Words explained
Imputation: filling a missing value.
Multiple imputation: filling several times and combining the results.
Bias: being wrong in the same direction on average.
Coverage: how often a stated range actually contains the truth.
