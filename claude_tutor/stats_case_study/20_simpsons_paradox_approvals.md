# Did the new loan approval policy make approvals harder?
Source: stats_case_study/case_studies/20_simpsons_paradox_approvals/README.md, stats_case_study/case_studies/20_simpsons_paradox_approvals/notebooks/01_analysis.ipynb, stats_case_study/case_studies/20_simpsons_paradox_approvals/data/loan_applications.csv

## In 30 seconds
Overall loan approval fell after a new policy. But inside every risk band, approval went up. The overall number fell only because many more risky applicants arrived. This reversal is called Simpson's paradox.

## The business problem
The Chief Risk Officer sees approval drop from about 70 percent to about 66 percent. The credit team says the new rules are more generous. An agent sales campaign also started in the same month. Who is right?

## The data
The data is simulated. It has 27,000 personal loan applications, 12,000 before the change and 15,000 after. Each has a risk band from A, the safest, to D, the riskiest, a sales channel, and whether it was approved.

## How we solved it
1. We compared overall approval before and after, to confirm the drop.
2. We compared approval inside each risk band, so that like is compared with like.
3. We split the total change into two parts, one from decisions and one from who applied.
4. We looked at channels, to find why the mix of applicants changed.
5. We recalculated both periods using the same mix of risk bands. This is called standardising.
6. We checked with two other methods, a pooled odds ratio and a logistic model.
7. We asked about cause, because the right comparison depends on why the mix changed.

## What we found
Overall approval went from 69.6 percent to 65.7 percent, a fall of 3.9 points.
Inside the bands it rose: A by 5.1 points, B by 6.4, C by 5.7 and D by 5.0.
The share of applicants in the two riskiest bands rose from 24 percent to 40 percent.
The higher approvals inside bands were worth plus 5.6 points. The riskier mix was worth minus 9.5 points. Together they give the fall of 3.9.
The agent channel grew from 11 percent to 45 percent of applications. Inside each channel the risk mix did not change.
At the same mix of risk, approval is up about 5.6 points.

## What the business should do
Do not roll back the policy because of the overall number. Report approval by risk band and at a fixed mix. Watch default rates by channel and band. Roll out the next change in stages with a comparison group.

## Limits
This is a before and after comparison with no control group, so other changes could play a part. Risk bands are coarse. We did not study whether the extra approved loans get repaid. The data is simulated.

## Likely questions
Q: How can every part go up while the total goes down?
A: The total is a weighted mix of the parts. If much more of the mix moves into bands with low approval, the total falls even though each band improves.

Q: Why not just trust the overall rate?
A: It mixes the policy with a change in who applied. It answers what happened to the portfolio, not whether the rules got stricter.

Q: Is it always right to compare within groups?
A: No. If the policy itself had attracted the riskier people, the mix would be part of its effect. Then the overall rate matters too.

Q: Why do you say the campaign changed the mix, and not the policy?
A: The growth is all in the agent channel, and risk inside each channel stayed the same. Timing and business knowledge support it, though statistics alone cannot prove it.

Q: Why do the odds ratios differ by band when the point changes are similar?
A: It depends on the scale. A five point rise from 90 percent is a big change in odds. The same rise from 40 percent is a small one.

Q: Can we say the policy caused the rise?
A: Not firmly. It was not a randomised test, so time effects could still be there.

Q: Are more approvals a good thing?
A: Only if the loans are repaid. That needs default data, which this study does not use.

Q: Why not use a logistic regression only?
A: It works and agrees with us. The simple band by band view and the split of the change are easier to explain to leaders.

## Words explained
Simpson's paradox: a trend in the total that reverses inside every group.
Mix effect: change caused by who is in the groups.
Rate effect: change caused by what happens inside the groups.
Standardising: comparing two periods using the same mix.
Odds ratio: a way of comparing chances using odds instead of percentages.
