# A satisfaction survey: who did we really hear from?
Source: stats_case_study/case_studies/18_survey_sampling_bias/notebooks/01_analysis.ipynb, stats_case_study/case_studies/18_survey_sampling_bias/README.md

## In 30 seconds
A bank's email survey gave a satisfaction score of seven point nine out of ten, with a very small margin of error. But only five percent replied, and they were not typical. The true score was about seven point one. A small margin of error does not mean the answer is right.

## The business problem
The head of retail banking wants to publish seven point nine as a record in the annual report. Should they?

## The data
The data is simulated. It is not real customer data. All forty thousand active customers were invited and two thousand and fifty eight replied. There is also a phone follow up that reached two hundred and forty six people who had not replied. An answer key with true scores is used only for grading.

## How we solved it
1. We calculated the score as if replies were a random sample.
2. We compared who replied with all customers, since the bank knows their age, app use and complaints.
3. We gave replies weights, so under represented groups count more.
4. We used the phone follow up of randomly chosen non repliers.
5. We asked how different non repliers would need to be to change the conclusion.
6. We simulated different sampling designs.

## What we found
The naive result was a score of seven point eight seven and a net promoter score of plus nineteen.
Older customers and app users replied more, and people with complaints replied less. Reply rates ran from under two percent to about twelve percent.
Weighting lowered the score to about seven point six three, removing about thirty percent of the error. It could not remove the rest, because happier customers reply more even within the same group.
Phone follow up people averaged seven point two eight, and combining gave seven point three one.
The truth was seven point zero seven, and the net promoter score was minus thirteen. No estimate's range included the truth. For the follow up, the miss was bad luck in which people were sampled.
Customers who had left scored about five point two, so the experience of everyone served that year was lower still.
A random sample of eight hundred would have been unbiased. Eight hundred volunteers were precisely wrong every time.

## What the business should do
Do not publish seven point nine. If a number is needed, give a range of about seven point three to seven point six, with the reply rate and who it covers. Next time, use a stratified random sample with reminders and follow up. Add an exit survey for leavers.

## Limits
The data is simulated. Weights use only what the bank knows about customers. In the simulation, who could be reached by phone was random, which is rarely true in real life.

## Likely questions
Q: The margin of error was tiny. Why is it wrong?
A: The margin of error measures only chance from sampling. It says nothing about who chose to answer.

Q: Would more replies help?
A: Not if they come the same way. You would get a narrower range around the same wrong number.

Q: Why not just weight the data?
A: Weighting fixes differences we can see, like age. It cannot fix happy people replying more than unhappy people who look the same.

Q: Why phone only a few people?
A: A small random sample of non repliers tells us about the large silent majority. More volunteers would not.

Q: What is raking?
A: It adjusts weights repeatedly until the replies match the customer base on several traits.

Q: Why not sample a few branches only?
A: Customers in the same branch are alike, so you learn less than the sample size suggests. The usual formula then overstates certainty.

Q: What is a net promoter score?
A: The percentage who score nine or ten minus the percentage who score six or below.

Q: Can we compare with last year's score?
A: Only if the method and the mix of people replying are the same. Otherwise a change may just be a change in who answered.

## Words explained
Non response bias: people who do not answer differ from those who do.
Weighting: giving some replies more say so the mix looks right.
Survivorship bias: only seeing those who stayed.
Effective sample size: how much information a weighted sample really holds.
