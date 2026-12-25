# Significant but useless, and not significant but promising
Source: stats_case_study/case_studies/22_statistical_vs_practical_significance/README.md, stats_case_study/case_studies/22_statistical_vs_practical_significance/notebooks/01_analysis.ipynb, stats_case_study/case_studies/22_statistical_vs_practical_significance/data

## In 30 seconds
One test had a tiny p-value but the gain was too small to pay for itself. Another was not significant but could be very profitable. Looking only at p-values gives the wrong decision in both.

## The business problem
Test A is a new checkout page. The analyst says conversion rose, p equals 0.0001, so launch. Test B is a fee waiver on a premium card. The analyst says p equals 0.25, so drop it. Are they right?

## The data
The data is simulated. Test A has about 3 million visitors over 28 days. Test B has only 1,200 customers, 600 in each group.

## How we solved it
1. We measured each lift with a likely range.
2. We worked out the break-even lift from costs and earnings, before judging.
3. We compared the range with that break-even line.
4. We checked how much power the small test had.
5. For test B we estimated the chance that the offer is worth it.
6. We asked whether paying for a bigger test makes sense.
7. We showed that significant results from small tests exaggerate.

## What we found
Test A lifted conversion by 0.10 points, range 0.05 to 0.15. It needed 0.20 to break even. The whole range is below that, so it would lose about 17 lakh rupees a year.
Test B lifted conversion by 2.0 points, range minus 1.4 to plus 5.4. Break-even is about 1.33 points.
The small test had only about 21 percent power to detect a 2 point lift.
The chance that the offer beats break-even is about 65 percent, or 54 percent with a cautious starting belief.
Launching now is worth about 30 lakh a year on average. Testing again first is worth about 107 lakh.
In simulations, small tests that did reach significance showed about 4.2 points when the truth was 2.0.
In truth, A would have lost money and B would have earned about 120 lakh a year.

## What the business should do
Do not build A. Do not drop B. Run a bigger test of B. About 4,000 per group detects a 1.8 point lift, and about 7,000 or more per group is needed for the break-even lift. Always state the break-even before testing.

## Limits
Costs, earnings and the three year horizon are assumptions. The probability for B depends on the starting belief. Test A also had a slightly uneven visitor split, and its lift was largest in the first week. The data is simulated.

## Likely questions
Q: How can a result be significant and still not matter?
A: With millions of visitors even a tiny difference is detectable. Significant means probably not zero, not large enough.

Q: Why not just use a lower p-value cut-off?
A: It does not help. Test A would still pass, because the problem is size compared with cost, not certainty.

Q: Does p equals 0.25 mean the offer has no effect?
A: No. The test was too small. The range includes harm, nothing, and a large gain.

Q: How do you find the break-even?
A: Divide the cost by the earnings from one extra customer, and by the number of customers it applies to.

Q: Why not compute power from the observed result?
A: It is just the p-value in another form. Use the range, and power at sensible effect sizes.

Q: What does the Bayesian step add?
A: It gives a direct chance that the lift beats break-even. You must state your starting belief.

Q: Why test again instead of launching now?
A: The answer could still change the decision, and the test is cheap compared with what is at stake.

Q: Why not collect more data for A too?
A: Its whole range is already below break-even. More data is unlikely to change the decision.

## Words explained
Practical significance: large enough to matter for the business.
Confidence interval: a likely range for the true value.
Power: the chance a test detects a real effect.
Lakh: one hundred thousand.
