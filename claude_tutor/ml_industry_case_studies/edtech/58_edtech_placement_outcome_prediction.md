# Honest guidance on job placement chances
Source: ml_industry_case_studies/edtech/58_edtech_placement_outcome_prediction.md

## In 30 seconds
A career program advertises that 82 percent get placed. That counts only a narrow group. Out of everyone who enrolled, only about 24 percent have a verified placement. The plan is to estimate each person's chances honestly, use them to guide and support, and never to reject anyone.

## The business problem
The company is CareerPatha, which is made up. About 24,000 learners enrol each year at about 1.2 lakh rupees. About 61 percent complete. A placement assured plan refunds the fee if no job comes, and refunds cost about 9.9 crore rupees a year.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data includes background, entry test scores, hours available, attendance, projects, mock interviews, job market demand and verified offers. The outcome is known 9 to 15 months after joining.

## How we solved it
1. Define placed as a verified, relevant job within 6 months of completing.
2. Model two steps: completing, then getting placed after completing.
3. Count everyone enrolled, including dropouts.
4. Deal with silent learners by phoning a random sample of those who did not answer, and weighting them up.
5. Compare with simple program rates, then use logistic regression and gradient boosting.
6. Check calibration, because the numbers will be told to people.
7. Give advice on things learners can change, such as skills and study hours.
8. Audit fairness by gender, college tier, city and language.

## What we found
These are estimates and targets, not measured results.
Refunds could fall by about 1.8 crore rupees a year. Fewer early dropouts could keep about 2.2 crore. After costs, about 3.4 crore. An honest talk may also lose about 1 percent of enrolments, about 2.9 crore of billings. Leaders should see both.

## What the business should do
Share a range, not a single number. Offer preparation courses. Never auto reject. Publish outcomes for all enrolled learners, with clear definitions. Do not reward counsellors for selling to poor fits.

## Limits
Outcomes come late and the job market can change. Placed people reply more often. A phone sample of 300 has a margin of about 6 points. Old counsellor choices shaped who is in the data.

## Likely questions
Q: Why is 82 percent misleading?
A: It counts only those who registered for placement and met conditions. Against all enrolled, verified placement is about 24 percent.

Q: Why not reject weak applicants?
A: It is unfair, legally risky, and the score is uncertain. Use it to prepare people.

Q: Why is re weighting with a response model not enough?
A: It assumes silence depends only on things we can see. Here people stay silent because they were not placed. So we need the phone sample.

Q: Why not train only on completers?
A: Then we could not predict dropout, which is the biggest loss.

Q: Why not use college tier if it predicts well?
A: The learner cannot change it, and it stands in for income and opportunity. Keep it for fairness checks, not advice.

Q: Why calibration more than ranking?
A: If we say 4 in 10, about 4 in 10 should be placed.

Q: What if the hiring market drops?
A: Add job demand features, retrain on recent data and update what we tell people.

Q: Why not deep learning on resumes?
A: It is hard to explain, adds bias risk and needs more data.

## Words explained
Survivorship bias: judging only those who stayed.
Non response bias: the people who answer differ from those who do not.
Calibration: stated chances match what really happens.
Censoring: the outcome has not had time to happen.
Funnel: the steps from enrolled to completed to placed.
