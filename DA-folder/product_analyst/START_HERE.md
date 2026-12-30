# Product analyst: start here

Three projects and five case studies that teach the work of a product analyst from end to end. This page says what each one teaches, in which order to go, what is finished, and what to put on a resume.

## 1. What a product analyst does

A product team changes an app every week. The product analyst tells them **what people do** in the app, **why** a number moved, **which idea** is worth building, and **whether it worked**. A data analyst often reports on the business. A product analyst works on the product, with events, funnels, retention and tests.

## 2. The skills that job ads ask for, and where you learn them

I read 12 ads for product analysts in India on 30 December 2026: five in Hyderabad (HealthEdge, Techdome, Thinkwise, MediaMint, Vistex) and seven elsewhere (Fam, Apna, Zepto, A1Apps, Parsed Labs and two at Paytm). Four were already closed, and most give no date, so read them as a guide to skills and not as open jobs. Several ask for more than 1.5 years of experience.

| Skill | Ads (of 12) | Learn it in | Practise it in |
|---|---|---|---|
| SQL on event data | 11 | Project 1, 2, 3 | Case 2, 3 |
| Choosing and defining metrics | 11 | Case 1 | Project 1, 2, 3 |
| A/B testing | 10 | Project 3 | Case 1, test plans in Project 1 and 2 |
| Dashboards | 10 | Project 1 (Power BI) | Project 2 (boards in Mixpanel) |
| Python | 8 | Project 2, 3 | Case 4 |
| Mixpanel, Amplitude or GA4 | 8 | Project 2 (your own account) | Project 1, the GA4 extra |
| Telling others what you found | 8 | Notes in `docs` of each project | "Say it in an interview" in each case |
| Funnels | 7 | Project 1 | Case 2, 3 |
| Cohorts and retention | 5 | Project 2 | Mixpanel part of Project 2 |
| Cloud warehouse (BigQuery, Snowflake) | 5 | Project 1, the BigQuery extra (your own account) | |
| Event tracking and data quality | 4 | Case 3 | Tracking plan in Project 1 |
| Deciding what to build next | 4 | Case 5 | Size of the prize in Project 1 |
| User stories, backlog, Jira | 3, all in Hyderabad | Case 5 | |
| Finding out why a number fell | 2 | Case 2 | Project 1 |
| Money per customer (LTV, CAC) | 2 | Case 5 | |
| Market and competitor research | 2 | Case 5 | |
| Cause without a test | 1 | Case 4 | |
| Excel | 1 | Cohort workbook in Project 2 | Case 2, 4 |

**Not covered here:** dbt (3 ads, as a plus) and Looker or Tableau. If one ad asks for them, the ideas from Power BI and the SQL layers in Project 1 carry over. Learn them after the first interviews.

## 3. The order

About 35 hours in all. One hour a day is about five weeks.

| Step | Do this | Hours |
|---|---|---|
| 1 | Case 1, Did the new feature work? It gives you the words for everything else | 1 |
| 2 | Project 1, Shop funnel. Run it, read every SQL file, open the Power BI page | 8 |
| 3 | Case 2, Orders fell | 1.5 |
| 4 | Case 3, The sign-up funnel nobody trusts | 2 |
| 5 | Project 2, Learning site retention, with the Excel file | 6 |
| 6 | The Mixpanel or Amplitude part of Project 2 | 3 |
| 7 | Project 3, Search experiment | 6 |
| 8 | Case 4, Launched without a test | 1.5 |
| 9 | Case 5, What should we build next? | 2 |
| 10 | Your own change in each project (section 5), then the resume | 4 |

For each project: read the README, run it, then read `FULL_PROJECT_EXPLAINED.md` with the code beside it. At the end, close everything and tell the story aloud in one minute.

## 4. What is finished, and what is left for you

| Part | State |
|---|---|
| All SQL and Python in the three projects | Run on the real data |
| Excel cohort workbook | Recalculated in LibreOffice, all 83 formulas match. Not opened in Excel itself |
| Case studies | The worked answers of cases 2, 3 and 4 were run |
| Power BI dashboard in Project 1 | The file loads in Microsoft's model library. **Not opened in Power BI yet: yours to do** |
| Mixpanel or Amplitude | Events and sender are ready and tested against a stand-in. **The account and the reports are yours to do** |
| BigQuery extra | The logic was checked on a small table. **Running it is yours to do** |

## 5. Make it yours

Interviewers ask "what did you do yourself?". Do one of these in each project, and write two sentences about it in the README.

- **Project 1:** pick another product type, for example printers, and write its story. Or change the first product rule: put a visit into the group of the product it **bought**.
- **Project 2:** find out whether the forum or the quiz in week 1 goes together with staying. Start from `raw_visits`, which has the kind of page.
- **Project 3:** test another metric in `02_practice_tests.py`, for example "searches with no result".

## 6. For the resume

Use this only after you have run a project, opened its files and can explain it without notes. Keep the words "personal projects". Use the two or three that fit the ad.

> **PERSONAL PROJECTS**
>
> **Shop funnel and growth analysis** | SQL, Python, Power BI
> - Turned 885,000 click events into a visit-level funnel in SQL and showed that a 109% rise in revenue came from one product type, while all others fell 12%.
> - Split the change into mix and rate, sized the cart leak at about $100,000 in two months, and wrote a tracking plan and an A/B test plan.
>
> **Learner retention analysis** | SQL, Python, Excel, Mixpanel
> - Built cohort retention on 10.7 million rows. Showed that a sharp December drop was a holiday (91% came back) and that half of a yearly fall came from one new course.
> - Found that learners not seen in the first 3 days are 38% of all, but 57% of those lost by week 8, and designed a test for a day 3 message.
>
> **Search experiment review** | Python, SQL, statistics
> - Rejected an A/B test with an apparent 50 point win after finding that one group's log had no single-event sessions.
> - Showed with 2,000 simulated tests that checking results daily raises false alarms from 5% to 17%.

Write "Mixpanel" (or "Amplitude") and "Power BI" only after you have done those steps yourself.

**Skills line:** SQL (CTEs, window functions, event data), funnels, cohorts and retention, A/B testing (sample size, split checks), Python (pandas), Power BI, Excel, Mixpanel.

## 7. If they ask how you built it

Say it in one line: "I built it as a personal project with the help of an AI assistant. I ran every step, checked the numbers and changed this part myself." Then show the part you changed. Never present the case study companies as real.

## 8. The questions that come up most

| They ask | Where the answer is |
|---|---|
| "Tell me about a project" | Section 9 of the full explanation in Projects 1 and 2, section 8 in Project 3 |
| "Orders fell 10%. What do you do?" | Case 2, the six steps |
| "How would you measure success of feature X?" | Case 1, the five steps |
| "What is a p-value? How big must a test be?" | Project 3, sections 3 and 8 |
| "How do you define retention?" | Project 2, section 9 |
| "We cannot run a test. What now?" | Case 4 |
| "Which of these ideas would you build?" | Case 5 |

For more questions, the `case_studies` repository on GitHub has Q&A books in `Interview_DA/Book07_Guesstimates_Cases`: Part 4 (metrics), Part 5 (why a number fell) and Part 7 (product analytics).
