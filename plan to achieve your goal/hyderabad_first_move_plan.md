# Hyderabad first move plan

Updated 26 December 2026.

Eight weeks of preparation, then apply while you keep building. At 15 hours a week from 4 January 2027, you can send your first applications on 1 March and finish the plan on 25 April.

This is the near-term plan: a stronger data science or AI job in Hyderabad first. The [longer plan](data_science_job_plan.md) for senior roles at large product companies stays as it is, and [this section](#how-the-two-plans-fit-together) shows how the two fit in one week.

Track it with the [task sheet](hyderabad_first_move_tracker.html), and tick single questions in the [practice tracker](interview_practice/tracker.html). To open either, use **Download raw file** on GitHub, then open the file in your computer's browser.

- [Start here](#start-here)
- [What these jobs ask for](#what-these-jobs-ask-for)
- [Which companies and titles](#which-companies-and-titles)
- [Which domain](#which-domain)
- [Interview rounds and difficulty](#interview-rounds-and-difficulty)
- [Your week](#your-week)
- [Plan at a glance](#plan-at-a-glance)
- [Skills and what to read](#skills-and-what-to-read)
- [How many projects](#how-many-projects)
- [Project 1: drug label assistant](#project-1-drug-label-assistant)
- [Project 2: quick-commerce demand forecast](#project-2-quick-commerce-demand-forecast)
- [What AWS may cost](#what-aws-may-cost)
- [Extra projects for other skills](#extra-projects-for-other-skills)
- [Blogs: one post a week](#blogs-one-post-a-week)
- [CV, referrals and applying](#cv-referrals-and-applying)
- [Ready to apply?](#ready-to-apply)
- [How the two plans fit together](#how-the-two-plans-fit-together)
- [The postings](#the-postings)

## Start here

Do these in the first week:

1. **SQL, 5 hours:** read [Book 3, Part 1](../interviews/Book3_SQL/Book3_SQL_Part01.md), then do week 1's SQL and pandas questions in the [practice tracker](interview_practice/tracker.html).
2. **DSA, 2 hours:** week 1's DSA questions in the practice tracker. [Book 5, Part 1](../interviews/Book5_DSA/Book5_DSA_Part01.md) explains the topic.
3. **Building, 8 hours:** a small FastAPI service with two tests, pushed to GitHub. It becomes Project 1.
4. **At work:** ask to own one generative AI or deployment task. Employers ask for production experience, and side projects only partly replace it.

## What these jobs ask for

This counts 13 Hyderabad postings from October to December 2026, each read in full. Nine of them accept 5 years. The level is inferred from the title and the years asked.

| Skill | Postings (of 13) | What to be able to show |
| --- | --- | --- |
| Python | 13 | Clean, tested code, not only notebooks |
| Generative AI | 11 (agents in 7, RAG in 5) | One live app you can explain end to end |
| SQL | 10 (pandas named in 4) | Joins, CTEs and window functions, live |
| Machine learning | 10 | Why you chose a model, and how you measured it |
| Running models in production | 10 | Something deployed, watched and fixed |
| Cloud | 8 | One service running on AWS |
| Statistics | 7 | Tests, intervals and sample size in plain words |
| Automatic testing and release (CI/CD) | 5 | Tests that run on every push |
| Docker | 4 | Your own Dockerfile |
| A/B testing | 4 | Design a test and read an unclear result |
| Deep learning | 4 | The basics of PyTorch and transformers |
| LLM evaluation | 3 | A test set that proves a change helped |
| Spark | 3 | Basic PySpark DataFrames |
| Power BI or Tableau | 3 | One line on the CV is enough |
| Time series | 2 | A forecast compared with a simple baseline |
| DSA | 0 | Easy questions, in case of a coding test |

- **Your strongest card:** machine learning is in 10 of 13.
- **Your biggest gap:** generative AI is in 11 of 13 and production work in 10. A chatbot in a notebook won't be enough. The project has to be deployed and tested.
- **One RAG project is not enough on its own.** Roche and Syneos Health ask for statistics, experiments and classic machine learning instead, and Syren Cloud wants forecasting first. That is why this plan has two projects.
- **DSA is not listed in any of them.** Some banks and payment companies still use an online coding test, so keep a light habit.

## Which companies and titles

**Titles to search:** Senior Data Scientist, Data Scientist, AI Engineer, Senior AI Engineer, Senior ML Engineer, Applied Scientist, Senior Associate Data Science.

Aim for a senior title, or "Associate" at a bank, where that word means a mid-level role.

| Group | Companies | Title to ask for | Notes |
| --- | --- | --- | --- |
| Banks and finance | JPMorgan Chase, Wells Fargo, DBS, SEI | Associate at JPMorgan, Senior Data Scientist elsewhere | DBS asks for 6 to 9.5 years. No opening read for JPMorgan or Wells Fargo |
| Pharma and health | Optum, Roche, Amgen, Novartis, MSD, Syneos Health, Cohere Health | Senior Data Scientist, Senior Associate, Applied Scientist | The largest group I found. MSD asks for 6+ years. No opening read for Optum |
| Other large companies | P&G, Micron, TriNet | Senior AI Engineer, Senior Data Scientist | TriNet asks for 6+ years |
| Consulting and data services | PwC, Koantek, Syren Cloud, Deloitte | AI Engineer, Senior Data Scientist | Good early interviews. Ask about the project before you say yes |
| Leave for the longer plan | Microsoft, Amazon, Uber, Apple | | Harder rounds with DSA. Go when you are ready |

Read [Book 7, Part 3](../interviews/Book7_Companies/Book7_Companies_Part03.md) before an interview at JPMorgan or Optum.

## Which domain

Choose the team by the problem it works on, not only by industry. These problems lead on to the longer plan's companies:

- **Forecasting, ranking and recommendations:** used by e-commerce and delivery companies.
- **Experiments:** A/B testing is common at consumer companies.
- **Fraud and risk:** used by banks and payment companies.
- **Generative AI in production:** in 11 of the 13 postings.

E-commerce is a good long-term direction, but few Hyderabad openings I found are in it. Of the 13 postings, 5 are in pharma or health, 3 in consulting and data services, 2 in banking and finance, and 3 elsewhere. So **apply mainly to pharma, health and banking, and use Project 2 to show you can do e-commerce problems.** Previous e-commerce experience is not needed for that.

## Interview rounds and difficulty

Expect three to five rounds. One guide puts Novartis at about 35 days from start to finish. These come mostly from third-party guides and a few candidate reports, so ask the recruiter to confirm.

| Round | What they test | Difficulty |
| --- | --- | --- |
| Recruiter call | Background, notice period, why this role | Easy |
| Online test, some companies | SQL, Python, multiple choice, sometimes DSA | Easy to medium |
| Technical, one or two rounds | Live SQL and pandas, ML, statistics, a deep look at one project | SQL medium, the rest easy to medium |
| Generative AI or case round | RAG, agents, evaluation, or a business problem | Medium |
| Hiring manager and HR | Ownership, working with others, how you explain | Easy, but prepare stories |

- **[Novartis guide](https://www.techinterview.org/companies/novartis-interview-guide/):** 3 to 5 stages, SQL joins and windows, easy to medium Python. Hard algorithms are rare.
- **[Optum guide](https://dataford.io/interview-guides/optum/data-scientist):** window functions, messy data and ML depth.
- **JPMorgan:** a coding assessment, a technical call, then three or four interviews in one day.

For more on each round, read the [interview rounds guide](interview_practice/05_Interview_rounds.md) in the practice set.

## Your week

| When | What | Hours |
| --- | --- | --- |
| Monday to Friday | Coding and interview practice, about 85 minutes a day | 7 |
| Saturday | Project work | 4.5 |
| Sunday | Project work, one blog post, and a 15-minute review of the week | 3.5 |

At 20 hours a week you can apply after about 6 weeks. At 10 hours it takes about 12.

## Plan at a glance

| Weeks | Dates in 2027 | Weekdays (7 h a week) | Weekend project (8 h a week) |
| --- | --- | --- | --- |
| 1–2 | 4 Jan – 17 Jan | SQL and pandas 5 h, DSA 2 h | Project 1: API, tests, Git |
| 3–4 | 18 Jan – 31 Jan | SQL and pandas 5 h, DSA 2 h | Project 1: search and answers with sources |
| 5–6 | 1 Feb – 14 Feb | SQL and pandas 5 h, DSA 2 h | Project 1: 50 test questions, then improve |
| 7–8 | 15 Feb – 28 Feb | SQL and pandas 4 h, DSA 2 h, CV 1 h | Project 1: Docker, AWS, agent step |
| **9** | **From 1 Mar** | **Start applying** | |
| 9–11 | 1 Mar – 21 Mar | SQL and pandas 2 h, DSA 2 h, ML and statistics 2 h, applying 1 h | Project 2: baseline, model, stock-out correction |
| 12–14 | 22 Mar – 11 Apr | Same | Project 2: API, deployment, drift check, write-up |
| 15–16 | 12 Apr – 25 Apr | Same, with mock interviews | Automatic tests on both projects, then fix weak spots |

Total: 240 hours. SQL and pandas 54, DSA 32, ML, statistics and mocks 16, CV and applying 10, projects 128.

Offers are most likely between late April and July. That is an estimate. Your notice period comes after that.

## Skills and what to read

Everything here is free to read. I opened each outside link except where a note says otherwise. Your own books come first, because they have questions and answers together.

### Which questions to practise

Use the [interview practice set](interview_practice/README.md), week by week. Its weeks 1 to 8 match weeks 1 to 8 here, so there is one question list and not two. The books explain a topic when it is new, and their starred questions are spare practice.

From week 9, coding time drops to 4 hours. Redo what you missed, and leave its trees, graphs and dynamic programming until after the first move.

### SQL and pandas

| Weeks | Topic | Your books | Also read |
| --- | --- | --- | --- |
| 1–2 | Grouping and joins | [Book 3](../interviews/Book3_SQL), Parts 1–2 | [DataLemur's SQL tutorial](https://datalemur.com/sql-tutorial) |
| 3–4 | CTEs and ranking windows | Book 3, Parts 3–4 | [Window functions tutorial](https://www.thoughtspot.com/sql-tutorial/sql-window-functions), with an editor to practise in |
| 5–6 | Running totals, LAG, retention | Book 3, Parts 5–6 | [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) |
| 7–8 | Streaks, sessions, funnels | Book 3, Parts 7–8 | [Kaggle's pandas course](https://www.kaggle.com/learn/pandas), if pandas still feels slow |
| 9–12 | Medium questions against the clock | [Book 1, Part 12](../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md) | [DataLemur's question list](https://datalemur.com/questions?category=SQL) |
| 13–16 | Timed mock sets | [Book 3, Part 12](../interviews/Book3_SQL/Book3_SQL_Part12.md) | |

### DSA, light

Easy first, then medium. Skip hard ones for this move.

| Weeks | Topic | Book 5 |
| --- | --- | --- |
| 1–2 | Arrays and hashing | [Part 1](../interviews/Book5_DSA/Book5_DSA_Part01.md) |
| 2–4 | Two pointers, sliding window | [Part 2](../interviews/Book5_DSA/Book5_DSA_Part02.md) |
| 4–5 | Stacks and queues | [Part 4](../interviews/Book5_DSA/Book5_DSA_Part04.md) |
| 6–7 | Binary search | [Part 5](../interviews/Book5_DSA/Book5_DSA_Part05.md) |
| 7–8 | Linked lists | [Part 6](../interviews/Book5_DSA/Book5_DSA_Part06.md) |
| 9–16 | Redo what you missed, then strings and the starred questions left in Parts 1 to 4 | [Part 3](../interviews/Book5_DSA/Book5_DSA_Part03.md) |

- [How to prepare, by NeetCode](https://blog.neetcode.io/p/prepare-coding-interviews): why learning patterns beats solving random problems. It links to a free roadmap with videos.
- [Grind 75](https://www.techinterviewhandbook.org/grind75/): a question list you can filter by difficulty.

### Generative AI

| Topic | Your books | Also read |
| --- | --- | --- |
| RAG | [Book 2](../interviews/Book2_GenAI), Parts 6–7 | [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp), a free self-paced course on search, evaluation and monitoring. Its pages estimate a few dollars of API use |
| Agents | Book 2, Part 8 | [Build a RAG agent with LangGraph](https://docs.langchain.com/oss/python/langgraph/agentic-rag), then the [Hugging Face agents course](https://huggingface.co/learn/agents-course/unit0/introduction) |
| Evaluation | Book 2, Part 9 | [Evaluate a RAG application](https://docs.langchain.com/langsmith/evaluate-rag-tutorial): correctness, relevance, groundedness and retrieval |

### Putting models into production

| Topic | Your books | Also read |
| --- | --- | --- |
| Git, tests, APIs | [Book 4](../interviews/Book4_MLOps), Parts 1 and 6 | [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) and [testing](https://fastapi.tiangolo.com/tutorial/testing/) |
| Docker | Book 4, Part 2 | [Docker workshop](https://docs.docker.com/get-started/workshop/), then [FastAPI in containers](https://fastapi.tiangolo.com/deployment/docker/) |
| AWS | Book 4, Part 10 | [Python on Lambda with a container](https://docs.aws.amazon.com/lambda/latest/dg/python-image.html), then [AWS's FastAPI example](https://github.com/aws/aws-lambda-web-adapter/blob/main/examples/fastapi/README.md) |
| Automatic tests | Book 4, Part 7 | [Test Python with GitHub Actions](https://docs.github.com/en/actions/tutorials/build-and-test-code/python) |
| Monitoring | Book 4, Part 8 | [Free ML monitoring course](https://learn.evidentlyai.com/), modules 1 and 2 |
| All of it, in order | | [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp), free and self-paced. Use it as a reference |

### ML, statistics and experiments

| Weeks | Topic | Your books | Also read |
| --- | --- | --- | --- |
| 9–10 | Statistics and A/B tests | [Book 1](../interviews/Book1_DS_ML), Parts 10 and 13, and your [hypothesis testing sheet](../hypothesis_testing_cheatsheet.md) | [Randomised experiments](https://matheusfacure.github.io/python-causality-handbook/02-Randomised-Experiments.html), from a free causal inference book |
| 11–12 | Metrics, trees and boosting | Book 1, Parts 3 and 4 | |
| 13–14 | Forecasting | Book 1, Part 6 | [Forecasting: Principles and Practice, in Python](https://otexts.com/fpppy/), free online |
| 15–16 | Cases and mock interviews | [Book 6](../interviews/Book6_Scenarios), Parts 5, 7 and 9 | [Behavioural interviews](https://www.techinterviewhandbook.org/behavioral-interview/) |

Spend one hour on the [PySpark DataFrame quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html) before applying to DBS, SEI or Amgen.

## How many projects

Two, finished properly. Both run on AWS with cost, speed and error tracking, so you don't need a third project only to show deployment.

| Project | Proves | Hours | Weeks |
| --- | --- | --- | --- |
| 1. Drug label assistant | Generative AI, RAG, agents, evaluation, APIs, Docker, AWS | 64 | 1–8 |
| 2. Quick-commerce demand forecast | Machine learning, time series, statistics, production work, e-commerce problems | 48 | 9–14 |

Apply once Project 1 is live. After that, [pick an extra](#extra-projects-for-other-skills) if a job you want needs another skill.

## Project 1: drug label assistant

An assistant that answers questions from official drug labels and shows its source. It covers the skill most postings ask for, in the industry with the most openings I found.

- **Data:** US [drug labels from openFDA](https://open.fda.gov/data/spl/), updated weekly. The FDA [dedicates most of its data to the public domain](https://open.fda.gov/license/). Start with about 200 labels.
- **Aiming at banks instead?** Use public RBI circulars, as in the longer plan. The build is the same. Link to the circulars rather than copying them into your repo.

| Step | Week | What to do | Hours | Done when |
| --- | --- | --- | --- | --- |
| 1 | 1 | Create the repo and a FastAPI app with one route and two tests | 4 | It runs on your computer and the tests pass |
| 2 | 1 | Download 200 labels through the API and save them | 4 | One saved file per label |
| 3 | 2 | Clean the labels and split them by section | 5 | Each piece keeps its drug name, section and label id |
| 4 | 2 | Write 10 sample questions with the right section for each | 3 | You checked all 10 by hand |
| 5 | 3 | Build keyword search as a baseline | 3 | You know how often the right section is in the top 5 |
| 6 | 3 | Add embedding search, then combine the two | 5 | It beats keyword search on the 10 questions |
| 7 | 4 | Answer only from the sections found, and name the source | 5 | Every answer shows its label and section |
| 8 | 4 | Refuse when the source has no answer, and check inputs | 3 | It says "not in the labels" instead of guessing |
| 9 | 5 | Write 50 test questions, 10 with no answer in the data | 5 | Each has an expected answer and source |
| 10 | 5 | Write a scoring script | 3 | One command gives the first scores |
| 11 | 6 | Read every failure, group them, and fix the two largest groups | 5 | You can name the main causes |
| 12 | 6 | Score again after each change | 3 | A table shows what helped and what didn't |
| 13 | 7 | Write the Dockerfile | 3 | It runs from the container on your computer |
| 14 | 7 | Set a budget alert, then deploy on AWS Lambda | 5 | A public link answers a question |
| 15 | 8 | Log cost and time per question, with an alarm on errors | 3 | One dashboard shows all three |
| 16 | 8 | Add an agent step that compares two drugs | 3 | It stops after a fixed number of tries |
| 17 | 8 | Write the README, a diagram and a 2-minute demo | 2 | A stranger can follow it |

**Put on the page:** "Information only, not medical advice."

**Start from**

| Link | Use it for |
| --- | --- |
| [Drug label API](https://open.fda.gov/apis/drug/label/how-to-use-the-endpoint/) and [example queries](https://open.fda.gov/apis/drug/label/example-api-queries/) | Getting the labels. You can try it without a key |
| [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) | The guide, step by step |
| [Fitness assistant](https://github.com/alexeygrigorev/fitness-assistant), by the course's teacher | Reference: a finished question-answering app with test scores, an API, Docker and cost tracking. It states no licence, so read it but don't copy it |

**What the finished project must show**

- A live link, and a README with a diagram and a 2-minute demo
- Scores before and after your changes: right section found, answers supported by the source, correct refusals
- Cost and response time per question
- Two failures you found, and what you did about them

**CV line to fill in**

> Built and deployed an assistant that answers questions from ____ official drug labels and shows its source. Raised correct answers from ____% to ____% on a ____-question test set, at ____ seconds per question. (Python, FastAPI, LangGraph, Docker, AWS)

## Project 2: quick-commerce demand forecast

Predict daily demand for fresh groceries at each store, and correct for the hours when an item was out of stock. This uses your machine learning strength on the kind of problem Swiggy and Flipkart write about.

**Data:** [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), from an online fresh grocery company in China. The [paper](https://arxiv.org/html/2505.16319v2) explains it.

| Checked | Result |
| --- | --- |
| Size | 50,000 store and product pairs, 898 stores, 18 cities, 115 MB |
| Period | About 90 days, 28 March to 25 June 2024 |
| Includes | Hourly sales and stock status, discounts, holidays, weather |
| Licence | CC BY 4.0: you can use and share it if you credit the source |

**Why not Instacart:** its data has no calendar dates and no prices, so it can't support a real demand forecast. The official download link I found is dead, and I couldn't confirm the terms of the copies. If you want to build a product recommender, this repo already has one: project 06 in the projects folder.

**The point to make in interviews:** when an item is sold out, sales show zero but demand isn't zero. A model trained on raw sales orders too little. In the paper, correcting for this cut one model's error from 31.75% to 29.02% and removed nearly all of its bias.

| Step | Week | What to do | Hours | Done when |
| --- | --- | --- | --- | --- |
| 1 | 9 | Load the data, pick one city, and measure how often items sell out | 4 | You have one page of findings |
| 2 | 9 | Forecast "same as this day last week" on the last 14 days | 4 | You have a baseline error and bias |
| 3 | 10 | Add features: past sales, averages, discount, holidays, weather | 4 | No feature uses information from the future |
| 4 | 10 | Train LightGBM, testing on several later date ranges | 4 | It beats the baseline |
| 5 | 11 | Estimate demand for sold-out hours from similar hours in stock | 5 | You can explain the method in two sentences |
| 6 | 11 | Train again and compare, on days that were fully in stock | 3 | Error and bias, before and after |
| 7 | 12 | Serve it with FastAPI, with tests | 5 | One request returns a 7-day forecast |
| 8 | 12 | Write the Dockerfile | 3 | It runs from the container |
| 9 | 13 | Deploy on AWS Lambda | 3 | A public link returns a forecast |
| 10 | 13 | Write a weekly drift report, with an alarm on errors | 5 | It flags a change you make on purpose |
| 11 | 14 | Turn the error into waste and lost sales | 3 | Your assumptions are written down |
| 12 | 14 | Write the README, a chart and a 2-minute demo | 5 | It states the 90-day limit |

- **Say the limit openly:** 90 days can't show yearly patterns such as festivals.
- **Read first:** your own case studies on [demand forecasting](../ml_industry_case_studies/qcommerce/05_qcommerce_demand_forecasting.md), [stock-outs](../ml_industry_case_studies/qcommerce/08_qcommerce_stockout_phantom_inventory.md) and [reordering](../ml_industry_case_studies/qcommerce/36_qcommerce_replenishment_reorder_optimisation.md).

**Start from**

| Link | Use it for |
| --- | --- |
| [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K) | The data. It loads in three lines of Python |
| [MLForecast walkthrough](https://nixtlaverse.nixtla.io/mlforecast/docs/getting-started/end_to_end_walkthrough.html) | The guide, from features to testing on past dates |
| [The dataset owner's baseline code](https://github.com/Dingdong-Inc/frn-50k-baseline) | Reference: how they recover hidden demand, then forecast. It uses heavier models than you need |

**What the finished project must show**

- A live link, and a README with one chart of forecast against actual sales
- Error and bias for the baseline, your model, and your model after the stock-out correction
- Testing on later dates only, never a random split
- What the result would mean for waste and lost sales, with your assumptions written down

**CV line to fill in**

> Built and deployed a daily demand forecast for ____ store and product pairs in quick commerce. Cut error from ____% to ____% against a same-day-last-week baseline, and bias from ____% to ____% by correcting for stock-outs. (Python, LightGBM, FastAPI, Docker, AWS)

### Keep the projects your own

- Write your own code. The reference code belongs to other people, so learn from it and don't list it as yours. If you reuse a piece, credit it in the README and check its licence first.
- Fill the blanks only with numbers you measured. Interviewers will ask how you got them.
- The same goes for the extras.

## What AWS may cost

Close to nothing if you use AWS Lambda, which runs your app only when someone calls it. Prices are from AWS's pages in December 2026, for its US East region. Check your own region.

| Step | What AWS charges for | Free allowance | If you go over |
| --- | --- | --- | --- |
| Budget alert | Nothing | [Free to set up](https://docs.aws.amazon.com/hands-on/latest/control-your-costs-free-tier-budgets/control-your-costs-free-tier-budgets.html) | |
| Storing the container | [Storage in ECR](https://aws.amazon.com/ecr/pricing/) | 500 MB a month for a new customer's first year | $0.10 per GB a month |
| Running the app | [Lambda](https://aws.amazon.com/lambda/pricing/) | 1 million requests and 400,000 GB-seconds every month | $0.20 per million requests, plus compute |
| Logs and alarms | [CloudWatch](https://aws.amazon.com/cloudwatch/pricing/) | 5 GB of logs, 10 alarms and 3 dashboards a month | Charged by use |

At 2 GB of memory and 5 seconds a question, the free Lambda allowance covers about 40,000 questions a month.

**Stay inside it**

1. Set the budget alert before anything else.
2. Delete old containers from ECR, and keep each one small.
3. Limit how many copies of the app can run at once, because the link is public.
4. Set a spending limit with your LLM provider too. That bill is separate from AWS.

**New AWS account?** You get [$100 in credits, and up to $100 more](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.md). On the free plan, the account closes after 6 months or when the credits run out, and your live links stop. Move to the paid plan before then. The Lambda allowance stays free.

**Avoid for now**

- **App Runner:** many tutorials use it, but it is [closed to new customers](https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html).
- **ECS Express Mode left running:** AWS suggests it instead, but its smallest default setup costs about $50 a month, by my sum from the [Fargate](https://aws.amazon.com/fargate/pricing/) and [load balancer](https://aws.amazon.com/elasticloadbalancing/pricing/) prices. To learn it, follow the [first service guide](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-first-run.html) for an afternoon, then delete the service and its load balancer.

## Extra projects for other skills

These are optional and come after the two core projects, so they don't delay your first applications. Do one at a time, in this order, or start with the one that matches a job you want. All five take about 76 hours.

| Order | Project | Skill it proves | Postings asking (of 13) | Hours |
| --- | --- | --- | --- | --- |
| 1 | Credit default model | Classic machine learning | 10 | 16 |
| 2 | Retail sales analysis | SQL, pandas and a dashboard | 10 for SQL, 3 for Power BI or Tableau | 12 |
| 3 | Did the ad work? | Statistics and experiments | 7 and 4 | 14 |
| 4 | Features with Spark | PySpark | 3 | 10 |
| 5 | SQL agent | AI agents | 7 | 24 |

**Check your repo first.** Its projects folder already has code for a credit scorecard (project 01), churn and offer testing (project 07) and a product recommender (project 06). If you can explain every choice in one of them, deploying and polishing it is faster than starting extras 1 or 3 again.

### Extra 1: credit default model

- **Data:** [Default of credit card clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), 30,000 customers, CC BY 4.0.
- **Guide:** [Choosing a cut-off by business cost](https://scikit-learn.org/stable/auto_examples/model_selection/plot_cost_sensitive_learning.html), and [Book 1, Part 3](../interviews/Book1_DS_ML/Book1_DS_ML_Part03.md).
- **Steps:** logistic regression baseline, boosted trees, calibration, a cut-off chosen by cost, then a fairness check by age and gender.
- **Done when:** you can say what the chosen cut-off saves compared with 0.5, and why.
- **Good for:** banks and finance.

> Built a credit default model on ____ customers. Choosing the cut-off by cost cut expected loss by ____% against the default cut-off. (Python, scikit-learn, LightGBM)

### Extra 2: retail sales analysis

- **Data:** [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), about 1.07 million sales lines over two years, CC BY 4.0.
- **Guide:** [Book 3, Part 6](../interviews/Book3_SQL/Book3_SQL_Part06.md) for retention, and [DuckDB in Python](https://duckdb.org/docs/2.0/clients/python/overview) to run SQL on your computer.
- **Steps:** clean cancellations, monthly retention by joining month, repeat purchase rate, top products by window function, then one dashboard page.
- **Done when:** ten saved queries answer ten business questions, and the page leads with one recommendation.
- **Good for:** any role with a live SQL round.

> Analysed ____ sales lines in SQL to find why ____. Showed that ____% of first-time buyers return within ____ days, and recommended ____. (SQL, pandas, Power BI)

### Extra 3: did the ad work?

- **Data:** [Criteo uplift data](https://huggingface.co/datasets/criteo/criteo-uplift), about 14 million users from randomised ad tests. Its licence is for non-commercial use, which covers a portfolio. Start with a 1 million row sample.
- **Guide:** [Randomised experiments](https://matheusfacure.github.io/python-causality-handbook/02-Randomised-Experiments.html) and [evaluating causal models](https://matheusfacure.github.io/python-causality-handbook/19-Evaluating-Causal-Models.html).
- **Steps:** check the groups match, measure the effect with an interval, work out the sample size needed, then test who responds most.
- **Done when:** a one-page note says whether to run the ad, for whom, and how sure you are.
- **Good for:** Roche, Syneos Health, Cohere Health, Amgen, and consumer companies later.

> Analysed a randomised ad test on ____ users. Measured a lift of ____ (95% interval ____ to ____), and showed that targeting the top ____% keeps ____% of the gain. (Python, statistics)

### Extra 4: features with Spark

- **Data:** the same [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), 4.85 million rows, so you already know it.
- **Guide:** [PySpark DataFrame quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html) and [Spark SQL](https://spark.apache.org/docs/latest/sql-getting-started.html).
- **Steps:** rebuild Project 2's features in PySpark on your computer, check that they match pandas, then time both.
- **Done when:** both versions match, and you can explain partitions and why one step was slow.
- **Good for:** DBS, SEI and Amgen.

> Rebuilt a feature pipeline for ____ million rows in PySpark, cutting run time from ____ to ____ minutes. (PySpark, Spark SQL)

### Extra 5: SQL agent

- **Data:** [BIRD Mini-Dev](https://github.com/bird-bench/mini_dev), 500 questions over 11 databases with correct answers, CC BY-SA 4.0.
- **Guide:** [Build a SQL agent](https://docs.langchain.com/oss/python/langchain/sql-agent), and the Uber and Swiggy posts below.
- **Steps:** a plain prompt as baseline, then table search, error repair, read-only access and a cost limit. Score each version on the same questions.
- **Done when:** you have a score for each version, and it can't change any data.
- **Good for:** Koantek asks for this directly. It is also the agent project in the longer plan's weeks 25–30.

> Built an agent that turns questions into SQL. Raised correct answers from ____% to ____% on ____ benchmark questions, at ____ per question. (Python, LangGraph, SQL)

## Blogs: one post a week

About 30 minutes each Sunday. After each post, write three lines: the problem, what they tried, and how they measured it. These become your interview examples.

| Week | Post | What it teaches |
| --- | --- | --- |
| 1 | Swiggy: [Hermes V3, a conversational AI analyst](https://bytes.swiggy.com/hermes-v3-building-swiggys-conversational-ai-analyst-a41057a2279d) * | Asking data questions in plain English. [InfoQ's report](https://www.infoq.com/news/2026/01/swiggy-hermes-conversational-ai) says accuracy rose from 54% to 93% |
| 2 | Eugene Yan: [Patterns for building LLM systems](https://eugeneyan.com/writing/llm-patterns/) | RAG, evaluation, caching and guardrails in one long post |
| 3 | Uber: [QueryGPT](https://www.uber.com/en-US/blog/query-gpt/) | Splitting one hard LLM job into small agents, and what still fails |
| 4 | Bayer and Thoughtworks: [Building reliable agentic AI](https://martinfowler.com/articles/reliable-llm-bayer.html) | A pharma search assistant over old study reports, close to Project 1 |
| 5 | Hamel Husain: [AI evals](https://hamel.dev/blog/posts/evals-faq/) | Reading failures first, then writing pass or fail checks |
| 6 | Flipkart: [LLMs for relevance labelling](https://blog.flipkart.tech/llms-for-relevance-automating-high-quality-product-relevance-labeling-in-flipkart-search-ddd5ca50b584) | Checking an LLM against human labels, and its cost |
| 7 | Anthropic: [Building effective agents](https://www.anthropic.com/research/building-effective-agents) | When a simple workflow beats an agent |
| 8 | Flipkart: [How Flipkart plans its supply chain](https://blog.flipkart.tech/the-pulse-of-indias-supply-chain-how-flipkart-plans-for-500-million-customers-part-1-50d241ca494f) | Forecasts at many levels that must add up |
| 9 | Swiggy: [Demand forecasting in Instamart](https://bytes.swiggy.com/adaptive-metric-alignment-for-demand-forecasting-in-instamart-9aa5d2fca308) * | Choosing the right error measure, going by its title |
| 10 | DoorDash: [Ensemble forecasting](https://careersatdoordash.com/blog/how-doordash-built-an-ensemble-learning-model-for-time-series-forecasting/) | Blending fast, cheap models instead of hunting for one best model |
| 11 | Instacart: [Item availability](https://company.instacart.com/tech-innovation/how-instacarts-item-availability-evolved-over-the-pandemic) | Showing more items versus showing items that are really there |
| 12 | Walmart: [Pillars of demand forecasting](https://medium.com/walmartglobaltech/pillars-of-walmarts-demand-forecasting-f6722de86e1a) | What a forecast needs around the model |
| 13 | Netflix: [What is an A/B test?](https://netflixtechblog.com/what-is-an-a-b-test-b08cc1b57962) | Hypotheses, and main and guardrail metrics |
| 14 | Walmart: [CUPED](https://medium.com/walmartglobaltech/how-walmart-leverages-cuped-and-reduces-experimentation-lifecycle-eae2446c2ee4) | Using past behaviour to finish tests sooner |
| 15 | PhonePe: [Real-time fraud model](https://tech.phonepe.com/building-phonepes-real-time-transaction-model-to-prevent-frauds-a-journey/) | Moving from daily scoring to scoring before money leaves |
| 16 | Stripe: [How we built Radar](https://stripe.dev/blog/how-we-built-it-stripe-radar) | Changing a model's design, and explaining its decisions |

\* Swiggy's blog didn't load for me on 26 December, so I haven't read these posts. If one doesn't open for you, try again later.

**Read later, for the longer plan:**

- Flipkart: [One ranking for ads and products](https://blog.flipkart.tech/the-science-of-unified-ranking-integrating-ads-and-organic-recommendations-8cc24113ef21), [ranking search suggestions](https://blog.flipkart.tech/multi-objective-optimisation-in-suggestions-ranking-flipkart-49099b951eae), and [recommendations with logistic regression](https://blog.flipkart.tech/e-commerce-recommendations-using-machine-learning-5002526e531a).
- Swiggy, not opened: [Predicting delivery time at cart](https://bytes.swiggy.com/predicting-food-delivery-time-at-cart-cda23a84ba63), [search with small language models](https://bytes.swiggy.com/improving-search-relevance-in-hyperlocal-food-delivery-using-small-language-models-ecda2acc24e6), and [bandits for ads](https://bytes.swiggy.com/contextual-bandits-for-ads-recommendations-ec210775fcf).

## CV, referrals and applying

### CV, weeks 7 and 8

- Start each line with the result, then how you got it. For example: "Cut ____ by ____% by replacing ____ with a boosted-tree model used by ____."
- Use only numbers you can explain. If you don't have a business number, use error reduction, hours saved or people using it.
- Add the filled-in line and live link for each project near the top. Tools go in one short line each.
- Keep it to one or two pages, and match its words to each posting.
- Read the [CV guide](https://www.techinterviewhandbook.org/resume/), then ask two people to read yours.

### Referrals, from week 1

Referrals get you seen, but most hires still come from direct applications. In [one US hiring software company's data for 2021 to 2024](https://www.ashbyhq.com/talent-trends-report/reports/referrals?read=full), 40% of referred applicants got an interview, against 3% of direct ones. Do both.

1. **Weeks 1–8:** contact two people a week at your target companies. Start with alumni and former colleagues, and ask about their work first.
2. **Week 8:** ask for a referral when a real opening fits, with the link and three lines on why.

### Applying, from week 9

1. **Weeks 9–10:** five applications a week. Begin with consulting and data services to get practice.
2. **Weeks 11–16:** five to eight a week to pharma, health and banks, half through referrals.
3. **After every interview:** write down each question the same day, and practise the ones you missed.
4. **After ten applications with no call:** fix the CV before you send more.
5. **When a recruiter calls:** ask for the level, the rounds, whether there is a coding test, and what the team builds.
6. **At the offer:** try to have two at the same time. Choose the team where you will own a model or an AI product in production, because the longer plan depends on that experience.

## Ready to apply?

You don't need the whole plan. Start when you can tick these:

- [ ] Solve a medium window-function question in 15 minutes
- [ ] Solve an easy array question in 15 minutes
- [ ] Project 1 is live, with scores on 50 questions
- [ ] Explain Project 1 in 3 minutes, including what failed
- [ ] The CV has a result with a number in every recent role
- [ ] You have spoken to at least five people at target companies

## How the two plans fit together

You don't add 15 hours to 15 hours. This plan takes the week until April, and two hours of DSA keep the longer plan moving.

| Period | This plan | The longer plan |
| --- | --- | --- |
| 4 Jan – 25 Apr 2027 | 13 h a week | 2 h of DSA a week |
| 26 Apr until you join | Interviews, 2 h a week | 13 h a week: DSA 4 h, SQL 1 h, production work 8 h |
| First 3 months in the new job | | 6 h a week: DSA 4 h, reading 2 h |
| After that | | Back to 15 h a week |

**What carries over**

| From this plan | Replaces in the longer plan |
| --- | --- |
| Book 5, Parts 1–4 | DSA weeks 1–9 |
| Book 3, Parts 1–8, plus timed sets | SQL weeks 1–14 |
| Project 2 as an API, or Extra 1 | The scoring API in weeks 1–6 |
| Project 1 with its test questions | The RAG project in weeks 7–14, and part of LLM evaluation |
| Docker, AWS and automatic tests | Part of weeks 15–24 |
| Extra 5, if you build it | The data analyst agent in weeks 25–30 |

So on 26 April, join the longer plan at its week 10 for coding practice and its week 15 for building.

**What can wait until after the first move**

- DSA from trees onward: heaps, graphs and dynamic programming
- Fine-tuning and training deep learning models
- Long system design rounds
- Applications to Microsoft, Amazon, Google, Uber, Flipkart and Walmart

**What it costs:** the longer plan was due to end on 7 November 2027. With this move first, expect it around February 2028. In return you should have production AI work on your CV, which most of its target jobs ask for. About a year in the new job before the second move is a sensible aim.

## The postings

| Role in Hyderabad | Years | Posted |
| --- | --- | --- |
| [Senior Data Scientist, Measurement, Roche](https://gullyhire.in/job/roche-senior-data-scientist-measurement-coe-f60db0) | 4–8 | 23 Dec |
| [AI Engineer, Senior Associate, PwC](https://gullyhire.in/job/pwc-ai-engineer-senior-associate-feb6d2) | 4+ | 24 Dec |
| [Applied Scientist, Cohere Health](https://gullyhire.in/job/cohere-health-applied-scientist-7e6ab9) | 2+ | 11 Dec |
| [Senior AI Engineer, P&G](https://gullyhire.in/job/p-g-senior-ai-engineer-9ba4ad) | 5+ | 10 Dec |
| [Senior Associate Data Science, Amgen](https://nextraise.ai/jobs/senior-associate-data-science-at-amgen-de729eac140b) | 2–5 | 10 Dec |
| [Senior ML Engineer, Syneos Health](https://gullyhire.in/job/syneos-health-senior-ml-engineer-c79569) | 6+ | 4 Dec |
| [Senior Specialist, AI Engineer, MSD](https://gullyhire.in/job/msd-senior-specialist-data-science-ai-engineer-agentic-products-254c69) | 6+ | 3 Dec |
| [Senior Data Scientist, SEI](https://gullyhire.in/job/seic-senior-data-scientist-b151ae) | 5+ | 26 Nov |
| [Senior or Staff Data Scientist, Micron](https://gullyhire.in/job/micron-senior-staff-data-scientist-ai-in-silicon-design-477acc) | 4+ | 26 Nov |
| [Senior Associate Data Scientist, DBS](https://gullyhire.in/job/dbs-bank-senior-associate-data-scientist-data-chapter-cac577) | 6–9.5 | 25 Nov |
| [Senior Data Scientist, Koantek](https://gullyhire.in/job/koantek-senior-data-scientist-3ac375) | 4+ | 17 Nov |
| [Senior Data Scientist, Syren Cloud](https://nextraise.ai/jobs/senior-data-scientist-at-syren-cloud-8de0267d7ab4) | 4–6 | 12 Nov |
| [Senior Data Scientist, TriNet](https://nextraise.ai/jobs/senior-data-scientist-at-trinet-15cb192f7e88) | 6+ | 6 Oct |

**Best matches for the two projects:** Syren Cloud asks for hands-on forecasting. Koantek and Amgen ask for RAG and agents.

### Limits of this research

- 13 postings is a small sample, and all came from two job sites. Check that a role is still open.
- Counts include a skill whether it was required or preferred.
- Hours, dates and offer timing are estimates.
