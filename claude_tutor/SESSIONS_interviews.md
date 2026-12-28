# Interview sessions, round 1

**Goal: job ready.** You can answer a question that interviewers really ask, in your own words, in one to two minutes, with an example, without help, and you can handle one or two follow-ups.

**You are job ready for a first job when** all 131 must-do questions are marked confident, and the mock round at the end of the group goes well.

**Order: every must-do question comes first, topic by topic:** statistics (5 sessions), A/B tests (4 sessions), machine learning (11 sessions), about you (3 sessions), Generative AI (6 sessions), models in production (2 sessions), then system design (2 sessions), and a mock round. Only then come the good-to-know questions, in the same order of topics, and then the rest in round 2. Each session has questions of its own.

A question ranks high when the books mark it as asked often, when many data science jobs need the topic, and when it is likely to come up about your own projects. A basic idea comes before what depends on it. Questions that ask nearly the same thing are joined to one main question, and the tutor uses them as follow-ups.

| Group | Main questions | With the joined ones | Sessions |
| --- | --- | --- | --- |
| **Must do** | 131 | 223 | 1 to 34, the last one a mock round, until Tue 17 Aug 2027 |
| **Good to know** | 64 | 64 | 35 to 52, with 2 mock rounds, until Tue 21 Dec 2027 |
| **Later** | 768 | 783 | 224 sessions in `SESSIONS_interviews_round2.md` |

**One session of 45 minutes each Tuesday, 4 main questions:** you answer first, then you hear the explanation with an example, say what you understood, say the answer again, and take a follow-up. Weak questions from earlier sessions come back at the start. With more classes a week, the list goes on in the same order and ends earlier.

**Not in the must-do set:** SQL, coding and DSA questions. They need a keyboard, so practise them apart from these talks.

| Book | Must do | Good to know | Later | Three-star questions |
| --- | --- | --- | --- | --- |
| 1. Data science and ML | 137 | 31 | 62 | 230 |
| 2. Generative AI | 37 | 12 | 122 | 171 |
| 3. SQL | 0 | 0 | 148 | 148 |
| 4. MLOps | 10 | 8 | 148 | 166 |
| 5. DSA | 0 | 0 | 153 | 153 |
| 6. Scenarios | 19 | 5 | 128 | 152 |
| 9. Soft skills, Parts 1 to 3 | 20 | 8 | 22 | 50 |
| **Total** | 223 | 64 | 783 | 1070 |

Not included: the two-star and one-star questions, Books 7 and 8 and Book 9 Parts 4 and 5, which are guides without numbered questions, and the data analyst books in `Interview_DA`.

Days: Tue

## How this list is used

This is the plan, and it holds nothing about the learner. The learner's own copy, with the sessions done, history, doubts and marks, is in a private notes repository. When a session isn't finished, the tutor adds a new one there, such as 5b, and every later session moves on by one class day. The other numbers stay the same.

## Sessions

