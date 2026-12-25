# Is the support bot really solving problems?

Source: case_studies/fintech/cs30_support_automation_resolution.ipynb, case_studies/fintech/data/generate_cs30.py, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 30)

## In 30 seconds
A payments app says its AI resolves over 92 percent of support queries. But closing a ticket is not the same as fixing a problem. In our simulation the bot closed 88 percent, but only 80 percent were truly fixed. Humans alone fixed 86 percent. Keeping serious issues with humans is better and cheaper. All data is simulated.

## The business problem
PhonePe uses AI as the first line of support. It reports over 92 percent of queries resolved by AI and a satisfaction score of 70 percent. We ask if problems are really solved, whether the satisfaction score can be trusted, and which issues need a human.

## The data
The data is simulated. There are 120 thousand support contacts, 12 issue types and 4 language groups. A random 5 percent were served only by humans, for comparison. Only about 9 percent answered the satisfaction survey.

## How we solved it
1. Removed duplicates and invalid ratings.
2. Called a problem truly fixed only if the customer did not come back within 7 days.
3. Compared the AI group with the random human only group.
4. Looked at each issue type separately.
5. Corrected the survey score for who chose to answer.
6. Compared escalation rules by their expected cost.
7. Checked whether languages are treated equally.

## What we found
AI first fixed 80 percent against 86 for humans. That is 5.7 points worse, more than the 3 points we allowed. But handling took 2.5 minutes against 10, and waiting under 1 minute against 9.

Serious issues were the problem. When the bot closed a fraud complaint, only 35 percent stayed closed. Humans managed 80 percent.

Raw satisfaction was 62 percent. After correcting for who answers, it was 64, closer to the true 65.5. AI scored higher than humans on satisfaction because it is fast, even though it fixed less.

Regional language users had lower odds of a real fix than English users.

Never letting the bot close fraud, wrong transfer, blocked account and merchant dispute tickets raised true fixes from 80 to 84 percent. Cost per contact fell from 87 rupees to 34. Humans only cost 78.

## What the business should do
Send serious issues to humans, with the AI's summary. Make "not back in 7 days" the main measure. Keep a small random human only group. Improve regional languages.

## Limits
The bot's habits were chosen by us. The rupee costs are assumptions, mainly 900 rupees for a serious ticket wrongly closed. If we also charge 900 when humans fail, the costs become 105 for humans, 96 for the bot as run and 61 for the new rule. So the new rule still wins, but the bot as run is no longer worse than humans. The bot as run and the new rule cost the same only if the charge is about 34 rupees. Some unhappy customers never come back, so they look fixed when they are not.

## Likely questions
Q: Why not use the share of tickets the bot closes?
A: It counts closing, not fixing. A bot can close a ticket with a general help article.

Q: Why not compare bot tickets with escalated tickets?
A: Escalated cases are harder, so that is unfair. A random human only group is fair.

Q: Why not just raise the bot's confidence bar?
A: It helped only a little. Which issues the bot may close matters more than how sure it feels.

Q: How was the survey corrected?
A: We estimated how likely each kind of customer is to answer. Those less likely to answer were given more weight.

Q: Is satisfaction useless then?
A: No. Across issue types it follows real fixing closely. It misleads when comparing fast and slow service.

Q: Is it fair to hold some customers back from the bot?
A: They get human service, which fixed more problems here. The main cost is a longer wait.

Q: Are there rules on complaints in India?
A: Yes. The Reserve Bank's Integrated Ombudsman Scheme of 2026 has applied since July 2026, so wrongly closed complaints are a compliance risk.

## Words explained
Containment: share of contacts the bot handles without a human.

True resolution: the customer did not come back about the same issue.

CSAT: customer satisfaction score, here the share rating 4 or 5 out of 5.

Holdout: a random group kept away from the new system for comparison.
