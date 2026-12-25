# One shared mule detector for many banks

Source: case_studies/fintech/cs09_mule_typology_alert_precision.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 9, RBI Innovation Hub), case_studies/fintech/data/generate_cs09.py

## In 30 seconds
The Reserve Bank's innovation arm built MuleHunter, one model for many banks, reporting 90 percent positive alerts. We test the idea on simulated data. Expert behaviour patterns help, pooling banks helps, and the 90 percent figure holds only when few alerts are raised.

## The business problem
Bank rules flag mule accounts but raise many false alarms. Leaders ask: does designing around known mule behaviours beat raw data, does one shared model beat each bank's own, and what does 90 percent really mean.

## The data
Simulated data for six banks and 144,000 accounts, with eight mule patterns called typologies. Examples are money passing straight through, many senders, and activity late at night. No real bank data is public.

## How we solved it
1. We tested the old rules.
2. We added nine expert pattern features to raw account data.
3. We compared a pooled model with each bank's own model.
4. We tested a bank that joins with no past labels.
5. We measured precision at different alert volumes.
6. We planned a random audit and tested unseen patterns.

## What we found
The old rules flag 6,662 accounts with only 4.7 percent precision.

Pattern features raise the ranking score from 0.900 to 0.962. In the top 500 alerts, precision rises from 75 to 96 percent.

The pooled model beat the own bank model in all six banks. A bank with no labels got better precision from the other five banks' model than from its own.

The top 500 alerts are 96 percent correct but find only 29 percent of mules. At about 1 percent of accounts, precision falls to 64 percent. At the old rules' volume it is 21 percent, but 81 percent of mules are found.

Measured against confirmed cases only, precision looks about 15 points lower, because some mules are never confirmed. A random check of 139 alerts can verify the figure within 5 points.

Unseen patterns are a blind spot: recall for them falls by 6 to 48 points. Quiet sleeper mules are caught 32 percent of the time against 72 percent for active ones.

Scaled to 10 crore accounts over 90 days, at the rules' alert volume the model catches 4.3 times more mules and stops about 850 crore rupees of mule inflow against 196 crore. At the high precision point, wasted investigator cost drops from 198 crore to 0.6 crore.

## What the business should do
Use the pooled, pattern based model as a ranking. Each bank picks its alert number by team capacity, starting with the high precision level. Audit alerts every quarter. Keep adding new patterns with banks and the cyber crime centre. An alert should lead to checks, not an automatic freeze.

## Limits
The patterns are a small invented set. Confirmed labels favour active mules. Sharing bank data raises privacy and regulatory questions. Money figures rest on assumed time and cost per case.

## Likely questions
Q: What does 90 percent precision mean?
A: Nine of ten alerts are truly mules. It must always be said with the number of alerts and how it was checked.

Q: Why does pooling help?
A: Each bank sees only some patterns. Together the model learns more of them.

Q: Why not let each bank train its own model?
A: Own models did worse in all six banks here, and new banks have no labels at all.

Q: Why not stick with rules?
A: Single rules are imprecise. For example, the many senders rule mostly flags honest traders.

Q: Does the model handle new fraud styles?
A: Poorly. That is why the pattern library must be kept up to date.

Q: How do you audit precision?
A: Pick about 140 alerts at random, investigate them properly, and report the share that are true, with a range.

Q: How could banks share without sharing data?
A: One option to test is federated training, where banks share model updates instead of records.

Q: Can the predicted chances be used directly?
A: Not safely. Recalibrate after a local audit, and use rankings from the start.

## Words explained
Typology: a known pattern of mule behaviour.
Pooled model: one model trained on several banks' data.
Alert volume: how many cases are flagged.
Audit: a careful check of a random sample.
Sleeper: a mule with little activity so far.
