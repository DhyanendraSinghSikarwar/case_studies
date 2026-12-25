# Offering a second course at the right moment
Source: ml_industry_case_studies/edtech/54_edtech_course_cross_sell_recommendation.md

## In 30 seconds
A course company sends the same discount to every past buyer. The new plan offers courses only to learners who finished their first one, at a moment of success, and picks the course that fits. The goal is to raise second purchases from 7 percent to 9 percent.

## The business problem
The company is BharatUpskill, which is made up. It has about 6 lakh past learners and about 120 courses. About 42,000 buy a second course each year, at about 14,000 rupees. Learners who finished the first course buy again at about 13 percent. Those who did not buy at about 3 percent, and refund more.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data covers purchases, course progress, success moments, browsing, messages and opt outs, and payment status. There are about 84,000 purchases over two years, which is thin across 120 courses.

## How we solved it
1. Gate offers by rules: course one at least 70 percent done, no overdue instalment, consent given, and not too many recent messages.
2. Predict the chance of buying in the next 30 days.
3. Rank courses using which course past learners took next, smoothed for small counts.
4. Count a sale as good only if it is not refunded and the learner makes 25 percent progress.
5. Trigger offers after success moments, such as passing a final test.
6. Keep a random group with no targeted offers.
7. Compare the old blast, a simple popular course rule, and the model.

## What we found
These are targets and assumptions, not measured results.
Second purchases rise from 42,000 to 54,000 a year, about 16.8 crore rupees more revenue, or 9.2 crore of contribution. To get there, learners who finished must buy at about 18 percent instead of 13, if the others still buy at 3 percent on their own. That is a big jump, so it must be tested.

## What the business should do
Help struggling learners finish before selling to them. Test giving no discount to some people. Show instalment costs clearly. Cap messages at about two a month. Judge success by good sales per thousand eligible learners.

## Limits
Past data has the same discount for everyone, so we do not know who would buy without it. New courses have no purchases. Refunds and cancelled instalments show up late.

## Likely questions
Q: Why not give everyone a discount? It works.
A: Some would buy anyway, so margin is given away. A test shows who needs it.

Q: Will we lose sales by not messaging those who have not finished?
A: Some, yes. That is why the plan includes a check on how much finished learners must lift.

Q: Why not a neural recommender?
A: There are too few purchases. Simple transition counts and course tags work better at this size.

Q: Why not one model per course?
A: Many courses have under 300 buyers. A model per course would learn noise.

Q: Why not accuracy?
A: Few learners buy in any month, so predicting nobody buys is over 99 percent accurate. We measure the share of buyers in the group we contact.

Q: How do we know the campaign caused the sales?
A: We compare with the random group that got no targeted offer.

Q: What is a good buy?
A: A purchase that is not refunded and reaches a quarter of the course within 45 days.

Q: How does a new course get sales data?
A: It is matched to similar courses and shown to a small set of well suited learners.

## Words explained
Cross sell: selling another product to an existing customer.
Propensity: the chance someone will buy.
Holdout: a group left out on purpose for comparison.
Incremental: extra sales that would not have happened otherwise.
Smoothing: pulling estimates from small counts toward a sensible average.
