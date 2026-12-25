# A shorter test that adapts to each student
Source: ml_industry_case_studies/edtech/53_edtech_knowledge_tracing_adaptive_testing.md

## In 30 seconds
Every student gets the same 60 question test. Many questions are too easy or too hard, and many students quit. An adaptive test picks each next question from how the student answered so far. The aim is the same precision in about 25 questions.

## The business problem
The company is GyanGauge, which is made up. About 8 lakh diagnostic tests start each month and about 71 percent finish. It takes about 45 minutes. About 55 percent of questions tell us little about that student.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data is the log of answers and time taken, a bank of about 1.8 lakh questions in six languages, and a study where 20,000 students take a long 100 question test as a check. About 6 crore responses arrive each month.

## How we solved it
1. Treat skill as hidden. We only see right or wrong answers.
2. Use item response theory, which links the chance of a correct answer to the student's skill and the question's difficulty.
3. Pick the next question that gives the most information, while covering all major topics.
4. Stop when the uncertainty is small enough, after at least 15 and at most 40 questions.
5. Control exposure, so the same few questions are not shown to everyone and leaked.
6. Try new questions as unscored pilot items until there are enough responses.
7. Check whether questions behave differently across languages for students of equal skill.
8. Use deeper sequence models only behind the scenes for practice suggestions, not for the reported score.

## What we found
These are targets and assumptions, not measured results.
Completion rises from 71 to 86 percent, about 1.2 lakh more finished tests a month. If 3 percent of those buy a 6,000 rupee plan, that is about 26 crore rupees a year. Costs are about 2.5 crore a year. Reaching the target in 25 questions needs questions that separate students well. With the simplest model, 25 questions is not enough, so the length must be checked by simulation.

## What the business should do
Run fixed against adaptive tests by random choice for new students. Report mastery as a range with the evidence behind it. Keep the fixed test as a fallback. Fix or remove unfair questions.

## Limits
A test sees only a few questions per topic. Guessing and careless slips add noise. New questions need time before they can count. The extra sales figure is an assumption.

## Likely questions
Q: Why not use a deep knowledge tracing model for the score?
A: It may predict a little better, but teachers cannot explain it. The score must be understood and trusted.

Q: Why not just use percent correct?
A: Students see different questions, so percent correct is not comparable. Someone given easy questions would look strong.

Q: Why is difficulty not just the share who got it right?
A: In an adaptive test, weak students see easier questions. The share must be adjusted for who saw them.

Q: How does it handle guessing?
A: A model can include a guessing chance, and very fast answers count for less. One lucky answer never proves mastery.

Q: Why not always show the single most informative question?
A: The same questions would be seen too often and leak. We choose at random among the best five.

Q: When does the test stop?
A: When the uncertainty reaches the target of 0.33, each major topic has at least three questions, and 15 have been asked. It never goes past 40.

Q: How do we know a short test is valid?
A: We compare it with the long test taken by the same students.

Q: What if regional language users score lower?
A: We compare students of equal overall skill on each question. A large gap suggests the wording is unfair, so we revise it.

## Words explained
Item response theory: a way to measure skill and question difficulty on one scale.
Standard error: how uncertain an estimate is.
Discrimination: how sharply a question separates stronger and weaker students.
Exposure control: limiting how often a question is shown.
Cold start: a new question with no answers yet.
