# Grading written answers automatically, with teachers as backup
Source: ml_industry_case_studies/edtech/52_edtech_subjective_answer_grading.md

## In 30 seconds
Teachers grade millions of written answers. It is slow and costly, and teachers do not always agree. A model scores each answer against the marking scheme. When it is confident and the stakes are low, the score goes out in minutes. Otherwise a teacher decides.

## The business problem
The company is MarkMitra, which is made up. Learners submit about 40 lakh written answers a month. Human grading costs about 5.06 crore rupees a month. The typical wait is about 38 hours. About 35 percent of learners skip writing practice because feedback is slow.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data has about 2.2 crore graded answers from two years. About 12 lakh were graded by two teachers, which forms the trusted set. Answers are typed or photographed, in English, Hindi, Hinglish and regional languages.

## How we solved it
1. Label each answer with the agreed score of two teachers, or a senior reviewer if they disagree by more than one mark.
2. Measure how well two teachers agree, using quadratic weighted kappa. This is the benchmark. Also compare the model with each single teacher, so the comparison is fair.
3. Start with simple baselines: keyword matching and text similarity.
4. Train a multilingual language model that scores against the rubric. Use a large language model for brand new questions and for feedback wording.
5. Release a score automatically only when confidence is high and stakes are low.
6. Add checks for keyword stuffing, blank or copied answers, poor photo reading and unusual answers.
7. Split the test data by whole question, so the model cannot memorise questions.
8. Audit 10 percent of automatic grades with teachers, and send every dispute to a human.

## What we found
These are planning figures, not measured results.
Teachers agree at about 0.78 on long answers and 0.84 on short ones. The target is within 0.02 of that. About 60 percent of answers would be graded automatically, which is 24 lakh a month. The net saving is about 2.3 crore rupees a month. That is about 27 crore a year before platform costs of 3 crore, so about 24 crore after them.

## What the business should do
Start with short answers. Set the confidence bar for each question and language. Keep high stakes and borderline answers with teachers. Watch agreement, large errors and dispute rates.

## Limits
Even a 1.5 percent large error rate means about 36,000 badly marked answers a month. The random audit sees only about 3,600 of them. The rest depend on learners disputing. Labels are noisy, and new questions have no history.

## Likely questions
Q: Why not aim for 95 percent agreement?
A: Two good teachers do not agree that much. Far beyond their level, the model is mostly copying one person's habits.

Q: Why not just use a large language model for everything?
A: It costs more per answer, can vary between runs and can be talked into a higher score. A fine tuned model is cheaper and steadier for the bulk.

Q: Why quadratic weighted kappa and not accuracy?
A: It accounts for chance agreement and punishes big mistakes more than small ones. Being off by three marks is worse than being off by one.

Q: What if a learner lists keywords to fool it?
A: A gaming detector checks keyword density and coherence. Stuffed answers are capped and sent to a teacher.

Q: What about a new question?
A: Teachers grade the first 200 answers, with the language model helping. Only after the calibration check is it released automatically.

Q: Is it fair to Hindi handwriting?
A: We report quality for each language and writing type. Where it is weaker, more answers go to teachers.

Q: Why split by question?
A: If the same question is in train and test, the model can learn its usual score. That hides poor grading of new questions.

Q: How is maths handled?
A: Each step is checked separately from the final answer, because marks are given for steps.

## Words explained
Rubric: the marking scheme.
Quadratic weighted kappa: an agreement score where one is perfect and zero is chance.
Calibration: when the model says it is 90 percent sure, it is right about that often.
OCR: software that reads text from a photo.
Human in the loop: people check or decide the uncertain cases.
