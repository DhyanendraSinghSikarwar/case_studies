# Who gets the buy button, and is it fair

Source: case_studies/ecommerce/cs30_buy_box_seller_quality.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 30). Data folder: case_studies/ecommerce/data/cs30.

## In 30 seconds
When many sellers offer one product, one gets the main buy button. In our simulation, related sellers win most of the time, and some displayed seller ratings are flattering. A fairer rule tried here made customers pay more.

## The business problem
Most shoppers just press the main button, so that seller gets most sales. An outside auditor cannot see the rule, only the results.

## The data
The data is simulated, with a hidden winner rule and pretend survey answers. It is built to match an academic audit of Amazon in India. It says nothing about how Amazon's system really works.

## How we solved it
1. We measure how often related sellers win, and compare with a simple lowest price rule.
2. We fit a model that estimates what drives winning.
3. We check in a survey whether customers agree with the winner.
4. We compare displayed ratings with ratings that include removed bad reviews.
5. We test hiding the number of ratings and showing corrected numbers.
6. We try a fairer ranking rule and work out who pays.

## What we found
Related sellers made 16 percent of offers and won 88 percent of contests. A lowest price rule would give them 67 percent.

In tasks where they had won without being cheapest, only 56 percent of survey votes went to them.

About 74 percent of bad reviews of platform fulfilled sellers were removed from the score. One large seller showed 87 percent positive feedback, but 61 percent with all reviews.

Hiding the number of ratings cut the related share from 59 to 15 percent.

The fairer rule cut the defect rate from 6.0 to 4.7 percent, but customers paid 73 rupees more per order. That is about 5,350 crore a year under our assumed volume.

## What the business should do
Do not ship that rule. First show honest ratings and stop relying on the raw count of ratings. Then test a rule that only lets offers close to the cheapest price compete.

## Limits
Everything is simulated and calibrated to the audit, so matching it is not new proof. Sellers might change prices. The price guarded rule was not tested.

## Likely questions
Q: What is the buy box?
A: The offer chosen for the main add to cart button.

Q: Does winning more prove unfairness?
A: No. Price and delivery also differ, so we compare with a lowest price rule and control for features.

Q: Why is it hard to separate size from favouritism?
A: The related sellers also have by far the most ratings, so the two move together.

Q: Why not use the machine learning model to find bias?
A: Removing the related flag did not change its accuracy at all, even though the statistical model found an effect.

Q: Why did the fairer rule cost more?
A: It ranked quality above price, so pricier offers won more often.

Q: Was the platform better off under it?
A: On paper yes, about 830 crore, but that counts commission on higher prices and assumes nobody buys less.

Q: How should the survey share be counted?
A: Per vote, not per related offer shown, because some tasks show two related offers. That gives 56 percent, close to the audit's 54.

Q: What would you do next?
A: Run the rule silently beside the current one, then test on a random set of products.

## Words explained
Buy box: the default seller on a product page.
Related seller: a seller linked to the platform.
Strike through: removing a review from the score.
Conditional logit: a model of which option wins within a set.
Defect rate: share of orders with a problem.
