# Who should the collections team call first
Source: ml_industry_case_studies/finance/03_finance_collections_prioritization.md

## In 30 seconds
A bank can phone only about 41 percent of overdue customers. Today it calls the biggest balances first. The better question is whose behaviour a call will actually change. A model that estimates this is expected to save about 21.6 crore rupees a year with the same staff.

## The business problem
The company is Nirman Bank, which is made up. About 1 lakh accounts enter early overdue status each month. There are 70 callers, enough to work about 41,000 accounts. About 5 percent of accounts later turn into bad loans, losing about 144 crore rupees a year.

## The data
This is a written case study with teaching numbers, not real data.
The imagined history has about 18 lakh overdue episodes. Past calls were not random, since agents chose big accounts. So a special test matters: 10 percent of accounts, about 20,000, were randomly given only digital reminders.

## How we solved it
1. Ask a better question: how much more will we recover if we call, compared with not calling.
2. Sort customers into four groups. Sure things pay anyway. Persuadables pay only if called. Lost causes do not pay either way. Sleeping dogs pay less if annoyed by a call.
3. Learn this effect, called uplift, from the random test group.
4. Start with a two model approach: one for called customers and one for not called, then subtract.
5. Rank by the extra chance of paying times the amount at stake, and fill the call slots.
6. Add rules for calling hours, frequency limits and complaints.
7. Keep a small random group forever, so the model keeps learning.
8. Test old list against new list, randomising accounts.

## What we found
These are planned figures. A call raises the 30 day cure rate from 58 to 71 percent on average, a lift of 13 points. Persuadables gain about 22 points, sure things 2, lost causes 3, and sleeping dogs lose 4. The old list reaches an average lift of only 9 points, worse than picking at random. The new list reaches 18 points. That gives about 3,700 extra cures a month and lowers the roll rate from 5 to 4.25 percent, worth about 21.6 crore a year.

## What the business should do
Run a fifty fifty test for two billing cycles. Show agents the top reasons for each account. Do not call sleeping dogs. Later, choose the best channel for each person, such as WhatsApp or a call.

## Limits
The random sample is small, so simple models are safer. The segment effects are assumptions in this case. All figures are teaching numbers.

## Likely questions
Q: Why not just predict who will default?
A: That finds risky people, not people a call can help. Calling a lost cause or a sure thing wastes effort.

Q: Why not learn from past call records directly?
A: Agents chose who to call, so the effect of the call is mixed up with the reason for choosing. A random test separates them.

Q: Why not causal forests or uplift trees?
A: They are good later, if there is enough random data. Two simple models are an easier start.

Q: What is a Qini curve?
A: It shows how many extra cures you gain as you call more people in the model's order, compared with random order.

Q: Are we ignoring big accounts?
A: No. A big account with a real chance of responding still ranks high.

Q: Why leave some customers uncalled?
A: Without an uncalled group we cannot know what a call is worth. The sample is small and approved by the risk team.

Q: Why not reinforcement learning?
A: It is complex to run safely. A small random exploration share gives most of the benefit.

Q: What about rules on harassment?
A: Call hours and frequency limits are hard rules placed above the model.

## Words explained
Uplift: the change caused by an action.
Cure: the overdue amount is fully paid.
Roll rate: the share that becomes a bad loan.
Randomised hold-out: a randomly chosen group left without the action.
