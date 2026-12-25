# Catching fraud rings in buy now pay later

Source: case_studies/fintech/cs10_bnpl_fraud_rings_graph.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 10, Simpl), case_studies/fintech/data/generate_cs10.py

## In 30 seconds
Gangs open many buy now pay later accounts that share phones, addresses or bank accounts. Counting how many earlier users share these details catches most ring members at sign-up. Complex community detection adds little. The data is simulated.

## The business problem
Each gang account looks normal alone. Together they are obvious. But honest families and hostel residents also share details. A careless system would reject them.

## The data
Simulated: 120,000 new users over 13 weeks, with 70 fraud gangs, some lone fraud, and honest sharing by families and hostels. Simpl published no numbers.

## How we solved it
1. We cleaned fake values, such as a placeholder device ID.
2. We checked whether unpaid accounts cluster more than by chance.
3. We built three levels of features: the person alone, direct sharing counts, and whole communities.
4. We removed details shared by more than 10 users, to protect honest groups.
5. We tested live updates against nightly updates.
6. We chose a decline share by total cost.

## What we found
Unpaid accounts cluster: 45 percent against 9 percent by chance. The clustering comes from fraud, not honest money trouble.

Adding direct sharing counts lifts fraud caught, when declining 1 percent of users, from 2 percent to 51 percent. Ring members caught reach 84 percent. Communities add almost nothing more.

Without trimming, 12.9 percent of honest users fall into suspicious groups, and one group has 2,394 people. Trimming shared details used by more than 10 users cuts this to 4.8 percent and keeps 98 percent of ring members. An uncleaned placeholder ID would have joined 9,042 users.

The cheapest point is to decline the riskiest 0.5 percent. That stops about half of fraudsters with very few honest users declined, saving about 0.8 crore rupees a month at 5 lakh sign-ups. At 1 percent, about 2,300 honest users a month are declined. Above about 2.5 percent the policy loses money.

Live updates helped only for gang members joining the same day, 90 percent against 84. Overall the difference was not clear. Training on confirmed fraud beats training on first missed payment. First week spending is the strongest signal, but it arrives late.

## What the business should do
At sign-up, decline or give a 500 rupee starter limit to the riskiest 0.5 percent. Use trimmed sharing counts, updated live. Use communities to investigate and take down whole gangs. Check accounts again after a week. Watch decline rates for shared address users.

## Limits
Real gangs adapt with fresh phones and rented addresses. Outcomes are known only after about 45 days. Linking people's details needs a lawful basis, data limits and legal review.

## Likely questions
Q: What is a fraud ring?
A: A group that creates many accounts, uses the credit fast and never repays.

Q: Why not use full community detection in the model?
A: It did not add a clear gain over simple counts, and counts are faster to compute.

Q: What are communities still good for?
A: Investigators can see and shut a whole gang at once.

Q: How do you protect families and hostels?
A: Ignore details shared by very many people, and give a small limit or extra check instead of a flat refusal.

Q: Why not decline more users?
A: Beyond a point you turn away honest customers worth more than the fraud you stop.

Q: Why separate fraud from money trouble?
A: Someone who cannot pay is not a criminal. Mixing them trains the model on the wrong thing.

Q: Does live updating matter?
A: Mainly for gangs signing up within the same day. It was not a clear gain overall.

Q: What assumptions drive the money figures?
A: An honest customer is worth 1,200 rupees over time, and fraud loses 90 percent of the limit.

## Words explained
Buy now pay later: small credit given at checkout.
Graph: a map of who is linked to whom.
Community: a tightly linked group on that map.
Hub: a detail shared by very many users.
First payment default: missing the very first repayment.
