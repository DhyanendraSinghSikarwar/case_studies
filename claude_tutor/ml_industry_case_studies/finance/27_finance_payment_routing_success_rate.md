# Sending each payment down the best route
Source: ml_industry_case_studies/finance/27_finance_payment_routing_success_rate.md

## In 30 seconds
A payment company chooses which bank or provider handles each payment. A system that learns live should raise success from 91.5 to 92.7 percent, worth about 13 crore rupees a year after costs.

## The business problem
The company is FlowPe, which is made up. It handles about 40 lakh attempts a day, about 146 crore a year. About 40 percent of failures come from routes, not the customer. A fixed rule table is reviewed only monthly.

## The data
This is a written case study with teaching numbers, not real data.
Logs show each attempt, the route, the response and the final status. Past data only covers routes the old rules used.

## How we solved it
1. Count success only on the final status. Pending is not failure.
2. Keep a recent health view of each route.
3. Use Thompson sampling: keep an estimate with uncertainty for each route and situation, and try the promising ones.
4. Limit exploration to 2 percent, with caps for banks and merchants.
5. Choose by expected value, success times margin minus cost.
6. Retry only safe technical failures and never charge twice.
7. Log the chance of each choice, then test live on 5 percent.
8. Keep a switch back to the old rules.

## What we found
These are planned figures. A lift of 1.2 points means about 1.75 crore more successful payments a year, about 15.8 crore. Exploring costs about 1.3 crore and engineering about 1.5 crore, leaving about 13 crore.

## What the business should do
Approve the learning budget in advance. Run silently two weeks, then ramp slowly.

## Limits
Bank outages are sudden. Offline results need live proof. All figures are teaching numbers.

## Likely questions
Q: Why not a classifier that picks the best predicted route?
A: It never tries alternatives, so it cannot notice changes.

Q: Why not random exploration with a fixed share of all routes?
A: It wastes money on poor routes. Sampling explores where uncertain.

Q: Why not reinforcement learning?
A: It is heavy and risky to train on live payments.

Q: Can customers be charged twice?
A: Every attempt has a unique key, and we retry only after confirming no debit happened.

Q: Why not optimise success rate only?
A: A slightly better route may cost much more.

Q: Why does old data fade?
A: So the system notices outages and recovery.

Q: What if one bank fails nightly at a known time?
A: Add the hour to the model and shift traffic before it.

Q: How do you prove it works?
A: A randomised live test on final success by merchant.

## Words explained
Route: the bank or provider that processes a payment.
Bandit: a method that learns while choosing.
Exploration: trying other options to learn.
Idempotency key: a tag that stops double charging.
