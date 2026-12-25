# Spotting fake and stolen identities in loan applications
Source: ml_industry_case_studies/finance/12_finance_application_fraud_synthetic_identity.md

## In 30 seconds
Fraudsters apply many times, reusing phones, devices and bank accounts. The system links applications that share these things and scores each with its network in mind. It aims to stop 60 percent of fraud instead of 30 percent, saving about 31 crore rupees a year.

## The business problem
The company is ZipLoan, which is made up. It gets 4 lakh applications a month. About 1,950 are fraud attempts, and rules stop about 30 percent. The rest lose about 89 crore rupees a year. Analysts can review 600 cases a day.

## The data
This is a written case study with teaching numbers, not real data.
The imagined data covers about 48 lakh applications a year, with a table linking each application to its phone, device, address, bank account and email. There are about 16,000 confirmed fraud loans a year.

## How we solved it
1. Separate types of fraud: stolen identity, invented identity, and a real person who never meant to repay.
2. Wait 90 days before treating a loan as clean.
3. Match the same person across records, needing at least two strong matches.
4. Build a network and compute features such as cluster size and known frauds nearby, using only links that existed at decision time.
5. Handle honest sharing, such as families and sales agents, so they are not punished.
6. Train gradient boosting with these network features, against a model without them.
7. Keep every ring inside one side of the train and test split.
8. Rank the review queue by expected loss and handle a cluster together.

## What we found
These are targets. Raising the catch rate to 60 percent stops about 586 more frauds a month, about 38 crore a year. Review costs about 2.6 crore, and wrongly losing good customers about 3.8 crore. Net benefit is about 31 crore. About 51 crore of fraud still slips through. Because fraud is rare, expect only about 5 percent or more of reviewed cases to be confirmed, about ten times the base rate.

## What the business should do
Refresh the network every 15 minutes, because ring attacks build quickly. Freeze payouts for suspicious clusters. Test on 10 percent of traffic and keep a random review sample.

## Limits
Declined applications never show their true outcome, so random labelling is needed. A small share of fraud is in rings, so network features help only part of the problem. All figures are teaching numbers.

## Likely questions
Q: Will families sharing a phone be flagged as fraud?
A: Sharing alone only raises a score. Matching names, addresses and bank accounts point to a household.

Q: Why not wait for default and then block?
A: Money lost to fraud is mostly gone. The cheap moment to stop it is before payout.

Q: Why not a graph neural network?
A: It is heavy to build and explain. Simple network features come first.

Q: Why not rules only?
A: Fraudsters learn them and they cannot see rings. They stay as the first layer.

Q: Why split by cluster?
A: If one ring is in both training and testing, the model just remembers it.

Q: Why is queue precision so low in this design?
A: There are only about 1,950 frauds a month among many thousands of reviews, so a high share is impossible.

Q: Why use PR AUC?
A: With only half a percent fraud, ROC AUC flatters weak models.

Q: Is using device data legal?
A: Only within the customer's consent and stated purpose.

## Words explained
Synthetic identity: a made up person built from some real details.
Entity resolution: working out which records belong to the same person.
Cluster: applications linked by shared identifiers.
Bust-out: borrowing with no intention of repaying.