| Session | Date | Topic | Teach from | What it covers | Private notes file | Why it matters |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Tue 29 Dec 2026 | Statistics 1 of 5: distributions and samples | `interviews/Book1_DS_ML/Book1_DS_ML_Part13.md` | Q14; Q18; Q5 (with Q10); Q20 | `interviews/notes/Book1_DS_ML_Part13.md` | **Must do.** Common in technical rounds |
| 2 | Tue 5 Jan 2027 | Statistics 2 of 5: probability and correlation | `interviews/Book1_DS_ML/Book1_DS_ML_Part14.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part13.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part01.md` | Q1; Q8; Q6; Book 1 Part 13 Q17 (with Book 1 Part 1 Q15) | `interviews/notes/Book1_DS_ML_Part14.md` | **Must do.** Common in technical rounds |
| 3 | Tue 12 Jan 2027 | Statistics 3 of 5: p-values, errors, power and intervals | `interviews/Book1_DS_ML/Book1_DS_ML_Part13.md`, `interviews/Book9_SoftSkills/Book9_SoftSkills_Part02.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part10.md` | Q1 (with Book 9 Part 2 Q8); Q2 (with Q6); Q3; Book 1 Part 10 Q8 (with Q9) | `interviews/notes/Book1_DS_ML_Part13.md` | **Must do.** Common in technical rounds |
| 4 | Tue 19 Jan 2027 | Statistics 4 of 5: which test to use | `interviews/Book1_DS_ML/Book1_DS_ML_Part13.md` | Q11; Q13; Q7; Q19 | `interviews/notes/Book1_DS_ML_Part13.md` | **Must do.** Common in technical rounds |
| 5 | Tue 26 Jan 2027 | Statistics 5 of 5: estimates | `interviews/Book1_DS_ML/Book1_DS_ML_Part13.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part14.md` | Q12; Q15; Q16; Book 1 Part 14 Q13 | `interviews/notes/Book1_DS_ML_Part13.md` | **Must do.** Common in technical rounds |
| 6 | Tue 2 Feb 2027 | A/B tests 1 of 4: planning a test | `interviews/Book1_DS_ML/Book1_DS_ML_Part10.md` | Q19; Q1; Q3; Q12 | `interviews/notes/Book1_DS_ML_Part10.md` | **Must do.** Design one and read one, a standard round |
| 7 | Tue 9 Feb 2027 | A/B tests 2 of 4: size, length and checks | `interviews/Book1_DS_ML/Book1_DS_ML_Part10.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part13.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part04.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part14.md` | Q7 (with Book 1 Part 13 Q4, Book 6 Part 4 Q6); Q6 (with Book 6 Part 4 Q1); Q5 (with Book 1 Part 14 Q2, Book 6 Part 4 Q2); Q16 (with Book 6 Part 4 Q8) | `interviews/notes/Book1_DS_ML_Part10.md` | **Must do.** Design one and read one, a standard round |
| 8 | Tue 16 Feb 2027 | A/B tests 3 of 4: reading the result | `interviews/Book1_DS_ML/Book1_DS_ML_Part10.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part04.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part13.md` | Q4 (with Book 6 Part 4 Q4); Q9 (with Book 1 Part 13 Q8, Book 6 Part 4 Q3); Q10 (with Book 6 Part 4 Q5); Q18 (with Book 6 Part 4 Q18) | `interviews/notes/Book1_DS_ML_Part10.md` | **Must do.** Design one and read one, a standard round |
| 9 | Tue 23 Feb 2027 | A/B tests 4 of 4: cause and effect, and telling others | `interviews/Book1_DS_ML/Book1_DS_ML_Part10.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part01.md`, `interviews/Book9_SoftSkills/Book9_SoftSkills_Part02.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part04.md` | Q2 (with Book 6 Part 1 Q1); Q14 (with Q20, Book 9 Part 2 Q14); Q13 (with Book 6 Part 4 Q16); Book 9 Part 2 Q4 | `interviews/notes/Book1_DS_ML_Part10.md` | **Must do.** Design one and read one, a standard round |
| 10 | Tue 2 Mar 2027 | Machine learning 1 of 11: learning from data | `interviews/Book1_DS_ML/Book1_DS_ML_Part01.md` | Q14; Q1 (with Q3); Q6 (with Q5, Q10); Q2 (with Q9) | `interviews/notes/Book1_DS_ML_Part01.md` | **Must do.** The base of nearly every technical round |
| 11 | Tue 9 Mar 2027 | Machine learning 2 of 11: linear regression | `interviews/Book1_DS_ML/Book1_DS_ML_Part02.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part14.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part01.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part08.md` | Q6 (with Q7, Book 1 Part 14 Q4); Book 1 Part 1 Q11 (with Book 1 Part 8 Q18); Q2 (with Q1, Q10); Q12 (with Q13) | `interviews/notes/Book1_DS_ML_Part02.md` | **Must do.** The base of nearly every technical round |
| 12 | Tue 16 Mar 2027 | Machine learning 3 of 11: logistic regression and features | `interviews/Book1_DS_ML/Book1_DS_ML_Part02.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part03.md` | Q4 (with Q3); Q5 (with Book 1 Part 3 Q10); Q8; Q11 | `interviews/notes/Book1_DS_ML_Part02.md` | **Must do.** The base of nearly every technical round |
| 13 | Tue 23 Mar 2027 | Machine learning 4 of 11: judging a classifier | `interviews/Book1_DS_ML/Book1_DS_ML_Part03.md`, `interviews/Book9_SoftSkills/Book9_SoftSkills_Part02.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part03.md` | Q1 (with Q13); Q2 (with Q8, Book 9 Part 2 Q1); Q3 (with Q4, Book 6 Part 3 Q5); Q6 | `interviews/notes/Book1_DS_ML_Part03.md` | **Must do.** The base of nearly every technical round |
| 14 | Tue 30 Mar 2027 | Machine learning 5 of 11: rare events, and probabilities you can trust | `interviews/Book1_DS_ML/Book1_DS_ML_Part03.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part04.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part03.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part02.md` | Q5 (with Q12, Book 1 Part 4 Q15); Q9 (with Book 6 Part 3 Q2); Q11 (with Book 6 Part 3 Q1); Q7 (with Book 6 Part 2 Q11) | `interviews/notes/Book1_DS_ML_Part03.md` | **Must do.** The base of nearly every technical round |
| 15 | Tue 6 Apr 2027 | Machine learning 6 of 11: decision trees and random forests | `interviews/Book1_DS_ML/Book1_DS_ML_Part04.md` | Q6; Q14; Q1 (with Q4); Q7 | `interviews/notes/Book1_DS_ML_Part04.md` | **Must do.** The base of nearly every technical round |
| 16 | Tue 13 Apr 2027 | Machine learning 7 of 11: boosting, and explaining a model | `interviews/Book1_DS_ML/Book1_DS_ML_Part04.md` | Q3 (with Q9); Q2 (with Q5, Q12); Q8; Q13 (with Q11) | `interviews/notes/Book1_DS_ML_Part04.md` | **Must do.** The base of nearly every technical round |
| 17 | Tue 20 Apr 2027 | Machine learning 8 of 11: clusters, PCA and anomalies | `interviews/Book1_DS_ML/Book1_DS_ML_Part05.md` | Q2 (with Q3); Q4 (with Q9); Q1 (with Q7); Q10 (with Q6) | `interviews/notes/Book1_DS_ML_Part05.md` | **Must do.** The base of nearly every technical round |
| 18 | Tue 27 Apr 2027 | Machine learning 9 of 11: time series | `interviews/Book1_DS_ML/Book1_DS_ML_Part06.md` | Q1 (with Q5); Q3; Q4; Q7 (with Q8) | `interviews/notes/Book1_DS_ML_Part06.md` | **Must do.** The base of nearly every technical round |
| 19 | Tue 4 May 2027 | Machine learning 10 of 11: recommendations | `interviews/Book1_DS_ML/Book1_DS_ML_Part07.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part11.md` | Q6 (with Q14); Q7 (with Book 1 Part 11 Q18); Q1; Q2 | `interviews/notes/Book1_DS_ML_Part07.md` | **Must do.** The base of nearly every technical round |
| 20 | Tue 11 May 2027 | Machine learning 11 of 11: neural networks | `interviews/Book1_DS_ML/Book1_DS_ML_Part08.md` | Q11; Q2 (with Q6); Q5 (with Q12); Q4 (with Q13) | `interviews/notes/Book1_DS_ML_Part08.md` | **Must do.** The base of nearly every technical round |
| 21 | Tue 18 May 2027 | About you 1 of 3: your story and your reasons | `interviews/Book9_SoftSkills/Book9_SoftSkills_Part01.md`, `interviews/Book9_SoftSkills/Book9_SoftSkills_Part03.md` | Q1; Q2; Q11 (with Book 9 Part 3 Q4); Q12 (with Book 9 Part 3 Q2) | `interviews/notes/Book9_SoftSkills_Part01.md` | **Must do.** Opens almost every interview, and project talk is its longest part |
| 22 | Tue 25 May 2027 | About you 2 of 3: your project and your mistakes | `interviews/Book9_SoftSkills/Book9_SoftSkills_Part01.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part02.md` | Q3 (with Book 1 Part 2 Q9); Q5; Q9; Q4 | `interviews/notes/Book9_SoftSkills_Part01.md` | **Must do.** Opens almost every interview, and project talk is its longest part |
| 23 | Tue 1 Jun 2027 | About you 3 of 3: working with people | `interviews/Book9_SoftSkills/Book9_SoftSkills_Part01.md`, `interviews/Book9_SoftSkills/Book9_SoftSkills_Part03.md`, `interviews/Book9_SoftSkills/Book9_SoftSkills_Part02.md` | Q6 (with Book 9 Part 3 Q5); Q7; Q8 (with Book 9 Part 2 Q6); Book 9 Part 2 Q2 | `interviews/notes/Book9_SoftSkills_Part01.md` | **Must do.** Opens almost every interview, and project talk is its longest part |
| 24 | Tue 8 Jun 2027 | Generative AI 1 of 6: how a language model works | `interviews/Book1_DS_ML/Book1_DS_ML_Part09.md`, `interviews/Book2_GenAI/Book2_GenAI_Part01.md`, `interviews/Book2_GenAI/Book2_GenAI_Part02.md` | Q1 (with Book 2 Part 1 Q1); Book 2 Part 2 Q2; Book 2 Part 2 Q1 (with Book 2 Part 2 Q4); Q9 | `interviews/notes/Book1_DS_ML_Part09.md` | **Must do.** Asked in most generative AI roles, and about any RAG or agent project |
| 25 | Tue 15 Jun 2027 | Generative AI 2 of 6: prompts and tools | `interviews/Book2_GenAI/Book2_GenAI_Part03.md` | Q14 (with Q13); Q1 (with Q11); Q2; Q9 | `interviews/notes/Book2_GenAI_Part03.md` | **Must do.** Asked in most generative AI roles, and about any RAG or agent project |
| 26 | Tue 22 Jun 2027 | Generative AI 3 of 6: RAG, the basics | `interviews/Book2_GenAI/Book2_GenAI_Part06.md` | Q1 (with Q2); Q9 (with Q15); Q3 (with Q4); Q7 | `interviews/notes/Book2_GenAI_Part06.md` | **Must do.** Asked in most generative AI roles, and about any RAG or agent project |
| 27 | Tue 29 Jun 2027 | Generative AI 4 of 6: RAG in real use | `interviews/Book2_GenAI/Book2_GenAI_Part06.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part07.md`, `interviews/Book2_GenAI/Book2_GenAI_Part07.md`, `interviews/Book2_GenAI/Book2_GenAI_Part04.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part09.md` | Q5 (with Book 6 Part 7 Q1); Book 2 Part 7 Q1 (with Book 2 Part 7 Q2, Book 2 Part 7 Q3); Q12; Q11 (with Book 2 Part 4 Q1, Book 1 Part 9 Q2, Book 6 Part 7 Q10) | `interviews/notes/Book2_GenAI_Part06.md` | **Must do.** Asked in most generative AI roles, and about any RAG or agent project |
| 28 | Tue 6 Jul 2027 | Generative AI 5 of 6: testing an application | `interviews/Book2_GenAI/Book2_GenAI_Part09.md`, `interviews/Book2_GenAI/Book2_GenAI_Part06.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part07.md` | Q1 (with Q8); Book 2 Part 6 Q6 (with Q7); Q9 (with Book 6 Part 7 Q4); Q5 (with Q4) | `interviews/notes/Book2_GenAI_Part09.md` | **Must do.** Asked in most generative AI roles, and about any RAG or agent project |
| 29 | Tue 13 Jul 2027 | Generative AI 6 of 6: agents and safety | `interviews/Book2_GenAI/Book2_GenAI_Part08.md`, `interviews/Book2_GenAI/Book2_GenAI_Part11.md`, `interviews/Book2_GenAI/Book2_GenAI_Part03.md` | Q1 (with Q2); Q3; Q6; Book 2 Part 11 Q1 (with Book 2 Part 3 Q12) | `interviews/notes/Book2_GenAI_Part08.md` | **Must do.** Asked in most generative AI roles, and about any RAG or agent project |
| 30 | Tue 20 Jul 2027 | Models in production 1 of 2: serving a model | `interviews/Book4_MLOps/Book4_MLOps_Part06.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part11.md` | Q1 (with Q12); Q9 (with Book 1 Part 11 Q13); Q3; Q5 | `interviews/notes/Book4_MLOps_Part06.md` | **Must do.** Most jobs want proof you can run a model |
| 31 | Tue 27 Jul 2027 | Models in production 2 of 2: watching a model | `interviews/Book1_DS_ML/Book1_DS_ML_Part01.md`, `interviews/Book4_MLOps/Book4_MLOps_Part08.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part02.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part11.md` | Q8 (with Book 4 Part 8 Q8, Book 6 Part 2 Q2, Book 1 Part 11 Q10); Book 4 Part 8 Q1 (with Book 6 Part 2 Q1); Book 4 Part 8 Q2 (with Book 4 Part 8 Q3, Book 1 Part 11 Q11); Book 4 Part 8 Q6 | `interviews/notes/Book1_DS_ML_Part01.md` | **Must do.** Most jobs want proof you can run a model |
| 32 | Tue 3 Aug 2027 | System design 1 of 2: from a business problem to a system | `interviews/Book1_DS_ML/Book1_DS_ML_Part11.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part01.md` | Q1 (with Book 1 Part 1 Q4); Q5; Q9; Q8 | `interviews/notes/Book1_DS_ML_Part11.md` | **Must do.** A round of its own for experienced people |
| 33 | Tue 10 Aug 2027 | System design 2 of 2: three designs from start to finish | `interviews/Book1_DS_ML/Book1_DS_ML_Part11.md`, `interviews/Book1_DS_ML/Book1_DS_ML_Part06.md` | Q2; Q3; Book 1 Part 6 Q2 (with Q19) | `interviews/notes/Book1_DS_ML_Part11.md` | **Must do.** A round of its own for experienced people |
| 34 | Tue 17 Aug 2027 | Mock round | questions marked in earlier sessions | 5 questions from earlier sessions, weak ones first, no help | none | **Must do.** Practice under pressure |
| 35 | Tue 24 Aug 2027 | Statistics, deep dive two (Book 1 Part 14) | `interviews/Book1_DS_ML/Book1_DS_ML_Part14.md` | Q3, Q5, Q7, Q9 | `interviews/notes/Book1_DS_ML_Part14.md` | **Good to know.** Machine learning and statistics rounds |
| 36 | Tue 31 Aug 2027 | A/B tests (Book 1 Part 10) | `interviews/Book1_DS_ML/Book1_DS_ML_Part10.md`, `interviews/Book6_Scenarios/Book6_Scenarios_Part04.md` | Q11, Q15, Q17, Book 6 Part 4 Q7 | `interviews/notes/Book1_DS_ML_Part10.md` | **Good to know.** Machine learning and statistics rounds |
| 37 | Tue 7 Sep 2027 | Clustering and anomalies (Book 1 Part 5) | `interviews/Book1_DS_ML/Book1_DS_ML_Part05.md` | Q5, Q8, Q11, Q12 | `interviews/notes/Book1_DS_ML_Part05.md` | **Good to know.** Machine learning and statistics rounds |
| 38 | Tue 14 Sep 2027 | Time series and forecasting (Book 1 Part 6) | `interviews/Book1_DS_ML/Book1_DS_ML_Part06.md` | Q6, Q9, Q10, Q11 | `interviews/notes/Book1_DS_ML_Part06.md` | **Good to know.** Machine learning and statistics rounds |
| 39 | Tue 21 Sep 2027 | Recommendations and ranking (Book 1 Part 7) | `interviews/Book1_DS_ML/Book1_DS_ML_Part07.md` | Q3, Q4, Q5, Q8 | `interviews/notes/Book1_DS_ML_Part07.md` | **Good to know.** Machine learning and statistics rounds |
| 40 | Tue 28 Sep 2027 | Deep learning (Book 1 Part 8) | `interviews/Book1_DS_ML/Book1_DS_ML_Part08.md` | Q1, Q3, Q7, Q8 | `interviews/notes/Book1_DS_ML_Part08.md` | **Good to know.** Machine learning and statistics rounds |
| 41 | Tue 5 Oct 2027 | Text and images (Book 1 Part 9) | `interviews/Book1_DS_ML/Book1_DS_ML_Part09.md` | Q3, Q4, Q5, Q6 | `interviews/notes/Book1_DS_ML_Part09.md` | **Good to know.** Machine learning and statistics rounds |
| 42 | Tue 12 Oct 2027 | Mock round | questions marked in earlier sessions | 5 questions from earlier sessions, weak ones first, no help | none | **Good to know.** Practice under pressure |
| 43 | Tue 19 Oct 2027 | Soft skills, part 1 (Book 9 Part 1) | `interviews/Book9_SoftSkills/Book9_SoftSkills_Part01.md` | Q10, Q13, Q14, Q15 | `interviews/notes/Book9_SoftSkills_Part01.md` | **Good to know.** Hiring manager and HR rounds |
| 44 | Tue 26 Oct 2027 | Soft skills, part 2 (Book 9 Part 2) | `interviews/Book9_SoftSkills/Book9_SoftSkills_Part02.md` | Q3, Q5, Q7, Q9 | `interviews/notes/Book9_SoftSkills_Part02.md` | **Good to know.** Hiring manager and HR rounds |
| 45 | Tue 2 Nov 2027 | Advanced RAG (Book 2 Part 7) | `interviews/Book2_GenAI/Book2_GenAI_Part07.md` | Q4, Q5, Q6, Q7 | `interviews/notes/Book2_GenAI_Part07.md` | **Good to know.** Generative AI rounds |
| 46 | Tue 9 Nov 2027 | Agents (Book 2 Part 8) | `interviews/Book2_GenAI/Book2_GenAI_Part08.md` | Q4, Q5, Q7, Q8 | `interviews/notes/Book2_GenAI_Part08.md` | **Good to know.** Generative AI rounds |
| 47 | Tue 16 Nov 2027 | LLM evaluation (Book 2 Part 9) | `interviews/Book2_GenAI/Book2_GenAI_Part09.md` | Q2, Q3, Q6, Q10 | `interviews/notes/Book2_GenAI_Part09.md` | **Good to know.** Generative AI rounds |
| 48 | Tue 23 Nov 2027 | Monitoring (Book 4 Part 8) | `interviews/Book4_MLOps/Book4_MLOps_Part08.md` | Q4, Q5, Q7, Q9 | `interviews/notes/Book4_MLOps_Part08.md` | **Good to know.** Running models in production |
| 49 | Tue 30 Nov 2027 | Serving models (Book 4 Part 6) | `interviews/Book4_MLOps/Book4_MLOps_Part06.md` | Q2, Q4, Q6, Q7 | `interviews/notes/Book4_MLOps_Part06.md` | **Good to know.** Running models in production |
| 50 | Tue 7 Dec 2027 | ML system design (Book 1 Part 11) | `interviews/Book1_DS_ML/Book1_DS_ML_Part11.md` | Q4, Q6, Q7, Q12 | `interviews/notes/Book1_DS_ML_Part11.md` | **Good to know.** Machine learning and statistics rounds |
| 51 | Tue 14 Dec 2027 | Model got worse in production (Book 6 Part 2) | `interviews/Book6_Scenarios/Book6_Scenarios_Part02.md` | Q3, Q4, Q5, Q6 | `interviews/notes/Book6_Scenarios_Part02.md` | **Good to know.** Scenario rounds |
| 52 | Tue 21 Dec 2027 | Mock round | questions marked in earlier sessions | 5 questions from earlier sessions, weak ones first, no help | none | **Good to know.** Practice under pressure |

