# Finding where card payments fail

Source: case_studies/fintech/cs02_card_decline_funnel.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 2, Cashfree), case_studies/fintech/data/generate_cs02.py

## In 30 seconds
A food delivery app uses two card processors. The second is cheaper but succeeds 5 percentage points less often. Splitting the payment into two steps shows the gap is almost all at the one time password step. Sending only those password payments to the first processor wins back 2 points. The data is simulated.

## The business problem
A card payment has two steps. First, authentication: the bank checks it is really you, often with a one time password. Second, authorisation: the bank approves the money. We need to know which step the cheaper processor loses, so we can fix the right thing.

## The data
Simulated data: 220,000 food orders over about four weeks in November, split roughly half and half, with step by step results and failure reasons. It follows the direction of Cashfree's public finding.

## How we solved it
1. We cleaned repeated messages from the logs.
2. We measured each step separately for each processor.
3. We checked the gap within each bank and payment flow, so a different customer mix cannot explain it.
4. We used an equivalence test to show the approval step is practically the same.
5. We compared routing options on success rate and cost.

## What we found
Success is 86.2 percent on the first processor and 81.1 percent on the second.

Authentication is 93.3 percent against 88.1 percent. Approval after authentication is 92.4 against 92.1, which is within 1 point either way. About 96 percent of the gap comes from authentication.

In the password flow the second processor loses 13 points off peak and 19 points in the 7 to 10 pm dinner rush. In the silent flow without a password it loses under 2 points. Missing passwords are 3.3 times as common, and bank server errors 2.2 times.

Splitting the flow, password step on the first processor and approval on the second, adds 2.3 points. But at our assumed fee it is the most costly option per success. Sending only password payments to the first processor adds 2.0 points and costs less per success than today.

For a merchant with about 2.4 lakh card orders a month, that is about 16 to 20 lakh rupees of extra order value a month.

## What the business should do
Now, send password flow payments to the first processor and keep the others on the second. Ask the first processor for a fee for authentication only. Split the flow only if that fee is below about 65 paise per call. Give the second processor the evidence on missing passwords. Replace the fixed fallback rule with one that considers how many payments were seen.

## Limits
The numbers are simulated and the fees are our assumptions. The split flow result is a calculation that assumes approval does not depend on who did authentication. That must be tested in a pilot.

## Likely questions
Q: Why not move everything to the first processor?
A: It gives the highest success, 2.5 points more, but it costs more per success. Sending only the password flow gets most of the gain cheaper than today.

Q: Why split the success rate into two steps?
A: One number hides where the problem is. Once you know the step, you know what to fix and whom to talk to.

Q: Could the second processor just get harder customers?
A: We checked within each bank and flow, and the gap stays. So the mix does not explain it.

Q: What is an equivalence test?
A: A normal test can only fail to find a difference. An equivalence test shows the difference is smaller than a margin we chose, here 1 point.

Q: Why does the dinner rush matter?
A: Password delivery gets worse at peak time on the second processor, and that is when many food orders happen.

Q: Do retries save some failed payments?
A: Yes, about a third of the gap is recovered by retries, and we removed that from the money estimate.

Q: Is any machine learning model used?
A: No. Breaking the funnel into steps was enough to find the fix.

Q: How would you test this for real?
A: Run split flow on 20 percent of traffic for two weeks, about 30,000 attempts per side, and compare success and cost.

## Words explained
Processor: the company that handles the card payment for the merchant.
Authentication: proving you are the card owner.
Authorisation: the bank approving the payment.
Funnel: the steps a payment passes through.
Segment smart routing: choosing the processor by the type of payment.
