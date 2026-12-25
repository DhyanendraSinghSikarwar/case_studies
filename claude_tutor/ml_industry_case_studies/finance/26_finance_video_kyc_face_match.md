# Checking identity on a video call
Source: ml_industry_case_studies/finance/26_finance_video_kyc_face_match.md

## In 30 seconds
A lender verifies customers by video. The system checks that the face matches the ID, that the person is live, and that the ID is not edited. A human officer still decides. The net benefit is about 10 crore rupees a year.

## The business problem
The company is Lumen Finserv, which is made up. It runs 10,000 sessions a day. About 8 percent of genuine people are wrongly rejected, and about 15 percent of attacks get through.

## The data
This is a written case study with teaching numbers, not real data.
About 36.5 lakh sessions a year include about 18,250 attacks. Attacks are only half a percent.

## How we solved it
1. Add a picture quality check and ask for a retake.
2. Fine tune a face matching model on our own users and phones.
3. Check liveness, so photos and replays fail.
4. Check the ID for editing, and check device signals such as fake cameras.
5. Combine scores with two thresholds: reject, quick confirmation, or full review.
6. Measure errors for each skin tone, age, gender and phone type, using a consented audit sample.
7. Keep data only as long as required.

## What we found
These are targets. Wrong rejection falls from 8 to 3 percent, gaining about 72,600 customers, about 6.5 crore, plus 1.1 crore less retry work. Attacks accepted fall from 15 to 4 percent, saving about 5 crore. After about 2.5 crore cost, net is about 10 crore.

## What the business should do
Run silently for four weeks. Do not launch if any group is treated much worse. Test new attack types every month.

## Limits
Attackers change quickly. Only people accepted before have outcomes. All figures are teaching numbers.

## Likely questions
Q: Why not a very strict threshold?
A: It rejects many real people. Use the cost of each mistake and a middle band for humans.

Q: Why not keep the vendor score alone?
A: One cut-off fails on poor cameras and old ID photos, and has no liveness check.

Q: Can deepfakes get through?
A: Some might. Random challenges and camera checks help, and an officer sees every session.

Q: Why not overall accuracy?
A: Accepting everyone is 99.5 percent accurate.

Q: Can skin tone be a model input?
A: No. It is used only for fairness audit.

Q: Why split by person and device?
A: So the model cannot remember faces or devices.

Q: What if the service goes down?
A: Sessions go to full human review.

Q: Why not automate the decision fully?
A: The rules require human oversight.

## Words explained
FRR: share of genuine people wrongly rejected.
FAR: share of impostors wrongly accepted.
Liveness: proof a real person is present.
Cohort: a group such as an age band.