## The must-do questions, session by session

The main questions only. The full text, the answer and the follow-ups are in the file named in the table.

**1. Statistics 1 of 5: distributions and samples**

- Describe the normal distribution: properties, the 68-95-99.7 rule, z-scores and standardisation
- Binomial vs Poisson: when does each apply, and when does Poisson approximate binomial?
- State the Central Limit Theorem
- What is sampling bias?

**2. Statistics 2 of 5: probability and correlation**

- A disease affects 1% of people and a test is 99% sensitive and 95% specific: how likely are you to be ill after a positive test?
- You toss a fair coin twice: how likely are two heads, and how many tosses until the first head?
- Design a spam filter from first principles with Bayes theorem
- What is the difference between covariance and correlation?

**3. Statistics 3 of 5: p-values, errors, power and intervals**

- Explain a p-value in plain words
- Explain Type I and Type II errors
- How do you correctly interpret a 95% confidence interval?
- Statistical vs practical significance: how do you read the confidence interval of the lift and make a ship / no-ship call?

**4. Statistics 4 of 5: which test to use**

- T-test vs z-test: when do you use which?
- Explain the chi-squared test
- Conversion went from 10.0% to 10.4% with 50,000 users per arm: run the test and interpret it
- Parametric vs non-parametric tests: when would you use Mann-Whitney U instead of a t-test?

