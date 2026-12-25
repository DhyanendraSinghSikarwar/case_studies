# Scoring live class instructors fairly
Source: ml_industry_case_studies/edtech/57_edtech_live_class_engagement_instructor_quality.md

## In 30 seconds
Bonuses depend on star ratings that few students fill in, and those mostly reflect the topic and time slot. The new score asks whether learners stayed and took part more than expected for that class. It shows a range, and is used mainly for coaching.

## The business problem
The company is ClassCrest, which is made up. It has about 450 instructors and about 9,900 live sessions a month. The bonus pool is about 12 crore rupees a year. Only about 9 percent of attendees rate a class. Instructors leave at about 22 percent a year.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data includes join and leave times, polls and chats, topic, time slot, class size, learner mix, technical problems and quiz results.

## How we solved it
1. Measure the share of the 90 minutes that learners stayed active.
2. Add quiz gain, so fun classes that teach little do not win.
3. Exclude sessions hit by outages.
4. Fit a mixed model. It adjusts for topic, slot and class mix, and gives each instructor their own effect.
5. Pull estimates for instructors with few classes toward the average.
6. Check that better instructors getting better slots is not distorting the result.
7. Check stability by comparing two halves of each instructor's classes, with a correction for the shorter halves.
8. Use substitute teacher cases and shuffled labels as sanity checks.
9. Randomise the type of feedback instructors receive.

## What we found
These are targets and estimates, not measured results.
About 3.6 crore rupees of bonus money would go to different people. That is fairness, not saving. Coaching the bottom quarter could add about 2.2 crore a year in renewals. Fewer unfair exits could save about 40 lakh. After costs, the net is about 2.1 crore a year.

## What the business should do
Coach first. Give bonuses in broad bands with human review. Do not rank people with too little data. Never dismiss someone on one quarter's score. Publish the rules in advance.

## Limits
Instructors are not assigned to classes at random. The adjustment cannot remove everything. Attendance is not the same as attention. Any published score can be gamed.

## Likely questions
Q: Why not use average rating?
A: Too few people answer, mostly the very happy or angry, and easy topics score higher.

Q: Why a mixed model and not a dummy for each instructor?
A: Dummies are unstable with few classes. A mixed model shrinks small samples toward the average.

Q: What is the catch with a mixed model?
A: It assumes instructor skill is unrelated to the slot and topic. If seniors get good slots, we must add average context per instructor or cross check with dummies.

Q: Why not add seniority to the context model?
A: It would explain away real skill and keep old bias.

Q: Can we fire the bottom 5 percent?
A: No. Some in that group are just unlucky. Start with coaching and observation.

Q: How do you stop gaming, such as constant polls?
A: Use several signals, include quiz gain, and watch sudden jumps.

Q: How do you know it is signal and not noise?
A: Split each person's classes in two and see whether the scores agree.

Q: Why not real time scoring in class?
A: It is meant for coaching, not pressure. Stable estimates need many classes.

## Words explained
Confounder: something else that affects the result, such as the time slot.
Shrinkage: moving a shaky estimate toward the average.
Random effect: each instructor's own estimated push up or down.
Placebo test: shuffle labels and check the effect disappears.
Goodhart's law: a measure used as a target stops being a good measure.
