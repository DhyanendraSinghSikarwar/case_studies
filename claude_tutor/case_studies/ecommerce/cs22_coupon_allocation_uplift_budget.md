# Who should get which discount within a budget

Source: case_studies/ecommerce/cs22_coupon_allocation_uplift_budget.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 22). Data folder: case_studies/ecommerce/data/cs22.

## In 30 seconds
We choose a price for each rider so revenue is highest while the average discount stays on budget. Personalising beat random prices a little but did not beat the current group rule.

## The business problem
A company can offer different prices. Too many discounts waste money and too few lose riders. The design follows Meituan's bike coupon system, not an Indian company.

## The data
The data is simulated, about 2 lakh users with a hidden price response. Some traffic is shown random prices, which the model learns from.

## How we solved it
1. We predict the chance of buying at each price.
2. We calibrate the predictions and force the chance to fall as price rises.
3. We pick prices with a budget multiplier that trades revenue against discount cost.
4. We adjust that multiplier during the day with a controller.
5. We compare with random, flat, manual and group based rules and a perfect oracle.
6. We check training on biased logs and size a live test.

## What we found
Revenue per exposed user was 10.17 rupees for the model, 9.84 for random, 9.92 for a flat price, 10.27 for the group rule and 11.32 for the oracle. So the model got only 22 percent of the possible gain and lost to the current method.

Calibration removed all curves where a higher price gave more sales, but did not add revenue.

A live test would need about 9.85 lakh users per arm to see the true gap.

Training on targeted, biased logs was 8.4 percent worse than random. A controller kept the average price on budget, where a fixed setting drifted 1.5 percent under.

## What the business should do
Do not replace the group rule yet. Do use the budget controller, keep a slice of random traffic, improve the model and test again with enough users. Against random coupons the value is about 4.9 crore a year, but against the current rule it is about minus 1.6 crore.

## Limits
Demand is invented and the setting is not Indian. Meituan reported a gain over its offline system, which we did not reproduce.

## Likely questions
Q: What is uplift?
A: It is the extra buying caused by the offer, compared with no offer or another offer.

Q: Why not just predict who will buy?
A: Some would buy anyway. Discounting them only loses money.

Q: Why must demand fall with price?
A: A rising curve would make the optimiser raise prices for wrong reasons.

Q: Why random traffic?
A: Logged offers were targeted, so their results mix the offer with who got it.

Q: What does the multiplier do?
A: It sets how much revenue we give up to save discount budget. Higher means stricter.

Q: Why did the group rule win?
A: Grouping is stable and less noisy. A single user estimate has more error.

Q: Why not run a short test?
A: The gap is tiny, so a small test usually cannot see it.

Q: What would you improve next?
A: Build the price rule into the model and try uplift forests.

## Words explained
Elasticity: how buying changes with price.
Calibration: predicted chances match reality.
Lagrange multiplier: a price put on using budget.
PID controller: a rule that corrects drift step by step.
Oracle: the best possible choice if the truth were known.
