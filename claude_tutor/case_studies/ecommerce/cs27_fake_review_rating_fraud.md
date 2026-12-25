# Catching fake and attacking ratings

Source: case_studies/ecommerce/cs27_fake_review_rating_fraud.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 27). Data folder: case_studies/ecommerce/data/cs27.

## In 30 seconds
We score each account on how strange its star pattern and timing are, then review the top of the list. It is very precise at the top but misses quiet fraud.

## The business problem
Fake five star ratings and attacks with one star ratings mislead shoppers. Reviewers can only check a limited number of accounts.

## The data
The data is simulated ratings with hidden fraud labels: 80,000 users, about 2.7 lakh ratings, 1.3 percent fraud. It follows a published method called BIRDNEST.

## How we solved it
1. For each account we count stars and time gaps between ratings.
2. We model what normal accounts look like, and score how surprising each account is. Thin evidence is pulled toward normal, which avoids false alarms.
3. We compare with simple skew rules and with combining the two signals in other ways.
4. We check how deep the review list should go, with a money rule.
5. We compare with a supervised model that has some human labels.

## What we found
The top 250 accounts were all fraud, and about 97 percent of the top 400. A raw skew rule filled its list with accounts that had only one or two ratings and caught no fraud.

Timing alone ranked better than adding both scores. Taking the larger of the two was best.

It misses quiet fraud: skew only drip fraud was caught 1 percent of the time and accounts with very few ratings about 5 percent.

With just 500 labels a supervised model did better, and seller concentration helped further.

Assumed value for 1 crore accounts is about 2.6 to 4 crore rupees a year in the base case, but negative in the worst case.

## What the business should do
Use it to order a human review queue, not to ban automatically. Review about the top 0.3 to 0.5 percent. Collect random labels and move to a supervised model.

## Limits
Fraud patterns are invented and labels are perfect, so results are better than real life. The paper's 84 percent precision from human checkers is not comparable.

## Likely questions
Q: Why not flag accounts with all five stars?
A: Honest buyers often give five stars. With one or two ratings that means nothing.

Q: What does shrinkage do?
A: It pulls an account with little data toward the average, so one rating cannot look extreme.

Q: Why not ban automatically?
A: Honest accounts would be hit. A queue for people is safer.

Q: How deep should we review?
A: While the share of real fraud stays above the break even of 86 percent. That holds up to about 400 per 80,000 users.

Q: Why not supervised learning from day one?
A: There are no labels at the start. An unsupervised score finds the first cases to label.

Q: What about clever fraudsters?
A: Slow or small accounts slip through. Seller links, devices and text are needed.

Q: Why did adding the scores not help?
A: The star score is weak, so it dilutes the strong timing score.

Q: What would you monitor?
A: Precision on a random labelled sample, and the overall fraud rate over time.

## Words explained
Unsupervised: finding odd patterns without labels.
Bayesian: combining evidence with what is normal.
Precision: share of flags that are right.
Recall: share of fraud that we find.
Break even: the point where reviewing stops paying.
