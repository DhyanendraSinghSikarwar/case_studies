# Are overdue accounts being paid within 30 days?
Source: stats_case_study/case_studies/26_collections_sla_time_to_event/README.md, stats_case_study/case_studies/26_collections_sla_time_to_event/notebooks/01_analysis.ipynb, stats_case_study/case_studies/26_collections_sla_time_to_event/data

## In 30 seconds
The report says 61 percent of resolved accounts were paid within 30 days. The right figure for all accounts is about 42 percent, far below the 70 percent target. The report left out the accounts that were still unpaid.

## The business problem
Operations asks how many agents the call desk needs each hour. The Head of Collections asks whether the 30 day target is being met and whether calling first helps.

## The data
The data is simulated. There are 6,000 overdue accounts. About 65 percent were paid and 35 percent were still open or moved away when we stopped watching. There are also call counts every 15 minutes for 20 working days.

## How we solved it
1. We checked the pattern of incoming calls hour by hour.
2. We used a standard queue formula, called Erlang C, to get agent numbers.
3. We used Kaplan-Meier, which counts each account for as long as we watched it.
4. We compared groups, then adjusted them together with a Cox model.
5. We fitted a smooth curve, called Weibull, and compared it with the data.
6. We checked every segment against the target and against the hidden truth.

## What we found
Calls follow a random pattern within each hour, but the rate changes through the day. The desk needs from 4 agents at 1 pm to 9 at the 11 am and 3 pm peaks, assuming 6 minute calls and 80 percent answered within 20 seconds.
About 41.9 percent of accounts are paid by day 30, range 40.6 to 43.2. By day 60 it is 61 percent and by day 90 it is 73. The middle account takes 42 days.
By day 30, call first reaches 47.7 percent and text message first 36.2.
After adjusting, call first accounts resolve about 1.41 times as fast. Late stage and large balance accounts are slower.
All 12 segments miss the 70 percent target. The best reaches 56.8 percent and the worst 20.7.
The true figure was 40.7 percent, close to our method. The report was 20 points too high.

## What the business should do
Report the chance of payment by day 30, 60 and 90 for all accounts, by segment. Use call first more. Rethink the target. Plan staff by hour. Test call first with a random split.

## Limits
We assume accounts that dropped out were no different in their chance of paying. Calling strategy was not randomly assigned, so its effect is an association. Call length is assumed. The data is simulated.

## Likely questions
Q: What is censoring?
A: We stopped watching before the account was paid. We know it lasted at least that long, but not when it will end.

Q: Why not take the average days to pay?
A: Either way goes wrong. Using only paid accounts drops the slow ones. Counting open ones as paid on their last day is also false.

Q: Why is the 61 percent figure misleading?
A: It divides by accounts already resolved, so the slow ones never enter the sum.

Q: Does a hazard ratio of 1.41 mean 41 percent more accounts get paid?
A: No. It is about speed. The share paid by day 30 moves from about 36 to about 48 percent.

Q: Why not a logistic regression on paid by day 30?
A: It struggles with accounts watched for less than 30 days. Survival methods use them properly.

Q: Why not one call rate for the whole day?
A: The rate changes a lot. A flat team would be swamped at the peaks and idle at lunch.

Q: Why do you need more agents than the average workload?
A: Calls arrive unevenly. With no spare room, queues grow quickly.

Q: Can we predict payment by day 180?
A: The curve says about 90 percent. The data stops at day 120, so treat it as a scenario.

## Words explained
SLA: a promised service target.
Kaplan-Meier: a way to estimate time to an event with unfinished cases.
Hazard: the rate of payment among accounts still open.
Poisson: a model for random counts.
Erlang: a unit of workload, equal to one agent busy all the time.