**5. Statistics 5 of 5: estimates**

- What is the bootstrap?
- What makes an estimator good?
- Explain maximum likelihood estimation
- Frequentist vs Bayesian: a 95% confidence interval vs a 95% credible interval, in plain words

**6. A/B tests 1 of 4: planning a test**

- What is an A/B test and when should you NOT run one?
- Walk me through how you would design an A/B test end to end
- How do you choose the primary metric, guardrail metrics and secondary metrics for an experiment?
- What is the randomization unit?

**7. A/B tests 2 of 4: size, length and checks**

- How do you decide how long to run an experiment and how many users you need?
- What is a Sample Ratio Mismatch?
- A test shows a lift and the product manager wants to stop after 3 days: what is wrong with that?
- What is the novelty effect and the primacy effect?

**8. A/B tests 3 of 4: reading the result**

- What do you do when the A/B test result is statistically insignificant?
- You track 20 metrics in one test and one is significant at p = 0.04: what do you say?
- The primary metric is up but revenue is down or flat: how do you decide?
- What is Simpson's paradox?

**9. A/B tests 4 of 4: cause and effect, and telling others**

- A metric dropped after a launch: how do you find out why?
- Explain correlation vs causation
- You cannot randomize. What are your options for estimating the causal effect?
- An A/B test shows a lift with a confidence interval, and the product manager only wants to know whether to ship: what do you say?

