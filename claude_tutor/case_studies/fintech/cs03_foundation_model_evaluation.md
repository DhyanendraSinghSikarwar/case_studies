# Testing one shared model for many payment decisions

Source: case_studies/fintech/cs03_foundation_model_evaluation.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 3, Razorpay), case_studies/fintech/data/generate_cs03.py

## In 30 seconds
Razorpay has described a foundation model for payments, one shared understanding reused for several decisions. We built a small stand-in and tested it honestly. It helped checkout ordering, helped return risk a little, did nothing for routing, and made fraud detection worse. So adopt it task by task, not everywhere.

## The business problem
A payment gateway predicts four things: which route will succeed, whether a payment is fraud, whether a cash on delivery parcel will be refused, and which payment method a shopper will choose. The question is whether one shared description of a payment improves all four.

## The data
Simulated payments with hidden shopper groups and four kinds of labels. Our model is a small, simple stand-in, not Razorpay's real system.

## How we solved it
1. We learned a compact description of each payment from unlabelled data.
2. For each task we compared a normal model with the same model plus the shared description.
3. We trained on the past and tested on later weeks, as real life works.
4. For fraud we compared catches at a fixed number of alerts, so the review team's workload stays equal.
5. We checked whether predicted chances were honest, not just ranked well.

## What we found
The shared description did learn something. It recovered the hidden shopper group 92 percent of the time, against 24 percent by chance.

Checkout: shoppers who saw their chosen method first rose from 41.1 percent to 44.9 percent.

Return risk: a small but real gain in ranking, which is worth little money.

Routing: no gain. A normal routing model already lifted success by 5.1 points over a random split, close to the best possible 5.2.

Fraud: worse. The ranking score fell from 0.74 to 0.66. At the same alert budget, recall fell from 28 percent to 20 percent. That result is borderline at that budget, and clear at a larger one. There were only about 550 known frauds to learn from.

Testing with a random split instead of a time split made fraud look better than it is. Only 29 percent of frauds are labelled within two weeks.

In money terms, per crore payments a month, good routing is worth about 51 crore rupees of extra processed value. The shared description on checkout might add about 0.4 crore, and on fraud it loses about 0.5 crore.

## What the business should do
Use the shared description only where it passes a later period test on a business measure. That means checkout now, and return risk if useful. Keep separate models for routing and fraud. Ship model based routing first, and keep a little random routing to keep measuring. Retest fraud after at least eight weeks of confirmed labels.

## Limits
The simulation was designed so hidden groups can be learned, which favours the shared idea on some tasks. There were only about 120 frauds in the test period. Results on real data may differ.

## Likely questions
Q: What is a foundation model here?
A: A model that first learns general patterns from lots of unlabelled payments. Small task models are then added on top.

Q: Why did it hurt fraud?
A: There were few known frauds, and 32 extra inputs let the model chase noise. A new fraud ring also used devices the model had never seen.

Q: Why not use a random test split?
A: It lets the model peek at the future. Real models only know the past, so we test on later weeks.

Q: Why does calibration matter?
A: If a predicted chance drives money decisions, it must be accurate. Balanced training made return chances 22 points too high until corrected.

Q: Why did routing not improve?
A: Success depends on the bank, the gateway and the time of day, not on who the shopper is.

Q: Does this disprove Razorpay's claims?
A: No. This is a small stand-in on made up data. It shows how to test such a claim.

Q: Why a fixed alert budget?
A: The review team can only check so many alerts. A better model must catch more fraud with the same number.

Q: What about privacy?
A: Hashed identifiers can still be personal data, and reusing fraud data for marketing style tasks needs a clear purpose.

## Words explained
Representation: a short list of numbers that describes a payment.
Out of time test: testing on later data than training.
Recall: the share of frauds that were caught.
Return to origin: a cash on delivery parcel that comes back.
Calibration: predicted chances matching real frequencies.
