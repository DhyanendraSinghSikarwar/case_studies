# Online exam monitoring that does not punish the honest
Source: ml_industry_case_studies/edtech/60_edtech_exam_proctoring_cheating_detection.md

## In 30 seconds
Simple rules flag many honest students and even cancel exams automatically. The new system only ranks sessions for human reviewers and gives them evidence. No one is penalised without human review and a chance to appeal.

## The business problem
The company is ExamSetu, which is made up. About 2 lakh exam sessions a month are monitored. About 2,700 involve real cheating. Today's rules flag 28,000 and catch about 1,485. About 340 honest students a month are wrongly disqualified.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data includes webcam and audio signals, screen events, answer timing and patterns, device and network links, and reviewer decisions. Many test takers are under 18. There are 13 reviewers, able to do about 26,000 reviews a month.

## How we solved it
1. Use labels confirmed by a review panel, not the old rule flags.
2. Audit a random sample of unflagged sessions, to see what is missed.
3. Score each session with gradient boosting, plus an unusual pattern detector for new tricks.
4. Check answer copying, allowing for question difficulty and shared coaching.
5. Set thresholds by stakes. Review 25 percent of high stakes sessions and 7.5 percent of medium ones. Mock tests get no webcam review.
6. Treat lost network frames as missing, not as absence.
7. Process video on the device and keep only short clips for a limited time.
8. Check flag rates across groups and devices.

## What we found
These are planning targets, not measured results.
Catches rise from about 1,485 to about 2,160 a month with the same team. Precision rises from about 5 percent to about 9 percent. So about 9 in 10 reviewed students are still innocent. Net measurable benefit is about 1.2 crore rupees a year. The bigger gain is trust.

## What the business should do
Remove automatic cancellation at once. Give reviewers evidence, not a verdict. Offer an appeal and an alternative to webcam. Redesign exams with question pools and random order. Get legal advice before monitoring children.

## Limits
Face and gaze tools can be less accurate in poor light and for some people. Cheaters adapt. Random audits find only about 10 to 20 real cases a quarter, so missed cheating is hard to estimate. Children's data rules need legal review.

## Likely questions
Q: Why not fail anyone with a very high score?
A: Most flagged students are honest. Automatic penalties would hurt many of them.

Q: Why not measure accuracy?
A: Flagging nobody is about 98.65 percent accurate. We measure cheats caught within reviewer capacity, and precision.

Q: Why not one deep model on the video?
A: It is biased, hard to explain, heavy and invades privacy.

Q: Why not flag looking away?
A: It is common thinking behaviour and can relate to disability. It is one of the most biased signals.

Q: Two students share many answers. Is that cheating?
A: Not on its own. Shared coaching creates shared mistakes. We test how surprising the match is and look for a second clue.

Q: Why not train on the old rule flags?
A: The model would only copy the old false alarms.

Q: What about poor internet?
A: Missing frames count as missing data, and students may reconnect.

Q: Can we catch everyone?
A: No. About 80 percent is the plan. Better exam design handles more than extra surveillance.

## Words explained
Triage: sorting what humans should look at first.
Precision: of those flagged and reviewed, the share truly cheating.
Recall: of all cheating, the share we catch.
Base rate: how common cheating really is.
Planted cheat test: hired testers cheat on purpose to check detection.
