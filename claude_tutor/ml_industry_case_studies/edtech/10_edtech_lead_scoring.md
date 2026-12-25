# Deciding which sales leads to call first
Source: ml_industry_case_studies/edtech/10_edtech_lead_scoring.md

## In 30 seconds
A course company gets far more enquiries than its sales team can call. It calls them roughly in the order they arrive. A score ranks each lead by the chance of buying within 45 days, so the best leads are called first and fast. The case expects about 700 more enrolments a month with the same team.

## The business problem
The company is LearnLadder, which is made up. It gets about 2.4 lakh leads a month. Its 80 counsellors can talk to only about 39 percent of them. About 4,800 people enrol each month, at about 32,000 rupees each. The first call takes about 26 hours, and conversion roughly halves after 24 hours.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data covers the lead source, the sign up form, website behaviour, replies to calls and messages, and past purchases. About 18 percent of leads are junk. About 2 percent of leads convert.

## How we solved it
1. Define success as a paid enrolment within 45 days.
2. Remove junk and duplicate leads first.
3. Use only information known before a counsellor starts working the lead.
4. Score in two stages. The first score uses the form and source, so hot leads are called within 15 minutes. The second adds behaviour, such as attending a demo class.
5. Compare against simple baselines: first come first served, and ranking by how well each source converted in the past.
6. Start with logistic regression, then use LightGBM, a fast tree based model, in production.
7. Train only on leads older than 45 days, and test on later months.
8. When using a source's past conversion rate, count only leads that were at least 45 days old at that moment.
9. Keep 5 to 10 percent of leads in random calling order, to get an unbiased view.

## What we found
These are the case's expected results, not a real experiment.
The top 39 percent by score holds about 76 percent of buyers, against about 40 percent with first come first served. Enrolments rise from 4,800 to about 5,500 a month. That is about 27 crore rupees of extra revenue a year, or about 12 crore of margin. Data and engineering cost about 80 lakh rupees a year.

## What the business should do
Call in score order, with a fast lane for hot leads. Show counsellors three plain reasons for each score and let them override it. Run the old queue against the new one for 4 to 6 weeks. Watch refunds, to catch over selling.

## Limits
Leads called early also converted more because they were called early. So old data is biased. A new ad campaign can change the mix of leads quickly. Some good leads will be scored low. They still get automated follow up.

## Likely questions
Q: Why not use number of calls made as a feature?
A: Calls happen after you decide whom to call. It also copies the old calling habit. The model would look great and be useless.

Q: Why not count recent leads as not converted?
A: They have not had 45 days yet. Counting them as failures teaches the model the wrong thing.

Q: Why not deep learning?
A: There are only about 58,000 buyers in the data. A simpler model does as well and counsellors can understand it.

Q: Why not accuracy?
A: Saying nobody will buy is about 98 percent accurate. We measure how many buyers fall inside the share we can call.

Q: Why not just hire more counsellors?
A: That is possible, but costly. The score makes every counsellor, new or old, more productive.

Q: How do you separate the effect of ranking from the effect of speed?
A: Both help. The test compares the ranked queue with the old one, and we also look at response time separately.

Q: What about the source conversion feature and leakage?
A: Shifting by a fixed number of rows is not enough, because rows are not days. We join on the date when each outcome became known, which is 45 days after the lead arrived.

Q: What happens with low scoring leads?
A: They get WhatsApp and email follow up. If they show interest, their score rises and they join the call queue.

## Words explained
Lead: a person who has shown interest but not paid.
Capture rate: the share of all buyers found within the calls we can make.
Matured lead: one old enough to know the outcome.
Target encoding: replacing a category, such as source, with its past success rate.
AUC: how well the score ranks buyers above non buyers. Half is guessing, one is perfect.
