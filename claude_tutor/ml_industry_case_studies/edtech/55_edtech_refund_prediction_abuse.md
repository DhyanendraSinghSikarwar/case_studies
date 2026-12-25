# Predicting refunds and handling abuse fairly
Source: ml_industry_case_studies/edtech/55_edtech_refund_prediction_abuse.md

## In 30 seconds
Learners can get a full refund within 14 days. Some are unhappy. Others download everything and then ask for money back. The model finds risk early so mentors can help, and download rules are tightened equally for everyone. The model never refuses a refund.

## The business problem
The company is CohortCraft, which is made up. It has about 12,000 new enrolments a month at about 24,000 rupees. About 11 percent are refunded, about 3.17 crore rupees a month. The case estimates about 72 percent are genuine and 28 percent abuse. An old rule blocked refunds for heavy downloaders and caused public complaints.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data covers enrolment and sales details, daily video watching and downloads, live class attendance, support messages, devices and payments. Confirmed abuse cases are few.

## How we solved it
1. Predict whether a learner will ask for a refund before day 14.
2. Score every day, using only what is known by that day. Act around days 3, 6 and 10.
3. Keep learners with no activity in the data, because they may be the highest risk.
4. Remove learners who already asked for a refund from later days.
5. Treat dissatisfaction and abuse separately, with a reviewed sample of cases to label them.
6. For dissatisfaction, offer a mentor call, a batch switch or a better fitting course.
7. For abuse, apply one clear download limit to everyone.
8. Test outreach by random choice among high risk learners.

## What we found
These are planning assumptions, not measured results.
Saving 20 percent of genuine cases keeps about 46 lakh rupees a month. Cutting abuse by 40 percent keeps about 36 lakh a month. Together that is about 9.7 crore a year. After mentor and engineering costs, about 8 crore. The mentor list reaches only about 520 genuine cases a month, so it must save about 36 percent of them. That needs proof.

## What the business should do
Honour every valid request on time. Publish download rules at the time of purchase. Check counsellors or campaigns with high refund rates, because that can mean mis selling. Ask the legal team before changing what learners see.

## Limits
Genuine and abusive behaviour can look alike. Someone on a weak network may download to study offline. Sales seasons change behaviour. The split between genuine and abuse is an estimate.

## Likely questions
Q: Why not refuse refunds to suspected abusers?
A: The guarantee is a promise, and consumer protection expects it to be honoured. A hidden score is not a fair basis to refuse.

Q: Why not use day 13 data? It predicts better.
A: By then it is too late to act. The warning must come with time to help.

Q: Why not treat all refunds as abuse?
A: Most are genuine. A model trained that way would punish unhappy learners.

Q: Why a download cap for everyone instead of per person?
A: A shared, published rule is fair and accuses no one.

Q: Why not compare called and not called learners directly?
A: The model chose who was called, so the groups differ. Random choice among high risk learners fixes that.

Q: Why not add the counsellor's ID as a feature?
A: It judges the seller, not the learner. High refund counsellors should be reviewed separately.

Q: Why not anomaly detection for abuse?
A: On its own it raises too many false alarms. It can be one input, with a human checking.

Q: What metric matters?
A: The share of eventual refunds found in the top 15 percent that mentors can reach, and the save rate in the test.

## Words explained
Refund window: the days when a full refund is allowed.
Snapshot: what we knew about a learner on one day.
Save rate: the share of likely leavers who stay because of help.
Look ahead: accidentally using information from the future.
Chargeback: a payment reversed through the bank.
