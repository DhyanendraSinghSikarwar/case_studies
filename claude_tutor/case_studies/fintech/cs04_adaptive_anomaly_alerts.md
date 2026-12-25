# Smarter alarms for payment health

Source: case_studies/fintech/cs04_adaptive_anomaly_alerts.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 4, Razorpay), case_studies/fintech/data/generate_cs04.py

## In 30 seconds
Fixed alarm lines on payment success cry wolf at night and miss slow problems. We built alarms that know what is normal for each merchant, time of day and kind of day. False alerts fell 90 percent, and incidents caught rose from 71 percent to 93 percent. The data is simulated.

## The business problem
An operations team watches success rate, speed and volume for many merchant and gateway pairs. A fixed rule like alert below 65 percent fires every night, when banks do maintenance. It also misses a big merchant slipping from 92 to 80 percent. People then stop trusting alerts.

## The data
Simulated: 16 merchants times 3 gateways, so 48 lines, measured every five minutes, with planted incidents. Planted incidents let us measure how many were caught.

## How we solved it
1. We removed repeated records, because duplicates look like a sudden rush of traffic.
2. We checked that success rates really change by hour and day.
3. We built a normal level for each line and time slot from the last 14 days, with a festival adjustment learnt at Dussehra and used at Diwali.
4. We allowed for extra natural swings beyond simple chance.
5. We added a running total chart to catch slow drifts.
6. We tested on four weeks the model never saw.

## What we found
False alerts fell from 58 a day to 6 a day.

Incidents caught rose from 20 of 28 to 26 of 28. That is 71 percent to 93 percent.

Median time to detect was 10 minutes against 5 before, and that difference is not statistically clear.

A popular unsupervised method called Isolation Forest created 40 times more alert tickets, because it had no idea of time of day.

Analyst triage cost fell about 88 percent. Revenue lost during incidents fell about 19 percent. Total cost fell about 27 percent, which is about 6.2 lakh rupees per 28 days on 48 lines, or about 17 crore a year per thousand lines, with a range of 11 to 26 crore.

## What the business should do
First run the new alarms silently beside the old ones for two to four weeks. Then switch, keeping one very low fixed line as a safety net. Pool data across merchants on a gateway to get detection under a minute. Group related alerts into one ticket. Recheck the settings every month.

## Limits
Incidents were designed by us, and real ones are messier. A week long problem could slowly be learnt as normal. New events such as a sale or a cricket final need a calendar entry. Five minute windows limit how fast we can detect.

## Likely questions
Q: Why not just lower the fixed threshold?
A: One line cannot fit both a quiet night and a busy afternoon. Lowering it hides real problems, raising it causes noise.

Q: Why not use machine learning like Isolation Forest?
A: Without knowing what is normal for the time and merchant, it just relearns the noise. It raised far more tickets.

Q: What is overdispersion?
A: Real success counts swing more than pure chance would predict. If you ignore this you raise too many alarms.

Q: What is a CUSUM chart?
A: It adds up small shortfalls over time, so a slow decline is caught even when no single window looks bad.

Q: How can you know recall if incidents are unknown in real life?
A: Here we planted them. In real life you estimate it from incident reviews, and you never get the full list.

Q: Is the adaptive system slower?
A: Median detection was a few minutes later, but not by a clear amount. Outages were caught by both.

Q: What was the money logic?
A: Time spent checking alerts, plus payments lost until the problem is fixed, using an average ticket of 1,200 rupees and half of customers retrying.

Q: What should the team track?
A: False alerts per day, share of alerts that are real, time to detect, and incidents found later that the system missed.

## Words explained
Baseline: what normal looks like.
Alert fatigue: ignoring alarms because there are too many.
False alert: an alarm with no real problem.
Recall: the share of real incidents caught.
Shadow mode: running a new system quietly without acting on it.
