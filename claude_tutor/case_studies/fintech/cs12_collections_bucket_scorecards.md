# Which late borrowers should we phone first

Source: case_studies/fintech/cs12_collections_bucket_scorecards.ipynb, case_studies/fintech/data/cs12, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 12)

## In 30 seconds

A lender has late borrowers and not enough people to call them all. Today it calls the oldest debts first. We tested a better rule: call where a phone call is likely to save the most money. On simulated data, this avoided about 91 percent more loss with the same number of calls. That gain is a model estimate, so it must be tested live.

## The business problem

A borrower who misses payments moves into worse stages, called buckets. One month late, two months late, three months late, and then a bad loan. Phone callers are limited. So the question is who gets a call. The lender also wants to know if its loan book is getting healthier.

## The data

The data is simulated. It is inspired by what Navi Finserv published in a filing and a blog. It is not Navi's real data. It has 60,000 loans and about 780,000 loan-months, from March 2024 to December 2025. For six months, April to September 2025, half of the calls were assigned at random. That random part lets us measure what a call really does.

## How we solved it

1. We cleaned the data, removing 600 duplicate rows, because double counting would distort payments.
2. We built a roll rate table, meaning the chance of moving from one bucket to the next. This shows where money leaks.
3. We used survival analysis to check if a lending rule change in July 2024 helped. It handles loans that have been observed for different lengths of time.
4. We looked at profit by groups of risk, loan size and sales channel.
5. We used the random calling months to measure the effect of a call. Random assignment makes the comparison fair.
6. We built a logistic regression model to predict which late accounts will get worse.
7. We compared calling rules using the same calling capacity.

## What we found

Each month about 2.3 percent of current loans slip into the first late stage. Once a loan is two to three months late, about 70 percent go bad.

A phone call works. For accounts one to two months late, the share that fully catches up rose from about 18 percent to 24 percent. For two to three months late, it rose from about 10 percent to 14 percent.

The lending rule change in July 2024 looked like it cut defaults by about 25 percent. After adjusting for borrower mix, no extra benefit remained. It worked only by letting in better borrowers.

One group loses money: small, higher risk loans sold through partner agents. They lose about 3.3 percent of the amount lent.

Over three months, the value based rule avoided about 8.9 lakh rupees of loss. Calling the oldest first avoided about 4.7 lakh. Random calling avoided about 4.9 lakh. Calling the riskiest first avoided about 7.2 lakh. Scaled to a book of ten lakh loans, the gain is about 5.5 crore rupees a year, with a range of about 2.4 to 9.8 crore.

## What the business should do

Rank accounts by the value of calling them. That means the effect of the call, times the risk, times the money outstanding. Keep a small random share of calls, so the effect keeps being measured. Fix or stop the loss making partner loans. Follow rules on calling hours and respectful conduct.

## Limits

The data is simulated. The new calling rule was scored by the same model that chose the accounts, so the result is optimistic. The call effect did not clearly differ between risk levels. The cost of the calling team was not counted. The profit view leaves out funding and operating costs. The pilot covered only part of one year.

## Likely questions

Q: Why not just call the riskiest borrowers first?
A: A very risky borrower may not respond to a call, or may owe very little. Calling the riskiest first did well, but not as well as using risk, balance and call effect together.

Q: Why did oldest first do so badly?
A: It ignores how much money is at stake. Many calls go to loans where catching up saves little. It did no better than random.

Q: What is a roll rate?
A: It is the share of accounts that move from one stage to a worse stage in a month. For example, about two out of three accounts that are two months late move to three months late.

Q: Why do we need a random pilot?
A: Normally callers choose the worst cases. Then called and uncalled people are very different. Random calling makes the two groups alike, so the difference is caused by the call.

Q: Why use survival analysis and not a simple default rate?
A: Newer loans have had less time to default. A simple rate would make them look safer than they are.

Q: Why logistic regression and not a more complex model?
A: It is easy to explain to a risk team. In a comparison, gradient boosting did not rank better. The ranking score was about 0.65 for logistic and 0.62 for boosting.

Q: Is the model very accurate?
A: No. Its ranking power is modest. It helps to order accounts, but it cannot say for sure who will default.

Q: Does this mean we should pressure people with big balances?
A: No. Fair practice rules limit calling times and behaviour. The ranking decides who gets a polite call, not how hard to push.

## Words explained

Bucket: a group of accounts by how late they are.
Cure: a late borrower pays everything due and is current again.
Roll rate: the chance of moving to a worse bucket.
Collection efficiency: the share of money due that was actually collected. Here it was about 96.6 percent.
Survival analysis: a way to study how long it takes for something to happen.
Hazard ratio: how much more or less likely an event is at any moment, comparing two groups.
