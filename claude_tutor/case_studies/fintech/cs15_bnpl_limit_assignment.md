# How big a buy now pay later limit should each user get

Source: case_studies/fintech/cs15_bnpl_limit_assignment.ipynb, case_studies/fintech/data/cs15, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 15)

## In 30 seconds

A wallet company gives some users credit to buy now and pay later. We built a risk score from how people use the wallet, and tested what limit makes the most profit. In our simulation, bigger limits cause more defaults. Old data wrongly suggests the opposite.

## The business problem

Who should get a credit line, and how large? Too small and the company earns little. Too large and losses grow.

## The data

The data is simulated, inspired by MobiKwik's MobiScore, which was described in its 2021 share sale filing. MobiKwik published no results, and its original buy now pay later product was discontinued in 2025. There are about 132,000 users. One group got limits under an old rule. Another group got limits at random, from one to five thousand rupees. About 5.7 percent defaulted.

## How we solved it

1. We checked which wallet behaviours separate good and bad payers.
2. We built a score using logistic regression, trained on one group and tested on the other.
3. We checked whether being reachable helps collect money after a delay.
4. We compared old limit data with the random test, to show the difference between correlation and cause.
5. We split users into five risk bands, and measured how limit size affects each band.
6. We picked the most profitable limit on one half of the test, and judged it on the other half.
7. We worked out how many users a bigger test would need.

## What we found

The score ranks risk reasonably well, with a ranking score of 0.71. The default rate rises from 2 percent in the safest fifth to about 16 percent in the riskiest.

Being reachable barely changes whether someone defaults. But once a payment is 30 days late, reachable users are cured about 47 percent of the time, against 23 percent for others.

In old data, each extra thousand rupees of limit looked like it lowered default odds by 11 percent. That is because good customers were given bigger limits. The random test shows each extra thousand raises default odds by 47 percent.

Giving everyone one thousand rupees earns about 27.6 rupees per user in six months. Giving everyone five thousand loses about 145 rupees per user. The best mix, five thousand for the safest fifth, two thousand for the next, and one thousand for the rest, earns about 30 rupees. But that small gain over one thousand for all is not statistically certain.

## What the business should do

Approve using the behaviour score. Start low, and raise limits after on time repayment. Keep a small random limit test running forever. Use reachability to decide whom to contact and when. Write the rule into the lender's credit policy and show customers the key facts.

## Limits

The data is simulated. Fees are thin in this set up, only a merchant fee and late fees. The best limit mix is not proven better than the simplest one. Random limits must stay inside what policy allows.

## Likely questions

Q: Why not learn the right limit from past data?
A: Past limits followed risk. Safer people got bigger limits, so big limits look safe. Only random assignment shows what the limit itself does.

Q: Why not give high limits to earn more fees?
A: Losses from defaults are far bigger than the extra fees. One default can cost more than four thousand rupees, while a good user earns a small amount.

Q: Why not use gradient boosting?
A: It scored about the same or slightly lower, 0.70 against 0.71. The logistic model is also easier to explain to customers and regulators.

Q: What is a risk band?
A: Users are sorted by the score and cut into five equal groups.

Q: Why is the best policy not proven?
A: Profit per user is very noisy, because a few defaults are large. Detecting a 20 rupee difference needs between about 1,700 and 22,000 users per limit, depending on the band.

Q: Why is contactability in the model if it does not predict default?
A: It matters for getting money back. It belongs mainly in a collections model, not the approval score.

Q: What is the difference between default and cure?
A: Default means the debt is not repaid. Cure means a late customer pays up and becomes current.

Q: What would you do first in a real company?
A: Set up the random limit test with a few percent of new users, and read the results by risk band.

## Words explained

Buy now pay later: a small short term credit used at checkout.
Randomised test: limits are given by chance, so groups are alike.
Confounding: a hidden reason that makes two things look linked.
Odds ratio: how much the odds of an event change.
Holdout: a small group kept aside to keep learning.
