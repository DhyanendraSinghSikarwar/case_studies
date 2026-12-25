# Learning from phone calls and testing a new dialler

Source: case_studies/fintech/cs27_call_analytics_dialler.ipynb, case_studies/fintech/data/generate_cs27.py, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 27)

## In 30 seconds
An insurance seller has far more calls than people can listen to. We checked three things. Can computer transcripts count what customers ask for? Can a computer pick out calls that break rules? Did a new dialling system really help sales? Counts are good for ranking but not exact. The rule flag works well. The new dialler clearly helped. All data is simulated.

## The business problem
Policybazaar had about 10 million call minutes a month. People could check only 1 to 2 percent. Leaders wanted to know what customers ask for, where agents break rules, and whether the new dialler made agents more productive. A dialler is software that places calls for agents.

## The data
The data is simulated. There is no real audio. There are 60 thousand incoming calls over 12 weeks, each with a guessed topic. There are 8 thousand calls rechecked by quality staff. There are 120 agents in 24 teams over 40 days. Half the teams, chosen at random, got the new dialler.

## How we solved it
1. Removed duplicate calls, set aside failed transcripts, and dropped agent days logged under the wrong ID.
2. Measured how often the guessed topic was right, in each language.
3. Checked how sure we can be of a topic's rank, and tried to correct the counts for the computer's usual mix ups.
4. Tested whether one request, cashless hospital treatment, was growing week by week.
5. Measured how good the rule breaking score is when staff can only review a fixed number of calls.
6. Compared dialler results team by team, not day by day. Teams were randomised, and days within a team are alike.

## What we found
The topic was right 70 percent of the time. English was 81 percent, mixed Hindi and English 71 percent, and Hindi 64 percent.

Cashless hospital requests were truly eighth most common. The transcripts put them seventh, with a likely range of seventh to ninth. Their share was guessed at 6.5 percent against a true 5.6 percent. The share was clearly growing, about 5 percent a week.

For rule breaking, about 6 percent of calls were real breaches. If staff review the top 5 percent of flagged calls, 62 percent are real breaches and they catch 48 percent of all breaches.

With the new dialler, dials per hour rose from 18 to 24. Talk time rose from 40 percent to 60 percent of the working day. Sales per hour rose from 0.27 to 0.44, up 66 percent. The wait before a callback fell from about 260 minutes to 40.

For 400 agents, the extra margin is about 2.6 crore rupees a month, with a range of 2.2 to 3.1 crore.

## What the business should do
Give all teams the new dialler. Review flagged calls, not random calls. Trust topic counts for order and trend, not for exact shares. Improve Hindi recognition. Watch customer complaints as dialling goes up.

## Limits
The error patterns and dialler effects were chosen by us, so only the method carries over. The 66 percent sales gain is for this simulation. Reviewing 5 percent of calls needs more quality staff than today's 1 to 2 percent. At the same review capacity of 2 percent, flags are still far better: 82 percent real breaches against 6 percent for random picks.

## Likely questions
Q: Why count whole teams and not every agent day?
A: Whole teams were assigned to the new system. Days within a team move together, so treating them as separate makes us look more certain than we are. Here that error would be about two times.

Q: Why not compare before and after the new dialler?
A: Other things change over time, such as season and demand. Random teams running side by side remove that problem.

Q: If the topic is wrong 30 percent of the time, is the count useless?
A: No. Many errors cancel out, so the order of topics and the trend still hold. Exact shares can be biased.

Q: Why not use the correction to get exact shares?
A: We tried it. It helped some topics, such as renewal reminders, but did not fix cashless hospital.

Q: What is precision at a 5 percent budget?
A: Staff review only the 5 percent of calls with the highest scores. Precision is the share of those that are truly breaches.

Q: Why not use accuracy for the rule flag?
A: Breaches are rare. A model that flags nothing would be about 94 percent accurate and useless.

Q: Did the dialler reach the reported 85 percent efficiency?
A: No. In our simulation talk time reached 60 percent. The real company reported 40 to 85 percent.

Q: How many teams would a new test need?
A: To spot a 10 percent change in sales per hour, about 23 teams in each group. That is about twice what we had.

## Words explained
Intent: the topic of a call, such as claim status.

Precision: of the calls flagged, how many were really a problem.

Recall: of all real problems, how many were caught.

Cluster randomised test: whole groups, here teams, are assigned by chance.

Permutation test: shuffle the group labels many times to see if the real gap could be luck.
