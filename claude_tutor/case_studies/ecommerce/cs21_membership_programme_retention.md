# Does a paid membership really pay off

Source: case_studies/ecommerce/cs21_membership_programme_retention.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 21). Data folder: case_studies/ecommerce/data/cs21.

## In 30 seconds
Members of a paid plan order much more than others. Most of that is because keen customers join. A random trial recovered the truth, and the plan may lose money.

## The business problem
Zomato Gold gives free delivery for a fee. The question is whether it made people order more, and whether that covers the delivery cost.

## The data
The data is simulated: 40,000 customers over 24 months, with a hidden answer for what each would have done without joining. Company measurement methods are not public, so the evidence is weak.

## How we solved it
1. We compare members with non members, the naive way.
2. We match each member with a similar non member.
3. We use difference in differences, which compares changes before and after.
4. We use a random free trial invitation as a clean source of chance.
5. We look at profit per month, not only orders.
6. We check who gains and size a holdout.

## What we found
The naive gap was 70 percent more orders. The hidden truth was about 12 percent. A gap of 26 percent existed even before the plan launched.

Matching and difference in differences gave about 0.9 to 1.1 extra orders a month, against a true 0.4. Passing the before launch check did not make them right. The random trial gave 0.33, close to the truth but with a wide range.

Matched profit was about plus 2 rupees a member a month, while the truth was minus 38. So the sign was wrong.

Assumed yearly value: naive 97 crore, matched about 2 crore, truth about minus 41 crore.

## What the business should do
Keep a permanent random holdout, judge on profit, not on orders, and test a higher fee or a delivery limit before expanding.

## Limits
All behaviour is invented, including the hidden truth that lets us grade the methods. Renewals and effects on restaurants are not covered.

## Likely questions
Q: Why is the naive comparison wrong?
A: People who order a lot gain more from free delivery, so they join more. That is selection, not cause.

Q: Why did matching fail?
A: It can only match what we observe. The drive to join was partly hidden.

Q: What is difference in differences?
A: Compare how members changed with how non members changed. It assumes both would have moved alike without the plan.

Q: Why did the trial work?
A: The invitation was random, so it shifted joining without depending on the person. That lets us isolate the effect.

Q: Why not use an uplift model to target?
A: It did not find a clear difference between people here.

Q: Why profit and not orders?
A: Members can order more and still cost more in free delivery than they bring.

Q: How big should a holdout be?
A: About 900 per arm to detect a 10 rupee monthly profit change.

Q: When would you expand?
A: Only if the holdout shows profit is not negative and orders rise by more than 0.1 a month.

## Words explained
Selection bias: the joiners were different to begin with.
Counterfactual: what would have happened otherwise.
Matching: pairing similar people.
Instrument: a random push that changes joining.
Holdout: customers kept away from the programme.
