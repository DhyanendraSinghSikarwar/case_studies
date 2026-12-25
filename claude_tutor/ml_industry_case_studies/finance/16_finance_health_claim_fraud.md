# Finding suspicious health insurance claims
Source: ml_industry_case_studies/finance/16_finance_health_claim_fraud.md

## In 30 seconds
An insurer can investigate only 1,500 claims a month. The model puts the cases most likely to recover money at the top. The success rate is expected to rise from 22 to 40 percent, worth about 45 crore rupees a year.

## The business problem
The company is ArogyaShield, which is made up. It pays about 7,200 crore rupees of claims a year. About 7 percent, roughly 504 crore, is estimated to be fraud, waste or abuse. Only about 90 crore is stopped today.

## The data
This is a written case study with teaching numbers, not real data.
There are about 45 lakh claims over three years, with about 54,000 investigated and about 12,000 confirmed. Claims never investigated are unknown, not clean.

## How we solved it
1. Compare each bill with similar treatments in similar cities and hospitals.
2. Pull small groups toward a wider group, so a few cases do not set the benchmark.
3. Adjust for sicker patients before judging a hospital.
4. Look for doctors, agents and hospitals that keep appearing together.
5. Rank by the chance of confirmation times the likely amount.
6. Audit a random 2 percent of claims to measure truth without bias.
7. At admission, ask questions rather than reject, so genuine patients are not delayed.
8. Penalise a provider only after human review with evidence.

## What we found
These are targets. At 40 percent success, 7,200 cases would be confirmed a year instead of about 3,960. The extra 3,240 cases at 1.4 lakh each are about 45 crore. After about 4 crore of cost, net benefit is about 41 crore.

## What the business should do
Shadow the current queue for two months, then split investigators between the two queues. Keep the random audit permanently.

## Limits
Past labels reflect what rules already chose. The random audit costs money that is not included in the figure above. All figures are teaching numbers.

## Likely questions
Q: Why not just reject high claims?
A: Many high claims are genuine and complex. Rejecting them harms patients and brings complaints.

Q: Why not only anomaly detection?
A: Unusual does not always mean wrong. It is useful for finding new patterns, alongside supervised ranking.

Q: Why is AUC on past cases misleading?
A: It measures copying the investigators' choices, not finding hidden fraud.

Q: How do you treat teaching hospitals?
A: Adjust for diagnosis, age and other illnesses before comparing.

Q: What if a hospital splits one bill into many?
A: Combine requests at the admission level.

Q: Why not a language model on discharge notes?
A: It is costly, risky for privacy and hard to validate. Maybe later.

Q: What if capacity falls?
A: Rank by expected rupees per investigator hour and move low value cases to desk review.

Q: What is the difference between fraud, waste and abuse?
A: Fraud is lying. Waste is unnecessary care. Abuse is billing tricks that inflate cost.

## Words explained
Cashless: the insurer pays the hospital directly.
Pre-authorisation: approval before treatment.
Peer group: similar cases used for comparison.
Shrinkage: pulling small group estimates toward a bigger average.
