# Reducing false alarms in money laundering monitoring
Source: ml_industry_case_studies/finance/18_finance_aml_alert_reduction.md

## In 30 seconds
Bank rules raise about 90,000 money laundering alerts a month, and about 96 percent are false. A model ranks alerts and sends the safest ones to a quicker check. All rules stay on. The saving is about 9 crore rupees a year.

## The business problem
The company is Bharat Mercantile Bank, which is made up. About 256 analysts review alerts at about 213 rupees each, roughly 23 crore a year. Only about 0.6 percent lead to a suspicious transaction report to the government's financial intelligence unit.

## The data
This is a written case study with teaching numbers, not real data.
Two years give about 22 lakh alerts, about 87,000 escalations and 13,000 reports.

## How we solved it
1. Keep every rule running and every alert recorded.
2. Train on escalation, which is more common, with reports weighted heavily.
3. Use gradient boosting on customer history, money flow and alert details.
4. Split scores into low, medium and high bands.
5. Require at least 99 percent of reportable alerts in medium or high.
6. Block fast track for high risk customer types.
7. Review a random sample of low band alerts fully each quarter.
8. Keep a hidden control of 5 percent through the normal process.

## What we found
These are planned figures. Moving 40 percent of alerts, 36,000 a month, to a quick path saves about 7.4 crore in effort. Avoided hiring adds a conservative 1.6 crore, about 9 crore in total. At 99 percent recall, about 5 of 540 monthly reports would sit in the low band.

## What the business should do
Run silently for three months, then pilot two high volume scenarios. Expand scenario by scenario. Stop and review if a missed report appears without a documented check.

## Limits
Labels depend on analyst judgement. Missed reports are a regulatory risk even if few. Build costs of about 2 crore a year should be set against the saving. All figures are teaching numbers.

## Likely questions
Q: Are we switching off monitoring?
A: No. Every alert is still created and checked. Only the effort changes.

Q: Why not just raise the rule thresholds?
A: That removes alerts at source and changes coverage, which needs formal approval.

Q: Why not train only on reports?
A: They are very rare. Escalations give the model more to learn from.

Q: Why not an anomaly model?
A: That looks for missed laundering outside alerts, which is a separate project.

Q: Why not a large language model to decide?
A: It can invent things and raises privacy risk. It may only help summarise.

Q: What is below the line testing?
A: Sampling what would have been skipped to see what was missed.

Q: What if a rule changes?
A: Send its alerts to the standard path until there is enough new data.

Q: Why is accuracy useless?
A: Saying nothing is suspicious would be right 96 percent of the time.

## Words explained
AML: anti money laundering.
STR: suspicious transaction report.
Recall: share of real cases kept in view.
Triage: sorting by urgency.
