# Recommending what a student should study next
Source: ml_industry_case_studies/edtech/51_edtech_next_best_content_recommendation.md

## In 30 seconds
A test preparation app shows popular videos. Students watch a lot, but their scores barely move. The new system ranks content by how much it will help this student learn, never skips prerequisites, and tries new items only when safe. The case hopes to lift renewal from 52 percent to 56 percent.

## The business problem
The company is PrepNaksh, which is made up. It has about 6 lakh paid subscribers at about 7,500 rupees a year. About 78 percent of study time goes to video and only 22 percent to practice. An earlier model that ranked by watch time raised watch time by 11 percent, but scores and renewal did not improve.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data covers the content library of about 2.6 lakh items, every play and answer, skill levels per topic, mock test results, exam goals and device quality. Only about 35 percent of students take mocks regularly.

## How we solved it
1. Define the real goal as better mock test scores on the topics studied.
2. Use a faster stand in: improvement on fresh questions within 7 days.
3. Filter out items whose prerequisite topics the student has not mastered.
4. Compare with a simple rule: study your weakest eligible topic next.
5. Rank with a gradient boosting model that predicts learning gain.
6. Explore new items with a contextual bandit, a method that tries options and learns from results. Explore much less near exams, and not at all in the last two weeks.
7. Correct for the fact that only items shown in the past have data. This needs logged chances of being shown, which first needs some randomised exploration.
8. Run a randomised test for at least 8 weeks.

## What we found
These are assumptions about a future test, not real results.
The mock gain rises from 6.0 to 7.6 percentile points in 8 weeks. That would add about 24,000 renewals, worth about 18 crore rupees of revenue, or about 10.8 crore of contribution. After costs, the net is about 8 crore. The link between gain and renewal comes from surveys, so it may not be cause and effect.

## What the business should do
Ship the learning based ranker against the weakest topic rule. Treat clicks and study time only as safety checks. Check regularly that the 7 day measure still predicts mock results. Keep teachers involved in prerequisite rules. Follow consent rules for children.

## Limits
Mock results arrive late and only for some students. The stand in measure can be noisy or gamed. Weak students may gain partly by chance, because very low scores tend to rise anyway. New lessons have no history.

## Likely questions
Q: Why not maximise watch time? We have lots of data on it.
A: It was tried. Watch time rose but scores did not. The student pays for a better rank, not more video.

Q: Why not reinforcement learning over the whole study path?
A: It needs huge data and a simulator, and exploring on real students is unsafe. A one step ranker comes first.

Q: Why is the prerequisite rule a filter and not part of the model?
A: A rule that must never break should not be left to learned weights. So ineligible items are removed before ranking.

Q: Why not just use collaborative filtering?
A: It says people like you watched this. Those people may already have the foundation that this student lacks.

Q: What happens with a brand new student?
A: They take a 6 question check. Then they follow the syllabus order, informed by similar students.

Q: What if watch time falls?
A: That can be fine, if practice rises and weekly activity and retention hold. The guardrail is that study time should not fall more than 5 percent.

Q: How do you know the gain is not just keen students?
A: Students are assigned to the two feeds at random. Keen students land in both groups.

Q: How does a new video get seen?
A: It gets a small capped share of views, about 3 percent, only among students ready for it.

## Words explained
Proxy: a quick stand in for a slow real outcome.
Prerequisite: something you must learn first.
Propensity: the chance the old system showed an item to a student.
Off policy evaluation: estimating how a new ranker would do, using old logs.
Contextual bandit: a method that chooses, watches the result and improves.