**10. Machine learning 1 of 11: learning from data**

- Supervised vs unsupervised vs semi/self-supervised vs reinforcement learning: differences with one example each
- Explain the bias-variance tradeoff
- What is cross-validation?
- What is data leakage?

**11. Machine learning 2 of 11: linear regression**

- What are the assumptions of linear regression, and what happens to the model if each is violated?
- Explain gradient descent: batch vs stochastic vs mini-batch, learning rate, convergence, local minima
- L1 vs L2 regularization: how do they differ, and why does L1 give sparse weights while L2 only shrinks?
- Which regression error metric would you choose: MSE, RMSE, MAE, Huber, MAPE?

**12. Machine learning 3 of 11: logistic regression and features**

- What is logistic regression?
- Derive the logistic regression loss and its gradient
- How do you interpret the coefficients of a linear regression and of a logistic regression?
- How do you handle categorical variables for linear/logistic models?

**13. Machine learning 4 of 11: judging a classifier**

- Why is accuracy a misleading metric on imbalanced data?
- Define precision, recall, specificity and F1 from the confusion matrix
- ROC-AUC vs PR-AUC: when would you prefer each on an imbalanced problem, and why can ROC-AUC look deceptively good?
- How do you choose the classification threshold?

**14. Machine learning 5 of 11: rare events, and probabilities you can trust**

