# Hyderabad first move plan

Updated 26 December 2026.

Eight weeks of preparation, then apply while you keep building. At 15 hours a week from 4 January 2027, you can send your first applications on 1 March and finish the plan on 25 April.

This is the near-term plan: a stronger data science or AI job in Hyderabad first. The [longer plan](data_science_job_plan.md) for senior roles at large product companies stays as it is, and [this section](#how-the-two-plans-fit-together) shows how the two fit in one week.

Track it with the [task sheet](hyderabad_first_move_tracker.html). To open it, use **Download raw file** on GitHub, then open the file in your computer's browser.

- [Start here](#start-here)
- [What these jobs ask for](#what-these-jobs-ask-for)
- [Which companies and titles](#which-companies-and-titles)
- [Which domain](#which-domain)
- [Interview rounds and difficulty](#interview-rounds-and-difficulty)
- [Your week](#your-week)
- [Plan at a glance](#plan-at-a-glance)
- [Skills and what to read](#skills-and-what-to-read)
- [Project 1: drug label assistant](#project-1-drug-label-assistant)
- [Project 2: quick-commerce demand forecast](#project-2-quick-commerce-demand-forecast)
- [Blogs: one post a week](#blogs-one-post-a-week)
- [CV, referrals and applying](#cv-referrals-and-applying)
- [Ready to apply?](#ready-to-apply)
- [How the two plans fit together](#how-the-two-plans-fit-together)
- [The postings](#the-postings)

## Start here

Do these in the first week:

1. **SQL, 5 hours:** the starred questions in [Book 3, Part 1](../interviews/Book3_SQL/Book3_SQL_Part01.md). Write each answer in pandas too.
2. **DSA, 2 hours:** three easy array questions from [Book 5, Part 1](../interviews/Book5_DSA/Book5_DSA_Part01.md).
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

For questions to practise, use the interview practice set planned for this folder. This plan doesn't repeat its lists.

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

| Weeks | Topic | Book 5 | Starred |
| --- | --- | --- | --- |
| 1–5 | Arrays and hashing | [Part 1](../interviews/Book5_DSA/Book5_DSA_Part01.md) | 14 |
| 6–10 | Two pointers, sliding window | [Part 2](../interviews/Book5_DSA/Book5_DSA_Part02.md) | 15 |
| 11–13 | Strings | [Part 3](../interviews/Book5_DSA/Book5_DSA_Part03.md) | 10 |
| 14–16 | Stacks and queues | [Part 4](../interviews/Book5_DSA/Book5_DSA_Part04.md) | 8 |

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
| AWS | Book 4, Part 10 | [Your first ECS Express Mode service](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-first-run.html) |
| Automatic tests | Book 4, Part 7 | [Test Python with GitHub Actions](https://docs.github.com/en/actions/tutorials/build-and-test-code/python) |
| Monitoring | Book 4, Part 8 | [Free ML monitoring course](https://learn.evidentlyai.com/), modules 1 and 2 |
| All of it, in order | | [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp), free and self-paced. Use it as a reference |

**AWS changed something:** App Runner, which many tutorials use, is [closed to new customers](https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html). AWS now points to ECS Express Mode. It creates a load balancer and other billed parts, so set a budget alert first and delete the service when you don't need it. New AWS accounts get [free credits for up to 6 months](https://aws.amazon.com/free/).

### ML, statistics and experiments

| Weeks | Topic | Your books | Also read |
| --- | --- | --- | --- |
| 9–10 | Statistics and A/B tests | [Book 1](../interviews/Book1_DS_ML), Parts 10 and 13, and your [hypothesis testing sheet](../hypothesis_testing_cheatsheet.md) | [Randomised experiments](https://matheusfacure.github.io/python-causality-handbook/02-Randomised-Experiments.html), from a free causal inference book |
| 11–12 | Metrics, trees and boosting | Book 1, Parts 3 and 4 | |
| 13–14 | Forecasting | Book 1, Part 6 | [Forecasting: Principles and Practice, in Python](https://otexts.com/fpppy/), free online |
| 15–16 | Cases and mock interviews | [Book 6](../interviews/Book6_Scenarios), Parts 5, 7 and 9 | [Behavioural interviews](https://www.techinterviewhandbook.org/behavioral-interview/) |

Spend one hour on the [PySpark DataFrame quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html) before applying to DBS, SEI or Amgen.

## Project 1: drug label assistant

An assistant that answers questions from official drug labels and shows its source. It covers the skill most postings ask for, in the industry with the most openings I found.

- **Data:** US [drug labels from openFDA](https://open.fda.gov/data/spl/), updated weekly. The FDA [dedicates most of its data to the public domain](https://open.fda.gov/license/). Start with about 200 labels.
- **Aiming at banks instead?** Use public RBI circulars, as in the longer plan. The build is the same. Link to the circulars rather than copying them into your repo.

| Week | Build | Done when |
| --- | --- | --- |
| 1 | FastAPI service, two tests, Git | It runs locally and the tests pass |
| 2 | Download, clean and split the labels | Each piece keeps its drug name and section |
| 3 | Search | The right section is in the top 5 for 10 sample questions |
| 4 | Answers with sources | Every answer names the label and section |
| 5 | 50 test questions, 10 with no answer in the data | You have a first score for each measure |
| 6 | Improve search, chunks and prompt | Each change is scored, and you kept a table of results |
| 7 | Docker and AWS | A live link, with cost and response time per question logged |
| 8 | Agent step: compare two drugs, or search again when results are weak | It stops after a fixed number of tries |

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

**Why not Instacart:** its data has no calendar dates and no prices, so it can't support a real demand forecast. The official download link I found is dead, and I couldn't confirm the terms of the copies.

**The point to make in interviews:** when an item is sold out, sales show zero but demand isn't zero. A model trained on raw sales orders too little. In the paper, correcting for this cut one model's error from 31.75% to 29.02% and removed nearly all of its bias.

| Week | Build | Done when |
| --- | --- | --- |
| 9 | Explore the data, and forecast "same as this day last week" | You have a baseline error and bias |
| 10 | A boosted-tree model with past sales, discount, weather and holidays | It beats the baseline on later weeks it never saw |
| 11 | Stock-out correction | Error and bias are compared before and after |
| 12 | FastAPI and Docker | One request returns a 7-day forecast |
| 13 | AWS and a drift check | A live link, and a weekly drift report |
| 14 | Write-up | One page: the problem, the result, what it saves, what it can't do |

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

- Write your own code. The reference code above belongs to other people, so learn from it and don't list it as yours. If you reuse a piece, credit it in the README and check its licence first.
- Fill the blanks only with numbers you measured. Interviewers will ask how you got them.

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
| Project 2 as an API | The scoring API in weeks 1–6 |
| Project 1 with its test questions | The RAG project in weeks 7–14, and part of LLM evaluation |
| Docker, AWS and automatic tests | Part of weeks 15–24 |

So on 26 April, join the longer plan at its week 10 for coding practice and its week 15 for building.

**What can wait until after the first move**

- DSA from binary search onward: trees, graphs and dynamic programming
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
