# Did the festive nudges really work

Source: case_studies/fintech/03_nudge_campaign_ab_test.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 22, Axis Bank), case_studies/fintech/data/generate_case_3.py

## In 30 seconds
A bank sent Diwali messages asking customers to set up bill payments or take a personal loan. One in five customers was randomly held back. Comparing the groups shows the messages caused 1.53 times more bill payment sign-ups and 10 percent more loans. The extra revenue is about 1.9 crore rupees for about 8 lakh of cost. Outcomes are simulated.

## The business problem
Sign-ups and loans rise at Diwali anyway. So a rise during a campaign proves nothing. The bank needs to know whether the messages caused the rise, which channel works best, which customers to target, and whether the test itself can be trusted.

## The data
Customer details come from a real public Portuguese bank data set, copied up to 200,000 customers. The experiment and all results are simulated, tuned to Axis Bank's published figures. This is not Axis Bank data.

## How we solved it
1. We checked that the groups were split as designed. This is called a sample ratio check.
2. We compared the messaged group with the held back group.
3. We used a method called CUPED, which uses earlier behaviour to reduce noise.
4. We compared the four channels: text message, email, WhatsApp and app notification.
5. We predicted who is most moved by a message. This is called uplift.
6. We converted the results into money and return on spend.

## What we found
The split check failed on the marketing export. It was missing 2,608 customers, all from the app notification group with inactive apps. That made notifications look better than they were. We fixed it by using the full assignment list.

Bill payment sign-ups went from 3.7 percent to 5.7 percent. That is 1.53 times, with a range of 1.45 to 1.61.

Personal loans went from 2.47 percent to 2.73 percent, which is 10 percent more, with a range of 3 to 18 percent. Loan sizes did not change.

Each messaged customer brought 119 rupees of extra revenue, with a range of 26 to 213. Return on spend is about 23 times in the base case and about 3 times in the worst case.

App notifications and WhatsApp drove most bill payment sign-ups. An extra sign-up cost 111 rupees by notification and 279 by WhatsApp, against 408 to 537 by email or text. For loans, the channel differences were too small to prove.

The top 40 percent of customers by predicted uplift gave 57 percent of the effect.

## What the business should do
Keep funding the programme. Send app notifications to active app users and WhatsApp to inactive ones. Target by uplift when message volume is limited. Keep a permanent held back group and check the split every day. Test the new channel plan in a fresh experiment before trusting it.

## Limits
Results and effect sizes are assumptions. Opt outs and complaints are not simulated. A two month festive test may overstate the long run effect. The best channel plan was picked and judged on the same data, so it is likely optimistic.

## Likely questions
Q: Why do we need a held back group?
A: It shows what would have happened without the campaign. Without it you only count people who might have acted anyway.

Q: Why not compare before and after?
A: Diwali itself raises activity, so before and after mixes the season with the campaign.

Q: What is a sample ratio mismatch?
A: The group sizes are not what the design promised. It usually means a logging or data bug, and results should not be trusted until it is fixed.

Q: What does intention to treat mean?
A: Everyone stays in the group they were assigned to, even if the message never reached them. It keeps the comparison fair.

Q: Was the held back group big enough?
A: For the loan effect it gave exactly 80 percent power, so it was enough but with no spare room.

Q: Why target by uplift and not by who is likely to buy?
A: Some people will buy anyway, so messaging them adds nothing. Uplift looks for people whose behaviour changes.

Q: Did CUPED help?
A: A lot for the engagement measure, cutting noise by 68 percent. Hardly at all for rare events like loans.

Q: What should we watch after launch?
A: Extra sign-ups against the held back group, opt outs, complaints, and whether nudged borrowers miss payments more often.

## Words explained
Control group: customers who get no message.
Uplift: the change in behaviour caused by the message.
Power: the chance a test detects a real effect.
Return on spend: gain divided by cost.
CUPED: using past behaviour to make a test less noisy.
