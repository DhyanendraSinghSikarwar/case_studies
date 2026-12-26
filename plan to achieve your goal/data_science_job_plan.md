# Plan: senior data science and AI roles

Updated 26 December 2026.

Aim for senior level at a large product company, with funded AI startups as a second route. Getting ready takes about 570 to 735 hours. This plan uses 660: 44 weeks at 15 hours a week, from 4 January to 7 November 2027.

- [Which companies and levels to aim for](#which-companies-and-levels-to-aim-for)
- [Two routes](#two-routes)
- [Skills these jobs ask for](#skills-these-jobs-ask-for)
- [Your week](#your-week)
- [Plan at a glance](#plan-at-a-glance)
- [DSA, week by week](#dsa-week-by-week)
- [SQL and pandas](#sql-and-pandas)
- [Building](#building-four-projects-then-production-quality)
- [Interview rounds](#interview-rounds-weeks-23-to-44)
- [Checkpoints](#checkpoints)
- [How to apply](#how-to-apply)
- [The 24 postings](#the-24-postings)

## Which companies and levels to aim for

Being hired at senior level is possible at 5 to 6 years, but it is not the usual outcome. It is one step above where many people with 5 years land. This is a judgement, not a promise.

| Company | Level to ask for | Where |
| --- | --- | --- |
| Microsoft | Senior Data Scientist | Hyderabad, Bengaluru |
| Amazon | Data Scientist II (L5) or Applied Scientist II | Hyderabad, Bengaluru |
| Google | Senior Data Scientist (L5) | Hyderabad, Bengaluru |
| Uber | Senior engineer, machine learning | Hyderabad, Bengaluru |
| Flipkart | Senior Data Scientist | Bengaluru |
| Walmart | Staff Data Scientist | Bengaluru |

- **Level matters more than the company name.** Ask the recruiter which level you are being interviewed for, because "senior" means different things at different companies.
- **In Hyderabad now:** Microsoft posted a [Senior Data Scientist role asking 5+ years](https://nextraise.ai/jobs/senior-data-scientist-at-microsoft-1b018e7d949e) on 21 December. Amazon posted an [Applied Scientist II role asking 3+ years](https://gullyhire.in/job/amazon-applied-scientist-ii-international-seller-services-3f86e3) on 16 December, though it also asks for publications or patents.
- **Startups:** nearly all the matching ones are in Bengaluru or around Delhi.
- **Remote:** two postings were remote within India, and both ask for 6+ years. Few foreign remote roles accept people living in India.

## Two routes

| | Large product companies | Funded AI startups |
| --- | --- | --- |
| Why it fits you | Your machine learning depth counts, and several are in Hyderabad | They care more about shipped work than your title |
| What decides it | DSA, SQL, ML depth, experiments, system design | A live LLM or deep learning product you built |
| The catch | Several rounds, and you must get senior level | On-site work and less job security |
| Suggested effort | Main route | Second route, from week 23 |

## Skills these jobs ask for

This counts 24 postings: 18 on one recruiter's job board, and 6 at the large product companies above. Hours are estimates for this starting point: strong in machine learning, basic to medium in SQL, Python and pandas, new to DSA, and basic in AWS, deployment and generative AI.

| Skill | Postings (of 24) | What they want to see | Effort |
| --- | --- | --- | --- |
| Production ML: AWS, Docker, CI/CD, monitoring | 19 | Models you deployed, watched and fixed | 70–90 h |
| LLM applications, including RAG | 17 (RAG in 8) | A real app on messy data | 55–70 h |
| Python, SQL and pandas, live | Python 16, SQL 3 | Clean code while someone watches | 45–60 h |
| AI agents and tool calling | 10 | Multi-step tasks that recover from failure | 40–50 h |
| Deep learning and fine-tuning | 9 (fine-tuning in 7) | PyTorch, transformers, LoRA | 65–80 h |
| LLM evaluation | 9 | Test sets that prove a change helped | 25–35 h |
| Backend engineering: FastAPI, testing | 7 | Tested services, not notebooks | 40–50 h |
| ML and LLM system design | 6, and a common interview round | Trade-offs on speed, cost and scale | 35–45 h |
| Experiments and causal inference | 4 | Sound A/B test design | 20–30 h |
| DSA | 2, but reported in coding rounds at Microsoft, Amazon, Google, Walmart and Uber | Medium problems in 25 minutes | 125–150 h |
| ML coding from scratch | An interview round, not a posting line | K-means or logistic regression in NumPy | 25–35 h |
| Mock interviews and applying | Not in postings | Calm, clear explanations | 25–40 h |

- **What you already have:** machine learning is in 14 of 24, and it is your strongest card.
- **Deep learning matters more at the top.** The strongest match among the startup postings, a [Deep Learning Engineer role](https://jobs.weekday.works/alphakraft-deep-learning-engineer), is about training and fine-tuning models.
- **Skip for now:** Spark (3 postings), Kubernetes in depth, and Power BI or Tableau practice.

## Your week

| When | What | Hours |
| --- | --- | --- |
| Monday to Friday | Coding practice, about 85 minutes a day | 7 |
| Saturday | Building | 4.5 |
| Sunday | Building, then 30 minutes to review the week | 3.5 |

At 12 hours a week this takes about 55 weeks, and at 20 hours about 33.

## Plan at a glance

| Weeks | Dates in 2027 | Coding practice (7 h a week) | Building (8 h a week) |
| --- | --- | --- | --- |
| 1–6 | 4 Jan – 14 Feb | SQL 4 h, DSA 3 h | FastAPI, testing, Git |
| 7–12 | 15 Feb – 28 Mar | DSA 5 h, SQL 2 h | RAG |
| 13–14 | 29 Mar – 11 Apr | DSA 6 h, SQL 1 h | RAG |
| 15–22 | 12 Apr – 6 Jun | DSA 6 h, SQL 1 h | AWS, Docker, CI/CD, monitoring |
| 23–24 | 7 Jun – 20 Jun | DSA 4.5 h, ML coding 1.5 h, SQL 1 h | AWS, Docker, CI/CD, monitoring |
| 25–28 | 21 Jun – 18 Jul | DSA 4.5 h, ML coding 1.5 h, SQL 1 h | Agents |
| 29–30 | 19 Jul – 1 Aug | System design, statistics, mocks | Agents |
| 31–34 | 2 Aug – 29 Aug | System design, statistics, mocks | LLM evaluation |
| 35–43 | 30 Aug – 31 Oct | System design, statistics, mocks | Deep learning and fine-tuning |
| 44 | 1 Nov – 7 Nov | Mocks | Tidy up projects and CV |

## DSA, week by week

You don't need all of LeetCode. [Book 5](../interviews/Book5_DSA) marks 153 questions with three stars, each with a full answer, and that is enough. Read the question in the book, then code it on LeetCode so it is tested.

| Weeks | Topic | Book 5 | Starred | Start with |
| --- | --- | --- | --- | --- |
| 1–3 | Arrays and hashing | [Part 1](../interviews/Book5_DSA/Book5_DSA_Part01.md) | 14 | Two Sum, Group Anagrams, Top K Frequent Elements, Product of Array Except Self |
| 4–6 | Two pointers, sliding window | [Part 2](../interviews/Book5_DSA/Book5_DSA_Part02.md) | 15 | Longest Substring Without Repeating Characters, 3Sum, Container With Most Water |
| 7–8 | Strings | [Part 3](../interviews/Book5_DSA/Book5_DSA_Part03.md) | 10 | Longest Palindromic Substring, String to Integer |
| 9 | Stacks and queues | [Part 4](../interviews/Book5_DSA/Book5_DSA_Part04.md) | 8 | Valid Parentheses, Min Stack, Daily Temperatures |
| 10 | Binary search | [Part 5](../interviews/Book5_DSA/Book5_DSA_Part05.md) | 10 | Search in Rotated Sorted Array, Koko Eating Bananas |
| 11–12 | Linked lists | [Part 6](../interviews/Book5_DSA/Book5_DSA_Part06.md) | 11 | Reverse Linked List, Merge Two Sorted Lists, Linked List Cycle |
| 13–15 | Trees | [Part 7](../interviews/Book5_DSA/Book5_DSA_Part07.md) | 17 | Level Order Traversal, Validate BST, Lowest Common Ancestor |
| 16–17 | Heaps, intervals, greedy | [Part 8](../interviews/Book5_DSA/Book5_DSA_Part08.md) | 17 | Kth Largest Element, Merge Intervals, Meeting Rooms II |
| 18–19 | Graphs | [Part 9](../interviews/Book5_DSA/Book5_DSA_Part09.md) | 13 | Number of Islands, Course Schedule, Rotting Oranges |
| 20–22 | Dynamic programming, one dimension | [Part 10](../interviews/Book5_DSA/Book5_DSA_Part10.md) | 13 | Climbing Stairs, House Robber, Coin Change, Longest Increasing Subsequence |
| 23–24 | Dynamic programming, grids and strings | [Part 11](../interviews/Book5_DSA/Book5_DSA_Part11.md) | 6 | Unique Paths, Longest Common Subsequence, Edit Distance |
| 25–26 | Backtracking and tries | [Part 12](../interviews/Book5_DSA/Book5_DSA_Part12.md) | 7 | Subsets, Permutations, Word Search |
| 27–28 | Matrices and design problems | [Part 13](../interviews/Book5_DSA/Book5_DSA_Part13.md), [Part 14](../interviews/Book5_DSA/Book5_DSA_Part14.md) | 12 | Rotate Image, LRU Cache, Time Based Key-Value Store |

### How to do each problem

1. Try it for 25 minutes, talking aloud.
2. If you are stuck, read the answer and close it.
3. Write it again from a blank page the same day.
4. Solve it again after 1 week and after 3 weeks.
5. Note the pattern and your mistake in one line.

From week 29, keep DSA fresh with two problems a week inside your mock interviews.

## SQL and pandas

| Weeks | What to do | Source |
| --- | --- | --- |
| 1–2 | Grouping and joins | [Book 3](../interviews/Book3_SQL), Parts 1–2, starred |
| 3–4 | Subqueries, CTEs and ranking windows | Book 3, Parts 3–4 |
| 5–6 | Running totals, LAG and LEAD | Book 3, Part 5 |
| 7–12 | Retention, streaks, sessions, funnels | Book 3, Parts 6–8 |
| 13–22 | Two free company-tagged questions a week | [DataLemur](https://datalemur.com/questions?category=SQL), 54 of its 100 SQL questions are free |
| 23–28 | Timed mock sets, then pandas live coding | [Book 3, Part 12](../interviews/Book3_SQL/Book3_SQL_Part12.md), and [Book 1, Part 12](../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md) |

For each SQL answer, write the pandas version too. Book 3 has both.

## Building: four projects, then production quality

Use public data only, never your employer's. Each project should have a live link, a README, tests and one measured result.

| Weeks | Project | Done when | Study from |
| --- | --- | --- | --- |
| 1–6 | Credit risk or fraud scoring API, using your ML strength | FastAPI service with tests and input checks | [Book 4](../interviews/Book4_MLOps), Parts 1 and 6 |
| 7–14 | Question answering over public RBI circulars | Answers show their source, and 50 test questions are scored | [Book 2](../interviews/Book2_GenAI), Parts 3, 6 and 7 |
| 15–24 | Put both on AWS | Docker, automatic deployment, logs, drift alerts, cost per request | Book 4, Parts 2, 7, 8 and 10 |
| 25–30 | Data analyst agent that writes and checks SQL | Handles failed queries and stops at a cost limit | Book 2, Part 8 |
| 31–34 | Evaluation for the last two | Every change is scored before release | Book 2, Parts 9 and 11 |
| 35–43 | Fine-tune a small open model to sort customer complaints | Compared with a paid API on quality, speed and cost | [Book 1, Part 8](../interviews/Book1_DS_ML/Book1_DS_ML_Part08.md), and Book 2, Parts 1 and 4 |

The projects in your GenAI book can stand in for weeks 7–14 and 25–43.

## Interview rounds, weeks 23 to 44

| What | Hours | How | Source |
| --- | --- | --- | --- |
| ML coding from scratch | 30 | Logistic regression, k-means, linear regression, AUC, a PyTorch training loop | [Book 1](../interviews/Book1_DS_ML), Parts 1, 8 and 12 |
| ML and LLM system design | 40 | 16 designs aloud, 45 minutes each, then compare with the answer | Book 1, Part 11, and [Book 2, Part 12](../interviews/Book2_GenAI/Book2_GenAI_Part12.md) |
| Statistics and A/B testing | 25 | Starred questions, answered aloud | Book 1, Parts 10 and 13, and [Book 6, Part 4](../interviews/Book6_Scenarios/Book6_Scenarios_Part04.md) |
| Mock interviews | 26 | One a week from week 29, half with another person | Book 5, Part 14, and [Book 6](../interviews/Book6_Scenarios) |

- Start system design with fraud detection, recommendations, search ranking, delivery ETA and a company knowledge assistant.
- Use your case study sessions as extra practice.
- For the rounds at each company, read [Book 7](../interviews/Book7_Companies): Part 1 for Microsoft, Amazon, Google and Uber, Part 2 for Flipkart, and Part 3 for Walmart.

## Checkpoints

If you miss one, repeat that block for up to two weeks before moving on.

| End of week | You can |
| --- | --- |
| 12 | Solve a medium SQL question in 15 minutes, and an easy DSA problem in 15 |
| 22 | Solve 2 of 3 new medium DSA problems in 30 minutes each |
| 24 | Show two live projects and explain every design choice |
| 28 | Solve 2 of 3 new medium DSA problems in 25 minutes each, and code k-means from memory |
| 34 | Lead a 45-minute system design without notes |
| 43 | Pass 3 mock interviews in a row |

**If you fall behind,** drop these first: hard DSA problems, Book 5 Parts 13–14, then fine-tuning if you are aiming only at data scientist roles. Keep SQL, medium DSA and deployment.

## How to apply

1. **Now:** ask at work to own one deployment or one GenAI pilot. Employers ask for production experience, and side projects only partly replace it.
2. **By week 12:** rewrite your CV around results: what you shipped, who used it and what number it moved. Give Power BI and Tableau one line.
3. **From week 12:** find two people at each target company, starting with alumni and former colleagues. Ask about the team first and for a referral later.
4. **From week 23:** apply to GenAI and ML engineering roles one step below your target, and to startups. These are real options and also practice.
5. **From week 33:** apply to Microsoft, Amazon, Google and Uber in Hyderabad, then Flipkart and Walmart in Bengaluru. Space them out, so that you learn from each one.
6. **Before each interview:** ask the recruiter for the level, the rounds, the coding language and whether AI tools are allowed. Practise without AI.
7. **At the offer:** compare each part of it separately, and try to have two offers at the same time.

**Titles to search:** Senior Data Scientist, Applied Scientist II, Senior ML Engineer, Senior AI Engineer, Applied AI Engineer, Deep Learning Engineer.

## The 24 postings

| Role | Years |
| --- | --- |
| [Deep Learning Engineer, via Alphakraft](https://jobs.weekday.works/alphakraft-deep-learning-engineer) | 4–8 |
| [Senior Deep Learning Engineer, via RecRoots](https://jobs.weekday.works/recroots-senior-deep-learning-engineer) | 5–8 |
| [Senior AI Engineer, unnamed employer](https://jobs.weekday.works/weekday-partner-network-senior-ai-engineer-luwo8a) | 2–7 |
| [Senior AI Engineer, Delhi, via Alphakraft](https://jobs.weekday.works/alphakraft-senior-ai-engineer-3g3s) | 3–7 |
| [AI Engineer, consumer platform](https://jobs.weekday.works/weekday-partner-network-ai-engineer-n3v0dy) | 3–6 |
| [Senior AI Engineer, via RecRoots](https://jobs.weekday.works/recroots-senior-ai-engineer) | 4–8 |
| [AI Engineer, speech, via Alphakraft](https://jobs.weekday.works/alphakraft-ai-engineer-iu0h) | 4–6 |
| [Senior ML Engineer, recommendations, via Alphakraft](https://jobs.weekday.works/alphakraft-senior-ml-engineer-2b9w) | 4–10 |
| [Founding AI Engineer, via Alphakraft](https://jobs.weekday.works/alphakraft-founding-ai-engineer-gf1v) | 2–7 |
| [Voice AI Engineer, via Alphakraft](https://jobs.weekday.works/alphakraft-voice-ai-engineer) | 2–7 |
| [AI Engineer, Toolergy](https://jobs.weekday.works/toolergy-ai-engineer) | 3+ |
| [Senior Applied AI Engineer, remote in India](https://jobs.weekday.works/weekday-partner-network-senior-applied-ai-engineer-5i7ro5) | 6–12 |
| [AI Engineer, remote in India](https://jobs.weekday.works/weekday-partner-network-ai-engineer-b5lcup) | 6–10 |
| [Forward Deployed Scientist](https://jobs.weekday.works/weekday-partner-network-forward-deployed-scientist-phwizl) | 7–14 |
| [Lead Data Scientist, BuildxPartners](https://jobs.weekday.works/buildxpartners-lead-data-scientist) | 8+ |
| [Lead ML Engineer](https://jobs.weekday.works/weekday-partner-network-lead-ml-engineer-xvgwl1) | 8–12 |
| [Senior Data Scientist, Yupp](https://jobs.weekday.works/yupp-ai-senior-data-scientist) | 9+ |
| [Staff ML Engineer, Sequoia Consulting](https://jobs.weekday.works/sequoia-staff-ml-engineer-b5fw) | 13+ |
| [Senior Data Scientist, Microsoft, Hyderabad](https://nextraise.ai/jobs/senior-data-scientist-at-microsoft-1b018e7d949e) | 5+ |
| [Applied Scientist II, Amazon seller services, Hyderabad](https://gullyhire.in/job/amazon-applied-scientist-ii-international-seller-services-3f86e3) | 3+ |
| [Applied Scientist II, Amazon returns, Hyderabad](https://ecommerceguide.com/jobs/applied-scientist-ii-worldwide-returns-and-recomme-at-amazon-767789d9/) | 2+ |
| [Senior Data Scientist, Microsoft, Bengaluru](https://jobs.anitab.org/companies/microsoft/jobs/63484028-senior-data-scientist) (closed) | 6+ |
| [Senior Data Scientist, Flipkart](https://freehire.me/jobs/senior-data-scientist-flipkart-marketplace-iwklep63) | 5–12 |
| [Staff Data Scientist, Walmart](https://jobs.anitab.org/companies/walmart/jobs/95296023-ind-staff-data-scientist) (closed) | 6–9+ |

### Limits of this research

- 18 of the 24 postings come from one recruiter's job board, and 11 of those 18 accept 5 years.
- Some postings carry no date. Check that a role is open before you apply.
- Counts include a skill whether it was required or preferred.
