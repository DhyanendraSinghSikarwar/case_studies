# Pricing car insurance fairly for each risk
Source: ml_industry_case_studies/finance/17_finance_motor_insurance_pricing.md

## In 30 seconds
A car insurer prices with an old rate table. It overcharges good drivers, who leave, and undercharges bad risks. A better model of how often and how costly claims are is expected to save about 66 crore rupees a year.

## The business problem
The company is RoadSure, which is made up. It insures about 25 lakh private cars and earns about 3,000 crore rupees of own damage premium. Claims cost about 2,070 crore, a loss ratio of 69 percent. The third party premium is fixed by the government, so this case prices only damage to the customer's own car.

## The data
This is a written case study with teaching numbers, not real data.
Four years of history give about 1 crore policy years and 18 lakh claims. Only about 6 percent of customers share driving behaviour data.

## How we solved it
1. Model claim frequency with a count model, allowing for how long each car was insured.
2. Model claim cost with a model for skewed amounts, using only policies with claims.
3. Multiply the two to get the pure premium.
4. Cap very large claims at 2.5 lakh and share the excess as a small load on everyone.
5. Use boosting to find patterns, then express them as clear factors in a simpler model that can be filed with the regulator.
6. Test on the later year and keep each customer on one side.
7. Cap telematics discounts, since opted in drivers are not typical.

## What we found
These are planned figures. Claims cost falls by about 2.2 percent of premium, so the loss ratio moves from 69 to about 66.8 percent, about 66 crore. The new model separates the top and bottom tenth of risks by about 4.5 times, against 2.6 for the old table.

## What the business should do
Test on 10 percent of new business within the filed range. Watch conversion for good risks. Cap price changes at renewal.

## Limits
True losses take over a year to show. The saving rests on a simulation. All figures are teaching numbers.

## Likely questions
Q: Why model frequency and cost separately?
A: They move differently. Accidents may fall while repair costs rise.

Q: Why not one Tweedie model?
A: It works, and is used as a cross check. The split gives more insight.

Q: Why not the most accurate machine learning model?
A: Prices must be filed and explained. A clear model built from its findings loses little accuracy.

Q: Why not measure with R squared?
A: Most policies have no claim, so a few big claims dominate. Count and cost deviance are better.

Q: Why cap large claims?
A: A few huge claims are mostly bad luck and would distort prices.

Q: What if a rival cuts prices in a city?
A: Cut only where expected losses leave room.

Q: What about a brand new car model?
A: Borrow from similar cars until it has its own experience.

Q: What is the offset for exposure?
A: It tells the model how long the car was covered, so short policies are not misread as safe.

## Words explained
Loss ratio: claims divided by premium.
Frequency and severity: how often claims happen and how big they are.
Pure premium: expected claim cost for a year.
Own damage: cover for repairs to your own car.
