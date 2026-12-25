# Can phone data replace a credit score

Source: case_studies/fintech/cs13_alternate_data_credit_scoring.ipynb, case_studies/fintech/data/cs13, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 13)

## In 30 seconds

Many young people have little or no credit history. Research suggests phone behaviour can predict who will repay. In our simulation it does, but most of the gain comes from call logs, which lending apps are not allowed to use. With only allowed data, the gain is real but small.

## The business problem

A lender rejects young applicants because the credit bureau knows little about them. Can other data predict default better? And could some rejected people be approved safely?

## The data

The data is simulated. It was tuned to match patterns in a research paper by authors from the Indian School of Business and IIM Bangalore. The lender in that paper is not named. There are 150,000 applications. About two thirds were approved, and about 14 percent of approved loans defaulted. Because it is a simulation, we also know what rejected people would have done. A real lender never knows that.

## How we solved it

1. We grouped the features: bureau, money details, phone footprint, and call logs. This lets us value each data source.
2. We trained a simple logistic model on each group, on older applications, and tested on newer ones. That mimics real use.
3. We compared ranking power using a test called DeLong. It is right when two models score the same people.
4. We checked if each new data family adds information beyond what we already have.
5. We tested reject inference, meaning ways to guess how rejected people would behave.
6. We turned the results into rupees per loan.

## What we found

Ranking power is measured by a number called AUC. Half means guessing, and one means perfect. Bureau alone scored about 0.57. Phone footprint about 0.60. Footprint plus call logs about 0.70. Everything about 0.72.

Call logs and contacts are off limits for lending apps. Using only allowed data, the score is about 0.61. That is about 0.05 better than the bureau alone.

With all data, about 21 percent of rejected applicants had a predicted default below 10 percent. Their true default was about 7 percent, half the current book. With allowed data only, just 2.4 percent qualified, and their true default was about 9 percent.

The loan breaks even at about 7 percent default. Approving everyone below 5 percent risk, using all data, would earn about 6 lakh rupees per lakh applications. But that version is not legal. With allowed data, approving below 10 percent risk loses about 3 lakh.

A common shortcut, which labels half the rejected people as bad, badly overstates their risk. It predicted about 41 percent default when the truth was about 20 percent.

## What the business should do

Do not collect call logs or contact lists. Build the model on data the customer consents to share, such as bank statements through the Account Aggregator system. Set the approval cut off using the money, not by comparing with the current book. Test by approving a small random set of rejected applicants, with low limits.

## Limits

The data is simulated, so the sizes of the gains will differ in real life. In real life you never see outcomes of rejected people. Phone type and apps can act as a stand in for income, gender or region, so fairness must be checked. Legal review is needed for any phone signal.

## Likely questions

Q: Why not use call logs if they predict so well?
A: India's digital lending rules say lending apps must not access call logs or contacts. A strong signal you may not use is not an option.

Q: What is the DeLong test, and why not compare two confidence ranges?
A: It tests the difference between two AUC values measured on the same people. Comparing separate ranges ignores that the scores move together, so it can miss a real difference.

Q: What is reject inference?
A: We only see repayment for approved people. Reject inference estimates how the rejected would have done.

Q: Why did the simple model do well on rejected people here?
A: The old approval rule used only things the model can also see. In real life, officers may use things that are not recorded, and then no correction is safe.

Q: Why not use random forest or gradient boosting?
A: They were tried. Both scored slightly lower than logistic regression, about 0.709 against 0.715. The patterns are mostly simple and add up.

Q: Is a better than average default rate enough to approve?
A: No. Each loan must earn more than it is expected to lose. Here that means risk below roughly 7 percent.

Q: What rules apply?
A: The Reserve Bank of India's Digital Lending Directions of 2025, which replaced the 2022 guidelines, and the data protection law of 2023. Its detailed rules came in November 2025 and most duties phase in over 18 months.

Q: How would you check the model on rejected people in real life?
A: Approve a small random set of them with low limits, for about six months. Then compare their real defaults with what the model predicted.

## Words explained

Thin file: a person with little credit history.
Digital footprint: signals from a phone, such as apps and device type.
AUC: how well a model ranks risky people above safe people.
Default: not repaying the loan as agreed.
Break even: the point where earnings equal losses.
Inverse probability weighting: giving more weight to approved people who look like rejected ones.
