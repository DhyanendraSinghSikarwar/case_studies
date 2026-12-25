# Forty percent better than the bureau, but better at what

Source: case_studies/fintech/cs18_custom_score_vs_bureau.ipynb, case_studies/fintech/data/cs18, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 18)

## In 30 seconds

A bank says its own credit score is over 40 percent better than a bureau score. We showed that the same two scores can look 6 percent better or 100 percent better, depending on the measure. The useful answer is in defaults and approvals.

## The business problem

Should the bank use its own score for pre approved lending, and how much does it gain?

## The data

The data is simulated, built on Axis Bank's claim in a Cloudera customer story. The story does not clearly say which measure improved. A trade magazine calls it Gini, but we only saw that in a search excerpt. There are 150,000 applications. About 5.7 percent defaulted. We trained on the first twelve months and tested on the next six.

## How we solved it

1. We built four scores: bureau only, bureau plus application details, in house with bank data plus bureau, and bank data only.
2. We tested them on later months, to mimic real use.
3. We measured seven different things for each.
4. We looked at the swap set: people one score approves and the other rejects.
5. We checked calibration and stability over time.
6. We converted results into rupees.

## What we found

The in house score improves ranking measure AUC by about 6 percent, Gini by about 32 percent, and KS by about 41 percent. Approvals at a fixed bad rate rise about 50 percent. All are statistically significant.

At today's 70 percent approval rate, the bad rate falls from 4.34 percent to 3.86 percent. Or, at the same risk, approvals rise from 70.5 percent to 81.3 percent.

Newly approved people default about 5.6 percent of the time. Newly rejected people default about 8.5 percent.

Bank data alone is no better than the bureau alone. Together they are clearly better. People with no bureau record can now be ranked.

For one lakh applications a month, this is either about 40 crore rupees a year less loss, or about 20 crore a year more profit, with about 10,800 more approvals a month.

## What the business should do

Test the new score as a challenger on 5 to 10 percent of decisions, then make it the main score. Keep the bureau inside it. Report the measure by name, with approvals and bad rate. Give reasons for declines and check fairness.

## Limits

The data is simulated, and we chose how much the bank data knows. The bank data exists only for existing customers. In real life you only see outcomes for approved people. The rupee figures rest on assumed loan size and loss rates.

## Likely questions

Q: Why not just say AUC improved?
A: AUC starts at one half for guessing, so percentage changes look small. Business people care about defaults and approvals.

Q: What is the difference between Gini and KS?
A: Gini is twice AUC minus one, a measure of overall ranking. KS is the biggest gap between how good and bad customers are spread across scores.

Q: Why not replace the bureau completely?
A: Each source knows things the other does not. Alone, bank data was no better than the bureau.

Q: What are swap in and swap out?
A: Swap in people are newly approved by the new score. Swap out people are newly rejected. Comparing their default rates shows whether the change is good.

Q: Why test on later months?
A: A score must work on future applicants, not just the past it learned from.

Q: Why not use logistic regression for the in house score?
A: The challenger used gradient boosting to capture combined effects. A simple logistic model using only bureau and application details gained much less.

Q: What is champion and challenger?
A: The current model is the champion. A new one decides a small share of cases, and they are compared.

Q: Which number would you show a credit committee?
A: The bad rate at the same approval rate, and approvals at the same bad rate, both with ranges.

## Words explained

Bureau score: a credit score from an agency such as CIBIL.
Bad rate: share of loans that were 90 days late within a year.
Thin file or no hit: little or no bureau history.
Calibration: predicted risk matches real risk.
Population stability index: a check that the mix of scores has not shifted.