- How do you handle class imbalance?
- Where in the pipeline do you apply SMOTE or resampling?
- A fraud model with a 0.1% positive rate: design the evaluation from start to finish
- What is model calibration and why can a model with great AUC still be badly calibrated?

**15. Machine learning 6 of 11: decision trees and random forests**

- How does a decision tree choose where to split?
- How do you prevent overfitting in a decision tree?
- Bagging vs boosting: what is the difference and how does each affect bias and variance?
- What are the key hyperparameters of a Random Forest and how does each affect bias/variance?

**16. Machine learning 7 of 11: boosting, and explaining a model**

- Explain gradient boosting step by step
- What is the difference between Random Forest and XGBoost, and when would you pick each?
- How would you tune XGBoost hyperparameters?
- What is SHAP?

**17. Machine learning 8 of 11: clusters, PCA and anomalies**

- Explain the k-means algorithm
- What are the assumptions and failure modes of k-means?
- What is PCA, how does it work, and when would you use it?
- You have no labels and must detect anomalies: how do you do it?

**18. Machine learning 9 of 11: time series**

- Why is a random train/test split wrong for time series, and how should you split the data?
- How do you build lag and rolling-window features for a GBM forecaster without leaking future information?
- Which forecast metric would you choose and why?
- ARIMA vs Prophet vs GBM with lag features vs deep learning: how do you choose the model for a given problem?

