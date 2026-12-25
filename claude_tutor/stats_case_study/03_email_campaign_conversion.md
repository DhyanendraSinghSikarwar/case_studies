# Did the email campaign really increase loans?
Source: stats_case_study/case_studies/03_email_campaign_conversion/notebooks/01_analysis.ipynb, stats_case_study/case_studies/03_email_campaign_conversion/README.md, data in stats_case_study/case_studies/03_email_campaign_conversion/data/

## In 30 seconds
Yes, but much less than Marketing claimed. The email raised loan take-up from 1.8 percent to 2.2 percent. It still pays for itself many times over. The claim that openers convert three times as often is misleading. A small phone call pilot is too small to judge.

## The business problem
Marketing saw that people who opened the email converted almost three times as often as people who did not. The plan was to double the email budget. A second team also wanted to scale up phone calls from relationship managers.

## The data
The data is simulated. 80,000 eligible customers were split at random, 85 percent to get the email and 15 percent held back. The pilot had 360 affluent customers, half called and half not.

## How we solved it
1. We checked the split matched the plan and the two groups looked alike, because a broken experiment cannot be trusted.
2. We compared everyone sent the email with everyone held back, because only that comparison is protected by random choice.
3. We showed why openers are different people: digitally active customers borrow more even without any email.
4. We used a two proportion z test and a likely range for the difference.
5. We compared that range with the lift needed to break even.
6. For the pilot we used Fisher's exact test, because the counts were very small.

## What we found
Email group 2.23 percent, held back group 1.81 percent. The lift is 0.42 percentage points, with a likely range of about 0.14 to 0.67. In relative terms that is 23 percent more.
That is about 286 extra loans, roughly one for every 238 emails.
Net value is about 24 lakh rupees, with a likely range of about 7 to 39 lakh.
Among people who actually opened it, the effect is about 1.3 points, about half the gap the dashboard showed.
In the pilot, 6 of 180 called customers took a loan against 1 of 180 not called. The p value is about 0.12, so this is not proof.

## What the business should do
Run the campaign again, always keeping a random holdout. Do not double the budget on the openers figure. Change the dashboard to show email against holdout. Run a bigger pilot before scaling phone calls.

## Limits
It is one campaign over 30 days. Some loans may only have been brought forward. The money figures are assumptions from Finance. The finding about engaged customers was not planned in advance.

## Likely questions
Q: Why is comparing openers with non-openers wrong?
A: People choose whether to open. Those who open are already more engaged and more likely to borrow. So the gap mixes the email effect with who the person is.

Q: Why is the holdout so important?
A: It was chosen at random, so it matches the email group in everything except the email. The difference is therefore caused by the email.

Q: Why not just use a chi-square test?
A: For a two by two table it gives the same p value. It does not give the size of the lift or a likely range, which the business needs.

Q: What is a sample ratio mismatch?
A: It is when the group sizes differ from the plan by more than chance allows. It signals something broke. Here the split was fine.

Q: Why Fisher's exact test for the pilot?
A: The expected counts are only about 3.5 per group. The usual approximation is unreliable there and made the evidence look stronger, at about 0.06 instead of 0.12.

Q: So do the phone calls work?
A: We do not know yet. The likely range runs from slightly negative to quite large. Not proven is different from does not work.

Q: How big should the new pilot be?
A: About 331 customers per group if the large effect is real. Over 1,100 per group if the effect is more modest.

Q: A 0.42 point lift sounds tiny. Why bother?
A: Email is very cheap. Break even needs only about 0.035 points, so even the low end of the range pays well.

## Words explained
Holdout: customers deliberately not contacted, for comparison.
Lift: how much higher the result is with the action than without.
Percentage point: the simple difference between two percentages.
Selection bias: a distortion because the groups chose themselves.
P value: how surprising the result would be if there were no effect.
