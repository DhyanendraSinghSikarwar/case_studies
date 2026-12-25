# Spotting learners who are about to drop out of a course
Source: ml_industry_case_studies/edtech/09_edtech_dropout_prediction.md

## In 30 seconds
An online course company loses many learners part way through. Mentors call them only after two quiet weeks, which is too late. The plan is to score every active learner each week for the risk of going quiet soon. Mentors get a short list with reasons. The case expects dropout to fall from 38 percent to about 33 percent.

## The business problem
The company is SkillSutra, which is made up. It teaches about 3.2 lakh learners a year on 12 week courses. About 38 percent drop out. Each dropout costs about 6,500 rupees, so the yearly cost is about 79 crore rupees. There are 120 mentors, who can make about 15,000 calls a week. Today they call after 14 days with no login, and that saves only about 4 percent of those called.

## The data
This is a written case study with teaching numbers. No data set comes with it.
The imagined data covers logins and video time, live class attendance, assignments and quizzes, doubts asked, the sign up form, payments, support tickets and device use. Two years would give about 54 lakh rows, one row for each learner in each week.

## How we solved it
1. Define dropout clearly. It means 21 days in a row with no learning activity, or a withdrawal or refund request. Approved pauses do not count.
2. Treat never started learners as a separate problem, because they need onboarding help.
3. Make one row per learner per week. Each week we ask: will this learner drop out within the next three weeks?
4. Build features only from what was known on that date, so the model never sees the future.
5. Start with a simple rule, such as fewer than two active days in the last week. The model must beat it.
6. Train a gradient boosting model, which is many small decision trees added together.
7. Test on later cohorts, keep each cohort fully in train or test, and report results week by week.
8. Turn scores into tiers. The top 5 percent get a mentor call. The next 10 percent get a personal WhatsApp plan. Others get automated nudges.
9. Keep a random group with no contact, so we can measure whether contact really helps.

## What we found
These are planned targets and assumptions, not measured results.
In the top 15 percent flagged, at least half should really drop. The base rate is about 14 percent. About 1.1 lakh learners would be flagged over their courses, catching about half of all dropouts. If help saves a quarter of those, about 15,200 learners stay. That is worth about 9.9 crore rupees. Calls and nudges cost about 1 crore. Net benefit is about 9 crore rupees a year.

## What the business should do
Flag early, at the end of week two, and rescore weekly. Give mentors three plain reasons for each learner. Test calls against no calls by random choice. Share patterns by course module with the academic team, so they can fix hard parts.

## Limits
The 25 percent save rate is a pilot figure and must be checked. Past mentor calls distort the history. New courses have no data of their own. Early weeks give weak signals.

## Likely questions
Q: Why not use accuracy?
A: If the model says nobody drops, it is already about 86 percent accurate. That helps no one. We judge the list mentors can act on.

Q: Why not a deep sequence model on clicks?
A: It is harder to explain and to maintain. It is not worth it for a first version.

Q: Why not split the data at random?
A: The same learner or cohort would appear in both train and test. The score would look better than it really is.

Q: Why is lead time so important?
A: A perfect warning on the day someone leaves is useless. We want at least two weeks of warning.

Q: Why not call everyone who is behind?
A: Mentor time is limited, and many learners recover on their own. We call where help is most likely to matter.

Q: Does a high risk mean a call will help?
A: No. Risk and being saveable are different things. Only a randomised test, and later an uplift model, can tell us that.

Q: How do you handle a new course?
A: Compare each learner with others in the same cohort, not with fixed minute counts. Add course difficulty, and watch closely at first.

Q: How long before we know if a flag was right?
A: Up to six weeks. A quiet spell that starts in week three takes 21 days to confirm.

## Words explained
Cohort: a group who start a course together.
Checkpoint: the weekly moment when we score learners.
Leakage: using information you would not have had at the time.
Lead time: how early the warning arrives.
Precision: of those flagged, the share who really drop.
Control group: people left alone on purpose, for comparison.