**19. Machine learning 10 of 11: recommendations**

- Explain collaborative filtering
- What is the cold-start problem?
- Why do large recommenders use a two-stage pipeline?
- Define precision@k, recall@k, MRR, MAP and NDCG

**20. Machine learning 11 of 11: neural networks**

- Why do neural networks need non-linear activation functions?
- Explain backpropagation in simple terms
- What is overfitting in a neural network and which regularization techniques do you know?
- Your training loss is not decreasing: how do you debug it?

**21. About you 1 of 3: your story and your reasons**

- Tell me about yourself
- Tell me about a project you are proud of
- Why do you want this role and this team, and what about the work makes it a good fit for you?
- Why are you looking to leave your current role, or why did you leave your last one?

**22. About you 2 of 3: your project and your mistakes**

- Project deep-dive: walk me through one project end to end
- Tell me about a mistake you made in an analysis or model
- Tell me about a time a model, pipeline or analysis you owned failed or underperformed in production
- How do you use AI tools such as coding assistants or LLM chat in your work

**23. About you 3 of 3: working with people**

- Tell me about a time you disagreed with a stakeholder about what the data showed or what to do next, and how you handled it
- Tell me about a time you had a conflict with a teammate
- Tell me about a time you were given a vague or shifting problem
- A business owner asks how accurate your model is and how often it will be wrong: how do you answer?

