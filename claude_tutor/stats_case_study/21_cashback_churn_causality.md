# Does cashback really reduce customer churn?
Source: stats_case_study/case_studies/21_cashback_churn_causality/README.md, stats_case_study/case_studies/21_cashback_churn_causality/notebooks/01_analysis.ipynb, stats_case_study/case_studies/21_cashback_churn_causality/data

## In 30 seconds
Customers who joined cashback left far less often. Most of that gap is because loyal, active customers are the ones who join. A random pilot showed the true effect is about four points, not nineteen. At current costs, cashback does not pay back.

## The business problem
Churn means a customer leaving. Enrolled customers churned at 7 percent a year, others at 26 percent. Marketing wants to push cashback to everyone and move money away from retention calls.

## The data
The data is simulated. There are 20,000 customers who chose for themselves whether to join. There is also a pilot of 16,000 customers, where a random half were offered cashback and the other half could not join.

## How we solved it
1. We measured the raw gap, to see what marketing sees.
2. We checked how joiners and non-joiners differed before joining. They differed a lot.
3. We adjusted for those differences step by step with logistic regression.
4. We also reweighted non-joiners to look like joiners, called propensity weighting.
5. We read the random pilot, both for the offer and for actually joining.
6. We asked how strong a hidden factor would need to be to explain the result.
7. We turned the effect into money.

## What we found
The raw gap is 19.4 points.
Joiners already logged in more, spent more, and had rising spend.
Adjusting shrank the gap to 16.1, then 9.6, then 7.0 points. Propensity weighting gave 6.2.
In the pilot, offering cashback cut churn by 2.3 points. About 56 percent of those offered joined, so for joiners the effect is about 4.1 points, with a range of 2 to 6.
The true effect among joiners was 4.3 points. Every adjusted answer missed it, although each looked precise. Only the pilot's range for joiners contained it.
Cashback costs about 450 rupees per customer a year, and a lost customer costs about 6,000 rupees. So it needs a 7.5 point cut to break even. On the true effect it loses about 190 to 205 rupees per enrolled customer.

## What the business should do
Do not move retention money into cashback. Keep it voluntary and make it cheaper. Test cheaper versions with a random offer and keep a group that never gets it.

## Limits
Costs are assumptions. The money sum counts only saved customers, not extra fee income from higher spending. The pilot followed people for one year. The figure for joiners applies to people who join when offered. The data is simulated.

## Likely questions
Q: Why is nineteen points wrong if the data is large?
A: A large sample removes random noise, not bias. The two groups were different before cashback started.

Q: Why not just control for those differences with regression?
A: We did, and it helped. But something we cannot measure, like loyalty or plans to leave, still affects both joining and churning.

Q: What is reverse causality here?
A: People planning to leave spend less and do not join. So leaving affects joining, not only the other way round.

Q: Why not control for spending after joining?
A: Cashback itself can raise spending. Controlling for it removes part of the effect you want to measure.

Q: Why not compare joiners and non-joiners inside the pilot?
A: Joining is a choice, so the bias comes straight back. That comparison gave about 13.7 points, which is badly wrong.

Q: What is the difference between the two pilot numbers?
A: One is the effect of offering cashback to everyone in a group. The other is the effect on people who actually join, which is the first number divided by the take-up.

Q: What is the E-value?
A: It says how strong a hidden factor must be to explain away a result. For the adjusted result it is about 3.4, which loyalty could easily reach.

Q: Why not propensity weighting instead of a pilot?
A: It only balances what you measured. A lottery balances everything, measured or not.

## Words explained
Confounder: something that affects both the action and the result.
Mediator: a step through which the action works.
Intention to treat: comparing people by what they were offered.
Break-even: the effect size at which benefit equals cost.
