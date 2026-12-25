# Screening online payments for fraud in real time

Source: case_studies/fintech/cs07_velocity_graph_fraud_screening.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 7, Cashfree), case_studies/fintech/data/generate_cs07.py

## In 30 seconds
Each payment must be allowed, reviewed or blocked in milliseconds. We tested which signals matter. Counting how fast things repeat, called velocity, matters most. A model with well chosen limits blocks far fewer honest customers than hand written rules and saves more money. The data is simulated.

## The business problem
Merchants face three attacks: bots testing stolen cards with tiny payments, stolen cards used for big purchases, and one person making many accounts to claim offers. Blocking too much loses customers, blocking too little loses money.

## The data
Simulated payments for gaming, online shopping and education, with card testing bots, fraud rings and promo abusers, plus honest look alikes such as families sharing a phone. Chargebacks arrive 10 to 60 days late. Cashfree published no impact numbers.

## How we solved it
1. We built features from negative lists, contact checks, device, location, velocity and links between accounts.
2. We built link features using only what was known at that moment.
3. We removed one family of signals at a time to see its value.
4. We compared hand rules, a boosting model and an anomaly score on three later weeks.
5. We tested separate thresholds for each business type, and weekly retraining.
6. We priced fraud losses plus the cost of blocking good people.

## What we found
Five or more accounts on one internet address in a day, or five payments from one device in ten minutes, is right more than 99 percent of the time.

Removing velocity drops the ranking score from 0.974 to 0.891. Short windows of 10 to 60 minutes suit bots. Seven days suits promo abuse and stolen card rings.

Over the test weeks, allowing everything cost 25.8 lakh rupees. Hand rules cost 15.0 lakh and blocked 0.91 percent of honest users. The model cost 8.7 lakh and blocked only 0.04 percent. The limit was 0.5 percent.

Separate thresholds per business type saved nothing. Weekly retraining made no difference while attacks stayed the same. An anomaly score caught bots but almost never a new promo abuse pattern.

A trusted customer list cut honest reviews by 25 percent with no extra fraud. Using link data built with hindsight made the model look nearly perfect, which is a leak.

At about 15 lakh transactions a month, the model with the trusted list saves about 2.5 crore rupees against allowing everything, and about 96 lakh more than hand rules.

## What the business should do
Use a model score with one threshold pair, tuned monthly on payments old enough for chargebacks to arrive. Keep the two velocity rules as hard blocks. Use link features only as they stood at the time. Add the trusted list. Handle new attack types with quick analyst written rules.

## Limits
Real attackers adapt and slow down. Chargeback delays make recent labels incomplete. Margins and fees are assumptions. Device and location signals can stand in for region or income, so watch block rates.

## Likely questions
Q: Why not keep the hand rules?
A: They cost more and blocked almost twice the allowed share of honest customers.

Q: What is a velocity feature?
A: A count of how many times something happens in a set time, such as cards tried from one device in ten minutes.

Q: Why did graph features add money but not ranking score?
A: They help on the costly stolen card cases. The ranking score treats every fraud as equal, money does not.

Q: What is as of data?
A: Only information that existed at the moment of the decision. Anything later leaks the answer.

Q: Why not a threshold per business line?
A: The model already knows the business type and amount, so separate limits added nothing.

Q: Why not use an unsupervised anomaly score?
A: It helps with noisy bot bursts but missed a quiet new abuse pattern.

Q: How do you choose review and block limits?
A: Pick the pair that gives the lowest total of fraud loss and friction cost.

Q: What should be monitored?
A: Fraud loss per hundred rupees of sales, honest block rate, review hit rate, and time to add a rule for a new attack.

## Words explained
Chargeback: money taken back after a card owner disputes a payment.
Graph feature: a fact about who is linked to whom.
Leak: information the model would not really have at decision time.
Allowlist: trusted users who skip some checks.
Threshold: the score at which an action is taken.