**24. Generative AI 1 of 6: how a language model works**

- Explain self-attention and the transformer architecture
- Why do LLMs use subword tokenization instead of words or characters?
- Explain temperature, top-k and top-p sampling
- What is the difference between static and contextual embeddings?

**25. Generative AI 2 of 6: prompts and tools**

- What are zero-shot, one-shot and few-shot prompting?
- How do you get reliable JSON from an LLM?
- Explain function calling end to end
- How do you design prompts to reduce hallucinations?

**26. Generative AI 3 of 6: RAG, the basics**

- What problem does RAG solve that a standalone LLM cannot, and why is it preferred over frequent retraining?
- What is an embedding, why does dense retrieval work, and why must indexing and querying use the same embedding model?
- What is chunking, and why does chunk size matter for retrieval quality?
- What does a vector database do, and how do you choose one?

**27. Generative AI 4 of 6: RAG in real use**

- A RAG answer is wrong even though the right document exists: how do you debug it?
- Why does basic vector RAG fall short, and what does the standard advanced-RAG stack add?
- How do metadata filtering and access control work in RAG?
- RAG vs fine-tuning vs stuffing everything into a long context: how do you decide for a specific product?

**28. Generative AI 5 of 6: testing an application**

- How do you evaluate an LLM application end to end?
- How do you evaluate retrieval separately from generation?
- How do you detect hallucinations and measure groundedness, and what are the limits of each?
- What is LLM-as-a-judge?

**29. Generative AI 6 of 6: agents and safety**

- What is an AI agent?
- What is the Model Context Protocol?
- How does an agent loop terminate?
- What is prompt injection, direct and indirect, and why is it the top risk?

**30. Models in production 1 of 2: serving a model**

- How do you build a model prediction API with FastAPI?
- Batch, online or streaming inference: how do you choose?
- Latency, throughput and percentiles: what do p50, p95 and p99 tell you?
- Shadow, canary, A/B and blue-green: which rollout for a new model?

**31. Models in production 2 of 2: watching a model**

- Your model is great offline but poor in production: what are the causes?
- Why do ML models degrade after deployment?
- What exactly do you monitor for a model in production, and who owns each layer?
- Retraining triggers and policy: scheduled, data-volume, drift-triggered, performance-triggered and hybrid

**32. System design 1 of 2: from a business problem to a system**

- Walk me through your end-to-end framework for any ML system design question
- A product manager says 'reduce fraud': how do you turn that into a clear ML problem?
- Walk through how you would prevent data leakage when building training data for a time-dependent system
- How do you choose offline metrics and online metrics for an ML system, and what do you do when they disagree?

**33. System design 2 of 2: three designs from start to finish**

- Design a fraud detection system for UPI / card payments
- Design a recommendation system for an e-commerce home page at scale
- Design an end-to-end demand/sales forecasting solution: data, features, model, validation, deployment, monitoring
