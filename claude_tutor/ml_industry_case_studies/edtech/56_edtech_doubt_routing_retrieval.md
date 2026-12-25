# Answering student doubts faster
Source: ml_industry_case_studies/edtech/56_edtech_doubt_routing_retrieval.md

## In 30 seconds
Students send photos of questions and wait for a teacher. Many of those questions were answered before. The system reads the photo, searches the old answers, and reuses one only if it solves exactly this question. Otherwise it sends the doubt to the best available teacher.

## The business problem
The company is PadhaiPal, which is made up. It gets about 45 lakh doubts a month. Its 1,800 part time teachers can handle about 32.4 lakh. About 28 percent wait over two hours or go unanswered. Hiring to close the gap would cost about 25 crore rupees a year.

## The data
These are teaching numbers. No data set comes with the case.
The imagined data includes a bank of about 1.2 crore solved doubts, question photos, teacher skills and availability, and feedback. About 70 percent of doubts are photos.

## How we solved it
1. Read the photo into text. If the reading is unsure, ask for a retake or send it to a teacher.
2. Search the bank using both keywords and meaning.
3. Check the top 20 with a second model that reads the two questions together.
4. Compare numbers and units. If they differ, do not reuse the final answer.
5. Let a large language model draft answers, and show one directly only after it passes a checker.
6. Route the rest by teacher skill, speed and current load.
7. Test with hard look alike pairs, and only with bank answers that existed at the time.
8. Run it silently first, then a random test by student.

## What we found
These are targets and assumptions, not measured results.
The aim is to answer about 35 percent of doubts automatically, at 97 percent precision or better. That is about 15.75 lakh a month. Teachers would then be about 90 percent busy. Net saving is about 21 crore rupees a year. Exam peaks of two to three times volume would still overload teachers, so on call staff and a surge plan are needed.

## What the business should do
Use a strict gate for reuse, and keep an ask a teacher button on every automatic answer. Audit answers weekly. Cap teacher load. Expire answers that no longer fit the syllabus. Limit how long photos are kept.

## Limits
Reading handwritten maths is the biggest source of error. Ratings are few and unreliable. New chapters have no stored answers. Ten percent spare capacity is small.

## Likely questions
Q: Why is a high similarity score not enough?
A: Find the area and find the perimeter look almost the same to a text model. Changed numbers also need a different answer.

Q: Why not use a chatbot for everything?
A: It can sound confident and be wrong on maths. It drafts, and a checker or a teacher confirms.

Q: Why not keyword search only?
A: It misses rephrasing and photo noise. We combine it with meaning based search.

Q: Why not rerank the whole bank with the better model?
A: It is too slow. A fast search picks 20 and the careful model checks those.

Q: What if the answer is wrong?
A: A repeat question goes straight to a teacher at top priority. It also becomes a training example.

Q: Why measure precision and not only coverage?
A: A wrong answer damages learning and trust. Coverage matters only after safety.

Q: Why randomise students and not doubts?
A: One student would see both systems and the comparison would blur.

Q: Why not send everything to the best teacher?
A: They would burn out, and new teachers would never build a record. So there are load caps.

## Words explained
OCR: software that reads text from an image.
Embedding: a list of numbers that captures meaning.
Cross encoder: a model that reads two texts together to judge a match.
Recall at 20: how often the right answer is among the first 20 found.
SLA: the promised response time.
