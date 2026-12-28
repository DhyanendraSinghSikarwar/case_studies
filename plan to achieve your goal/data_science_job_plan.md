# Plan: senior data science and AI roles

Updated 28 December 2026.

Aim for senior level at a large product company, with funded AI startups as a second route. Getting ready takes about 570 to 735 hours. This plan uses 660: 44 weeks at 15 hours a week, from 4 January to 7 November 2027.

- [Which companies and levels to aim for](#which-companies-and-levels-to-aim-for)
- [Two routes](#two-routes)
- [Skills these jobs ask for](#skills-these-jobs-ask-for)
- [Your week](#your-week)
- [Plan at a glance](#plan-at-a-glance)
- [DSA, week by week](#dsa-week-by-week)
- [SQL and pandas](#sql-and-pandas)
- [Building](#building-four-projects-then-production-quality)
- [Projects after the Hyderabad plan](#projects-after-the-hyderabad-plan)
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
- **Spark (3 postings), Kubernetes and dashboards:** the [Hyderabad plan](hyderabad_first_move_plan.md) covers the basics. The [recommender project](#senior-project-1-a-recommender-at-scale) below takes Spark and Kubernetes further. Power BI or Tableau needs no more practice.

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

The same topics cut into sessions, with LeetCode numbers and nothing hard: [DSA for later](practice_sessions/07_DSA_for_later.md). Do the six [DSA basics](practice_sessions/06_DSA_basics.md) lessons first.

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

## Projects after the Hyderabad plan

**Finish the [Hyderabad first move plan](hyderabad_first_move_plan.md) first, then build these three.** Its two projects already do the work of weeks 1 to 24 in the table above, so don't build the scoring API or the RBI assistant as well. These three cover the senior skills that it leaves out or only starts.

| Senior skill | Postings (of 24) | What the Hyderabad plan gives you | Where you go further |
| --- | --- | --- | --- |
| AI agents that recover from failure | 10 | One agent with two tools | Senior project 2 |
| LLM evaluation | 9 | 50 test questions, scored by one command | Senior project 2 |
| Deep learning and fine-tuning | 9 (fine-tuning in 7) | One small transformer | Senior projects 1 and 3 |
| LoRA, and serving your own language model | Part of the 7 above | Nothing | Senior project 3 |
| ML system design at scale | 6 | A one-page design for each project | Senior project 1 |
| Experiments and causal inference | 4 | A store test, designed but not run | Senior project 1, step 8 |
| Spark on large data | 3 | Features on 4.85 million rows | Senior project 1 |
| Recommendations and ranking | A main skill in the recommendations role | Nothing in its two main projects | Senior project 1 |
| Feature stores, live events and Kubernetes | Not counted | One afternoon with Kubernetes | Senior project 1 |

| Senior project | Weeks above | Hours |
| --- | --- | --- |
| 1. Recommender at scale | 15–24, in the time that the Hyderabad projects free up | 52.5 |
| 2. Data analyst agent, with its evaluation | 25–34, as planned | 80 |
| 3. Fine-tune and serve your own model | 35–43, as planned | 72 |

**No project can cover these:** DSA and ML coding from scratch, which need the question lists here, and leading people, which only work can show. Speech and voice is the main skill in 2 of the 24 postings, and neither plan covers it. Leave those two roles out.

Read the example repos the same way as in the [Hyderabad plan](hyderabad_first_move_plan.md#learn-from-github-then-build-your-own): study, close, then write your own. No licence means that you can read the code but not copy it. I downloaded each repo below in December 2026 and looked at its files, tests and licence. I didn't run them or repeat their results.

### Senior project 1: a recommender at scale

**The problem:** a shopper is looking at products right now. Choose ten more to show, in a fraction of a second, and keep working when a part of the system fails. Recommendations are on this plan's list of system design questions to start with. Here you build one, so that you can answer from experience.

**Data:** [OTTO's shopping sessions](https://github.com/otto-de/recsys-dataset), 220 million clicks, carts and orders from a real online shop. The data is CC BY 4.0. Start with a 5% sample. Products are only numbers, so you can't use names, prices or pictures.

| Step | What to do | Hours | Done when |
| --- | --- | --- | --- |
| 1 | Prepare the sessions with Spark, and recommend products often seen together as a baseline | 7.5 | You have a score on the last week, and can explain the slowest Spark step |
| 2 | Train a two-tower model in PyTorch, and find 100 candidates with FAISS | 11.25 | It finds more of the right products than the baseline, or you can say why not |
| 3 | Rank the candidates with LightGBM, using only what was known at that moment | 7.5 | A test proves that no feature uses the future |
| 4 | Serve it with FastAPI and a feature store, with popular products as the fallback | 7.5 | You switch the feature store off, and it still answers |
| 5 | Load test it, and find the slowest part | 3.75 | You know how many requests a second it takes, and the time of the slowest 1% |
| 6 | Send live clicks through Kafka, so that the next request uses them | 3.75 | A click changes the next list |
| 7 | Run two versions on Kubernetes, with 10% of traffic on the new one | 3.75 | You send all traffic back in one step |
| 8 | Write the A/B test: what you measure, how many shoppers, and when to stop | 3.75 | One page, with the sample size worked out |
| 9 | Write the design document, README and a 3-minute demo | 3.75 | You can present it in 45 minutes without notes |

**Start from:** [Feast quickstart](https://docs.feast.dev/getting-started/quickstart) for step 4, and [Book 1, Part 7](../interviews/Book1_DS_ML/Book1_DS_ML_Part07.md) on recommenders. If you built [Extra 7](hyderabad_first_move_plan.md#extra-7-product-recommender), reuse its model code in steps 2 and 3.

**Learn from these GitHub projects**

| Project | What it really contains | Last change and licence | What yours should do differently |
| --- | --- | --- | --- |
| [Realtime ranker](https://github.com/emmanuelterah/realtime-ranker) | **Start here.** The strongest one I found: retrieval, ranking, a live feature store, Kafka, Kubernetes, load limits, fallbacks and 53 test files. It reports a target it missed and keeps it | Dec 2026. 100 or more commits. No licence, so read it, don't copy | It is very large. Yours does fewer things, and you can explain every line |
| [Two-stage recommender](https://github.com/KaavinB/two-stage-recommender) | The closest to steps 1 to 4: Spark, a PyTorch two-tower model, FAISS, a ranker, MLflow and an API, on 31.8 million H&M purchases, with a live game | Dec 2026. 27 commits. No licence, so read it, don't copy | It has no live events and no Kubernetes |
| [Recommendation engine, system design](https://github.com/shiva-shivanibokka/ML-System-Design-Recommendation-Engine) | Written for the interview question itself: a time limit for each stage, a Feast feature store, two models that compete for traffic, and a live demo | Oct 2026. 45 commits. MIT | It uses 3,533 films. Yours uses a real shop's events |
| [Personalized recommender course](https://github.com/decodingai-magazine/personalized-recommender-course) | About 650 stars. Lessons that build the same two stages step by step, on H&M data | Apr 2026. MIT | It has no test files. Yours has tests and a load test |
| [Recommenders](https://github.com/recommenders-team/recommenders) | About 22,000 stars. The standard library of methods and measures. Use it to check your scores | MIT | One method explained well, not ten |

> Built a two-stage recommender on ____ million shopping events. Raised recall@20 from ____ to ____ against a co-purchase baseline, at ____ ms for the slowest 1% of requests under ____ requests a second. (Python, Spark, PyTorch, FAISS, LightGBM, Feast, Kafka, Kubernetes)

**Likely interview questions:** Why two stages? What do you show a new shopper? How do training features and live features drift apart? What breaks first at ten times the traffic? Offline scores rose but orders didn't: why?

### Senior project 2: the data analyst agent

The full brief is [Extra 5 in the Hyderabad plan](hyderabad_first_move_plan.md#extra-5-sql-agent): the data, the steps and the limits. For a senior role, add these in weeks 31 to 34:

- **A release gate:** a change that lowers the score can't go live.
- **A failure set:** 30 unclear, impossible or unsafe questions, scored on their own.
- **Cost for each correct answer,** for two models.

**Learn from these GitHub projects**

| Project | What to learn from it | Last change and licence |
| --- | --- | --- |
| [SQL agent evaluation](https://github.com/oladri-renuka/sql-agent-eval) | **Start here.** How to test each change on 1,534 questions, and to say when the gain is small | Oct 2026. No licence, so read it, don't copy |
| [Semantic text-to-SQL agent](https://github.com/kolihhan/semantic-text2sql-agent) | Checking and repairing a query within a fixed limit | Nov 2026. No overall licence, so read it, don't copy |
| [WrenAI](https://github.com/Canner/WrenAI) | About 18,500 stars. How a full product describes tables and business measures | Dec 2026. Several licences, by folder |
| [Vanna](https://github.com/vanna-ai/vanna) | About 23,800 stars. Limits by user, and an activity log | Feb 2026. MIT. Closed to changes since March 2026 |
| [Clearline](https://github.com/Attila-Hartmann/clearline) | How a drop in test scores blocks a release | Nov 2026. No licence, so read it, don't copy |

### Senior project 3: fine-tune and serve your own model

The Hyderabad plan compares TF-IDF, an LLM and one small transformer on bank complaints. Keep that data and those scores as your baseline. Weeks 35 to 43 then add:

1. **LoRA on a small open language model,** trained on a free or rented GPU, with three different random starts.
2. **A fair comparison** with the small transformer and the paid API, on quality, speed and cost. Expect that the small one may win, and report it if it does.
3. **Serving with vLLM,** at full size and compressed, with speed and memory for each.
4. **Unknown types:** what the model does with a complaint that fits none of its classes.
5. **A model card:** what it is for, where it fails, and what it costs.

**Start from:** [the PEFT guide to LoRA](https://huggingface.co/docs/peft/quicktour), then [serving LoRA models with vLLM](https://docs.vllm.ai/en/latest/features/lora/).

**Learn from these GitHub projects**

| Project | What it really contains | Last change and licence | What yours should do differently |
| --- | --- | --- | --- |
| [Finetune triage](https://github.com/Apurva12-crypto/finetune-triage) | **Start here.** The same comparison on short bank questions: TF-IDF 89.4%, LoRA models up to 92.9%, and a small transformer first at 93.95%. Also speed, cost, vLLM and unknown questions | Dec 2026. 13 commits. No licence, so read it, don't copy | It says its Docker image was never built. Yours runs, on long real complaints |
| [QLoRA maintenance triage](https://github.com/dojedaro/qlora-maintenance-triage) | The most honest result: fine-tuning lifts a model from 51.8% to 83.0%, and TF-IDF still scores 84.9%. Good statistics and error analysis | Dec 2026. 19 commits. MIT | Add the paid API, and the cost of each |
| [LoRA fine-tune pipeline](https://github.com/EquinoxWN/lora-finetune-pipeline) | "Fine-tune or just prompt?" answered with cost, on a laptop GPU. Clean code and 66 tests, by its own count | Nov 2026. 8 commits. MIT | Its serving part is still planned. Yours is served |
| [LLM Engineer's Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook) | About 5,500 stars. The code of a whole book: collecting data, fine-tuning, RAG, tests and release on AWS | Apr 2026. MIT | It is a large system with many paid parts. Take its AWS and pipeline design |

> Fine-tuned a ____ parameter model with LoRA on ____ complaints and served it with vLLM. ____ F1 against ____ for a small transformer and ____ for a paid API, at ____ of the API's cost. (PyTorch, PEFT, vLLM, Docker)

**Likely interview questions:** What does LoRA change inside the model? Why did the smaller model win, or lose? When is running your own model cheaper than an API? What did compressing it cost you in quality?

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
