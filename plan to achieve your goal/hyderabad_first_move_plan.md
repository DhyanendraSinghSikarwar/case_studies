# Hyderabad first move plan

Updated 28 December 2026.

**Build two projects, not many.** Project 1 is a generative AI agent for card disputes, from 2 January to 28 March 2027. Then you start applying. Project 2 is a demand forecast with full MLOps, from 3 April to 11 July. A short second part of Project 1, fine-tuning, ends on 25 July. Between them they use every technical skill in the postings that a project can show, and [this table](#explain-each-skill-from-your-projects) says how to explain each one. A [third project](#extra-5-sql-agent) can wait until after that.

This is the near-term plan: a stronger data science or AI job in Hyderabad first, in fintech, banking or e-commerce, at 5 to 6 years of experience. The [longer plan](data_science_job_plan.md) for senior roles at large product companies stays as it is, and [this section](#how-the-two-plans-fit-together) shows how the two fit together.

**What to practise, and in which order:** the [practice sessions](practice_sessions/README.md), one skill per session, with your book's question numbers first and then links to the practice sites.

Track it with the [task sheet](hyderabad_first_move_tracker.html), and tick single questions in the [practice tracker](interview_practice/tracker.html). To open either, use **Download raw file** on GitHub, then open the file in your computer's browser.

- [Start here](#start-here)
- [What these jobs ask for](#what-these-jobs-ask-for)
- [Which companies and titles](#which-companies-and-titles)
- [Fintech and e-commerce in Hyderabad](#fintech-and-e-commerce-in-hyderabad)
- [Which domain](#which-domain)
- [Interview rounds and difficulty](#interview-rounds-and-difficulty)
- [Your week](#your-week)
- [Plan at a glance](#plan-at-a-glance)
- [Skills and what to read](#skills-and-what-to-read)
- [How many projects](#how-many-projects)
- [Which project covers which skill](#which-project-covers-which-skill)
- [Pitch it at 5 to 6 years](#pitch-it-at-5-to-6-years)
- [Learn from GitHub, then build your own](#learn-from-github-then-build-your-own)
- [Project 1: card dispute assistant](#project-1-card-dispute-assistant)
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

1. **Practice, 4 hours:** the first four [practice sessions](practice_sessions/README.md): [SQL 1](practice_sessions/01_SQL.md#sql-session-1-filters-order-and-missing-values), [pandas 1](practice_sessions/02_Pandas.md#pandas-session-1-load-look-and-select), [NumPy 1](practice_sessions/03_NumPy.md#numpy-session-1-arrays-slices-and-masks), [ML from scratch 1](practice_sessions/04_ML_from_scratch.md#ml-from-scratch-session-1-splits-and-basic-scores). Each session is one skill only.
2. **No DSA yet.** Six short lessons, [theory first](practice_sessions/06_DSA_basics.md), start on 21 January.
3. **Building, 5 hours:** a small FastAPI service with two tests that run on every push to GitHub. It becomes Project 1.
4. **At work:** ask to own one generative AI or deployment task. Employers ask for production experience, and side projects only partly replace it.

## What these jobs ask for

This counts 24 Hyderabad postings from October to December 2026, each read in full, across all industries. They come from three job sites, and all are listed under [the postings](#the-postings) with their links. The level is inferred from the title and the years asked.

| Skill | Postings (of 24) | What to be able to show | Where you show it |
| --- | --- | --- | --- |
| Python | 23 | Clean, tested code, not only notebooks | Both projects |
| Machine learning | 21 | Why you chose a model, and how you measured it | Project 2 |
| Generative AI | 20 (agents in 12, RAG in 9) | One live app you can explain end to end | Project 1 |
| Running models in production | 16 | Something deployed, watched and fixed | Both projects |
| SQL | 15 | Joins, CTEs and window functions, live | Both projects, and the practice set |
| Statistics | 13 | Tests, intervals and sample size in plain words | Project 2 |
| Cloud | 13 | One service running on AWS | Both projects |
| Deep learning | 8 | The basics of PyTorch and transformers | Project 2, one small model, and Project 1, part 2 |
| LLM evaluation | 8 | A test set that proves a change helped | Project 1 |
| Automatic testing and release (CI/CD) | 7 | Tests on every push, then a release | Both projects |
| Spark or Databricks | 7 | Basic PySpark DataFrames | Project 2, step 4a |
| Power BI, Tableau or another dashboard | 7 | One page that a manager can use | Project 2, step 11c, and your work so far |
| A/B testing | 6 | Design a test and read an unclear result | Project 2, a store test |
| Docker | 5 | Your own Dockerfile | Both projects |
| Time series | 5 | A forecast compared with a simple baseline | Project 2 |
| DSA | 0 | Easy questions, in case of a coding test | The [DSA basics](practice_sessions/06_DSA_basics.md) |

- **Your strongest card:** machine learning is in 21 of 24.
- **Your biggest gap:** generative AI is in 20 of 24 and production work in 16. A chatbot in a notebook won't be enough. The project has to be deployed and tested.
- **Watching a live model is asked for too:** 5 of the 11 newest postings name monitoring. Fewer name a tool for tracking experiments, but interviewers can ask how you know which model is live.
- **One generative AI project is not enough on its own.** Roche, Amgen and Blue Yonder ask for statistics and classic machine learning, and Syren Cloud wants forecasting first. That is why this plan has two projects.
- **Other cities look the same.** Eight more postings in Bengaluru, Pune, Mumbai, Gurugram and Hyderabad ask for generative AI in seven and machine learning in seven.
- **DSA is not listed in any of them.** Some banks and payment companies still use an online coding test, so learn the basics before you apply, and leave the rest for the longer plan.

## Which companies and titles

**Titles to search:** Senior Data Scientist, Data Scientist, AI Engineer, Senior AI Engineer, Senior ML Engineer, Applied Scientist, Senior Associate Data Science.

Aim for a senior title, or "Associate" at a bank, where that word means a mid-level role.

| Group | Companies | Title to ask for | Notes |
| --- | --- | --- | --- |
| Banks and fintech | JPMorgan Chase, DBS, SEI, Synchrony, Wells Fargo | Associate or Senior Associate at JPMorgan, Senior Data Scientist elsewhere | More in [the next section](#fintech-and-e-commerce-in-hyderabad) |
| E-commerce and retail | Advance Auto Parts, Blue Yonder, Amazon | Data Scientist, Associate Data Scientist, Data Science Consultant | More in the next section |
| Pharma and health | Optum, Roche, Amgen, Novartis, MSD, Syneos Health, Cohere Health | Senior Data Scientist, Senior Associate, Applied Scientist | The largest group I found. MSD asks for 6+ years. No opening read for Optum |
| Other large companies | P&G, Micron, TriNet | Senior AI Engineer, Senior Data Scientist | TriNet asks for 6+ years |
| Consulting and data services | PwC, Koantek, Syren Cloud, Deloitte | AI Engineer, Senior Data Scientist | Good early interviews. Ask about the project before you say yes |
| Leave for the longer plan | Microsoft, Uber, Apple, and Amazon's applied scientist roles | | Harder rounds with DSA. Go when you are ready |

Read [Book 7, Part 3](../interviews/Book7_Companies/Book7_Companies_Part03.md) before an interview at JPMorgan or Optum.

## Fintech and e-commerce in Hyderabad

**Fintech and banking has many more employers here than e-commerce.** No list is complete, and a company on a list may not have a data science team, so use these counts for the balance between the two.

| Source, late 2026 | Fintech, banking and insurance | E-commerce and retail |
| --- | --- | --- |
| [GCC Pros](https://www.gccpros.com/gcc-in-hyderabad), company centres | 78 in banking, fintech and capital markets, plus 20 in insurance | 25 in retail and consumer goods |
| [GCC Explorer](https://gccexplorer.com/gcc-companies-in-hyderabad), company centres | 57 | 19 in retail and wholesale |
| [Built In](https://builtin.com/companies/location/as/india/hyderabad/type/ecommerce-companies), companies with an office | | 29 in e-commerce |

### Fintech and banking

| Company | In Hyderabad? | Data science openings I found in December 2026 |
| --- | --- | --- |
| JPMorgan Chase | Yes | Two: [Applied AI ML Senior Associate](https://finddatasciencejobs.com/jobs/applied-ai-ml-senior-associate-jpmorgan-chase-465818) and [Quant Analytics Senior Associate](https://finddatasciencejobs.com/jobs/quant-analytics-senior-associate-jpmorgan-chase-452464) |
| DBS and SEI | Yes | One each, in [the postings](#the-postings) |
| Synchrony | Yes | None open. A [senior analyst role](https://builtin.com/job/sr-analyst-data-science-l08/7985475) closed in January 2026 |
| Wells Fargo | Yes | None open. A [quantitative role](https://jobs.anitab.org/companies/wells-fargo/jobs/89155024-senior-quantitative-analytics-specialist-gen-ai) I read from August is closed |
| HSBC | Yes | None confirmed. The ones I could open were elsewhere, such as Bengaluru and Kolkata |
| Fiserv | Yes, [an office](https://builtinhyderabad.in/company/fiserv) | None. The ones I saw were in Pune and Thane |
| FIS | Couldn't confirm a current data role | None. The ones I saw were in Pune and Atlanta |

**Also search:** Tide and Wise (money laundering and fraud analytics), Vanguard, Mastercard, State Street, S&P Global, Experian, TransUnion, Bank of America and UBS. All had Hyderabad openings or offices, but I didn't find an open data scientist role that fits.

### E-commerce and retail

| Company | In Hyderabad? | Data science openings I found in December 2026 |
| --- | --- | --- |
| Advance Auto Parts, car parts retail | Yes | [Associate Data Scientist](https://gullyhire.in/job/advanceauto-associate-data-scientist-c682de), 4 to 7 years. **The closest match to Project 2** |
| Blue Yonder, software for retailers | Yes | [Data Science Consultant](https://finddatasciencejobs.com/jobs/data-science-consultant-machine-learning-advanced-analytics-python-sql-jda-452216), 5 to 7 years |
| Amazon | Yes | [Data Scientist II, seller services](https://gullyhire.in/job/amazon-data-scientist-ii-international-seller-services-386e05), 2+ years. Try this one, and leave its applied scientist roles for later |
| Costco | Yes, [a technology centre](https://gccexplorer.com/gcc/costco-wholesale) | None read. Check its careers page |
| Swiggy | Only sales and field roles seen | None. Its data science roles are in Bengaluru |
| Flipkart | Only warehouse and delivery roles seen | None confirmed. Its data roles are in Bengaluru |

## Which domain

**Lead with fintech and banking, and apply to e-commerce and retail beside it.** Fintech has more employers in Hyderabad. E-commerce has fewer openings, but they fit Project 2 well. Pharma and health is still the largest group in my postings, so keep it as your third search.

| | Fintech and banking | E-commerce and retail |
| --- | --- | --- |
| Problems | Fraud, money laundering, credit risk, collections | Demand forecasting, stock, ranking, recommendations, pricing |
| Machine learning | Rare events, cut-offs chosen by cost, honest probabilities | Time series, boosted trees, ranking, optimisation |
| What interviewers push on | Can you explain a declined customer? How do you catch drift? | Did it raise sales or cut waste? How did you test it? |
| Tools beyond Python and SQL | PySpark or Databricks, sometimes SAS or Snowflake | PySpark or Databricks, Snowflake, Power BI or Streamlit |
| Generative AI | Central in JPMorgan's applied AI role | A plus at Advance Auto Parts and Amazon |
| Your projects | Project 1, then Extra 6 if you want more | Project 2, then Extra 7 if you want more |
| Your case studies | [Fraud detection](../ml_industry_case_studies/finance/02_finance_fraud_detection.md), [credit default](../ml_industry_case_studies/finance/01_finance_credit_default_scoring.md), [money laundering alerts](../ml_industry_case_studies/finance/18_finance_aml_alert_reduction.md) | [Search ranking](../ml_industry_case_studies/qcommerce/31_qcommerce_search_ranking.md), [add-on recommendations](../ml_industry_case_studies/qcommerce/32_qcommerce_cart_addon_recommendation.md), [refund fraud](../ml_industry_case_studies/qcommerce/40_qcommerce_promo_abuse_refund_fraud.md) |

**Can you move from fintech to e-commerce later?** Yes. SQL, experiments, customer models, fraud models and production work all carry over. Ranking and recommendations don't, which is why Extra 7 is in this plan.

Read the domain question sets in [Book 6, Part 9](../interviews/Book6_Scenarios/Book6_Scenarios_Part09.md) before any of these interviews. [Book 7, Part 2](../interviews/Book7_Companies/Book7_Companies_Part02.md) covers Indian e-commerce and payment companies.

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

| What | Hours a week |
| --- | --- |
| Practice sessions in SQL, pandas, NumPy and ML from scratch, the DSA basics, and ML and statistics questions from week 9 | 5 to 7 |
| Project work | 5 |
| One blog post and a short review | 1 |

If you follow a weekly schedule of your own, keep its days and hours. The order of the steps here is what matters.

## Plan at a glance

| Weeks | Dates in 2027 | Practice | Project, 5 h a week |
| --- | --- | --- | --- |
| 1–4 | 2 Jan – 31 Jan | Practice sessions 4 h. DSA basics 1 h, from 21 Jan | Project 1: tests, data, search with sources |
| 5–8 | 1 Feb – 28 Feb | Practice sessions 4 h, DSA basics 1 h | Project 1: refusals, 40 test questions, fixing failures |
| 9–12 | 1 Mar – 28 Mar | Practice sessions 2 h, DSA basics 1 h until 22 Mar, ML and statistics 2 h, CV 1 h | Project 1: Docker, AWS, the agent, write-up |
| **13** | **From 29 Mar** | **Start applying** | |
| 13–19 | 29 Mar – 16 May | Until week 16, redo what you missed, ML and statistics 2 h, applying 1 h. Then applying and what you missed | Project 2: SQL, model, Spark, MLflow, stock-out correction |
| 20–27 | 17 May – 11 Jul | Applying, interviews and what you missed | Project 2: API, AWS, weekly retraining, release, store test, dashboard, Airflow and Kubernetes |
| 28–29 | 12 Jul – 25 Jul | The same | Project 1, part 2: fine-tuning |

Week 1 starts on Monday 4 January, and Project 1 starts on the weekend before it. Project hours: 65 for Project 1, 75 for Project 2 and 7.5 for the fine-tuning part.

**The date you start applying has not moved.** Spark, the dashboard, Airflow, Kubernetes, ordering under limits and fine-tuning add 22.5 hours after it.

Offers are most likely between late May and August. That is an estimate. Your notice period comes after that.

## Skills and what to read

Everything here is free to read. I opened each outside link except where a note says otherwise. Your own books come first, because they have questions and answers together.

### Which questions to practise

Follow the [practice sessions](practice_sessions/README.md). Open today's session, for example pandas session 2, and it gives you the topics, the question numbers in your own book, and then the questions on LeetCode, HackerRank and the other sites. Sessions take turns between the skills, and one session is never mixed.

The [interview practice set](interview_practice/README.md) still holds the answers, and the sessions link to them. Its own weekly list includes DSA from week 1, so follow the sessions for the order, and use its tracker only to tick questions.

### Practice sessions, week by week

| Week | Sessions, in order | Also read |
| --- | --- | --- |
| 1 | [SQL 1](practice_sessions/01_SQL.md#sql-session-1-filters-order-and-missing-values), [pandas 1](practice_sessions/02_Pandas.md#pandas-session-1-load-look-and-select), [NumPy 1](practice_sessions/03_NumPy.md#numpy-session-1-arrays-slices-and-masks), [ML from scratch 1](practice_sessions/04_ML_from_scratch.md#ml-from-scratch-session-1-splits-and-basic-scores) | [DataLemur's SQL tutorial](https://datalemur.com/sql-tutorial), for the basics |
| 2 | [SQL 2](practice_sessions/01_SQL.md#sql-session-2-group-count-and-having), [pandas 2](practice_sessions/02_Pandas.md#pandas-session-2-new-columns-without-loops), [NumPy 2](practice_sessions/03_NumPy.md#numpy-session-2-broadcasting-and-no-loops), [ML from scratch 2](practice_sessions/04_ML_from_scratch.md#ml-from-scratch-session-2-linear-regression) |  |
| 3 | [SQL 3](practice_sessions/01_SQL.md#sql-session-3-case-and-rates), [pandas 3](practice_sessions/02_Pandas.md#pandas-session-3-cleaning-types-blanks-text-and-repeats), [NumPy 3](practice_sessions/03_NumPy.md#numpy-session-3-sorting-counting-and-windows), [ML from scratch 3](practice_sessions/04_ML_from_scratch.md#ml-from-scratch-session-3-logistic-regression-with-the-maths) | [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) |
| 4 | [SQL 4](practice_sessions/01_SQL.md#sql-session-4-joins-1-inner-left-and-missing-rows), [pandas 4](practice_sessions/02_Pandas.md#pandas-session-4-groupby), [NumPy 4](practice_sessions/03_NumPy.md#numpy-session-4-distances-matrices-and-stable-maths), [ML from scratch 4](practice_sessions/04_ML_from_scratch.md#ml-from-scratch-session-4-k-means-and-nearest-neighbours) |  |
| 5 | [SQL 5](practice_sessions/01_SQL.md#sql-session-5-joins-2-self-joins-zeros-and-double-counting), [pandas 5](practice_sessions/02_Pandas.md#pandas-session-5-merge), [ML from scratch 5](practice_sessions/04_ML_from_scratch.md#ml-from-scratch-session-5-roc-auc-and-precision-recall), [SQL 6](practice_sessions/01_SQL.md#sql-session-6-joins-3-pairs-and-bought-everything-questions) | [Window functions tutorial](https://www.thoughtspot.com/sql-tutorial/sql-window-functions), before SQL 8 |
| 6 | [pandas 6](practice_sessions/02_Pandas.md#pandas-session-6-ranking-and-top-n-per-group), [ML from scratch 6](practice_sessions/04_ML_from_scratch.md#ml-from-scratch-session-6-decision-tree), [SQL 7](practice_sessions/01_SQL.md#sql-session-7-subqueries-and-ctes), [pandas 7](practice_sessions/02_Pandas.md#pandas-session-7-reshape-pivot-melt-and-crosstab) | [Kaggle's pandas course](https://www.kaggle.com/learn/pandas), if pandas still feels slow |
| 7 | [ML from scratch 7](practice_sessions/04_ML_from_scratch.md#ml-from-scratch-session-7-from-raw-table-to-scored-model), [SQL 8](practice_sessions/01_SQL.md#sql-session-8-window-functions-1-ranking), [pandas 8](practice_sessions/02_Pandas.md#pandas-session-8-dates-and-rolling-windows), [SQL 9](practice_sessions/01_SQL.md#sql-session-9-window-functions-2-top-n-per-group-and-medians) |  |
| 8 | [pandas 9](practice_sessions/02_Pandas.md#pandas-session-9-shift-streaks-and-visits), [SQL 10](practice_sessions/01_SQL.md#sql-session-10-running-totals-and-moving-averages), [pandas 10](practice_sessions/02_Pandas.md#pandas-session-10-business-reports-from-several-tables), [SQL 11](practice_sessions/01_SQL.md#sql-session-11-lag-lead-and-growth) |  |
| 9 | [pandas 11](practice_sessions/02_Pandas.md#pandas-session-11-an-unseen-file-on-the-clock), [SQL 12](practice_sessions/01_SQL.md#sql-session-12-dates-retention-and-cohorts) |  |
| 10 | [SQL 13](practice_sessions/01_SQL.md#sql-session-13-streaks-and-gaps), [SQL 14](practice_sessions/01_SQL.md#sql-session-14-visits-overlaps-and-time-gaps) |  |
| 11 | [SQL 15](practice_sessions/01_SQL.md#sql-session-15-funnels-and-product-metrics), [SQL 16](practice_sessions/01_SQL.md#sql-session-16-text-cleaning-and-pivots) |  |
| 12 | [SQL 17](practice_sessions/01_SQL.md#sql-session-17-timed-set-payments-and-fintech) |  |
| 13–16 | Redo what you got wrong, and the timed sets you haven't used in [Book 3, Part 12](../interviews/Book3_SQL/Book3_SQL_Part12.md) | |

If you are ahead or behind, keep the order and forget the week. The sessions marked for the long-term plan can wait until after the first move.

**Other skills:** statistics, ML questions, generative AI, deployment and cases have [short sessions too](practice_sessions/05_Other_skills.md). They are optional, for after a tutor class or a project step.

### DSA basics

Six lessons between 21 January and 22 March, **theory first**, then a few easy questions on the same topic: lists and the cost of code, dictionaries and sets, strings, two pointers, stacks and queues, and binary search. Each lesson and each practice takes 45 minutes. They are all in [DSA basics](practice_sessions/06_DSA_basics.md).

That is enough DSA for this move. The medium questions are in [DSA for later](practice_sessions/07_DSA_for_later.md), for the longer plan. When you get there, [NeetCode on how to prepare](https://blog.neetcode.io/p/prepare-coding-interviews) explains why learning patterns beats solving random problems.

### Generative AI

| Topic | Your books | Also read |
| --- | --- | --- |
| RAG | [Book 2](../interviews/Book2_GenAI), Parts 6–7, and [project P5](https://github.com/DhyanendraSinghSikarwar/genai_book/blob/main/genai_job_ready/05_rag/project_P5.md) in your GenAI book | [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp), a free self-paced course on search, evaluation and monitoring. Its pages estimate a few dollars of API use |
| Agents | Book 2, Part 8, and [project P7](https://github.com/DhyanendraSinghSikarwar/genai_book/blob/main/genai_job_ready/07_agents/project_P7.md) | [Build a RAG agent with LangGraph](https://docs.langchain.com/oss/python/langgraph/agentic-rag), then the [Hugging Face agents course](https://huggingface.co/learn/agents-course/unit0/introduction) |
| Evaluation | Book 2, Part 9, and [project P6](https://github.com/DhyanendraSinghSikarwar/genai_book/blob/main/genai_job_ready/06_evaluation/project_P6.md) | [Evaluate a RAG application](https://docs.langchain.com/langsmith/evaluate-rag-tutorial): correctness, relevance, groundedness and retrieval |

### Putting models into production

| Topic | Your books | Also read |
| --- | --- | --- |
| Git, tests, APIs | [Book 4](../interviews/Book4_MLOps), Parts 1 and 6 | [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) and [testing](https://fastapi.tiangolo.com/tutorial/testing/) |
| Docker | Book 4, Part 2 | [Docker workshop](https://docs.docker.com/get-started/workshop/), then [FastAPI in containers](https://fastapi.tiangolo.com/deployment/docker/) |
| AWS | Book 4, Part 10 | [Python on Lambda with a container](https://docs.aws.amazon.com/lambda/latest/dg/python-image.html), then [AWS's FastAPI example](https://github.com/aws/aws-lambda-web-adapter/blob/main/examples/fastapi/README.md) |
| Automatic tests and release | Book 4, Part 7 | [Test Python with GitHub Actions](https://docs.github.com/en/actions/tutorials/build-and-test-code/python), then [release to Lambda from GitHub](https://docs.aws.amazon.com/lambda/latest/dg/deploying-github-actions.html) |
| Tracking experiments and model versions | Book 4, Parts 4 and 7 | [MLflow model registry tutorial](https://mlflow.org/docs/latest/ml/model-registry/tutorial/): save a model, name the live version, load it by that name |
| Monitoring | Book 4, Part 8 | [Free ML monitoring course](https://learn.evidentlyai.com/), modules 1 and 2 |
| All of it, in order | | [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp), free and self-paced. Use it as a reference |

### ML, statistics and experiments

| Weeks | Topic | Your books | Also read |
| --- | --- | --- | --- |
| 9–10 | Statistics and A/B tests | [Book 1](../interviews/Book1_DS_ML), Parts 10 and 13, and your [hypothesis testing sheet](../hypothesis_testing_cheatsheet.md) | [Randomised experiments](https://matheusfacure.github.io/python-causality-handbook/02-Randomised-Experiments.html), from a free causal inference book. Then DoorDash on [testing by area and time](https://careersatdoordash.com/blog/switchback-tests-and-randomized-experimentation-under-network-effects-at-doordash/) |
| 11–12 | Metrics, trees and boosting | Book 1, Parts 3 and 4 | |
| 13–14 | Forecasting | Book 1, Part 6 | [Forecasting: Principles and Practice, in Python](https://otexts.com/fpppy/), free online |
| 15–16 | Cases and mock interviews | [Book 6](../interviews/Book6_Scenarios), Parts 5, 7 and 9 | [Behavioural interviews](https://www.techinterviewhandbook.org/behavioral-interview/) |

The [PySpark DataFrame quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html) takes about an hour. Read it before Project 2's step 4a, or before applying to DBS, SEI, Amgen, Synchrony or Advance Auto Parts, whichever comes first.

## How many projects

Two, with one short part after them, and an optional third. I checked the earlier projects against the postings, and changed them so that you build fewer.

| Project | Proves | Hours | When |
| --- | --- | --- | --- |
| 1. [Card dispute assistant](#project-1-card-dispute-assistant) | Generative AI, RAG, an agent, SQL, LLM evaluation, APIs, Docker, AWS | 65 | 2 Jan – 28 Mar |
| 1, [part 2](#project-1-part-2-fine-tuning) | Fine-tuning, PyTorch, transformers | 7.5 | 12 – 25 Jul |
| 2. [Quick-commerce demand forecast](#project-2-quick-commerce-demand-forecast) | SQL, machine learning, PyTorch, statistics, A/B test design, Spark, MLflow, Docker, AWS, release, monitoring, retraining, a dashboard, Airflow and Kubernetes at a basic level | 75 | 3 Apr – 11 Jul |
| 3. [Data analyst agent](#extra-5-sql-agent), optional | Deeper agent work, on Project 2's database | 45 | After July |

**What changed on 27 December, and why**

| Project | Decision | Reason |
| --- | --- | --- |
| Drug label assistant | Same build, new data: card disputes | It fits fintech, and its complaints table gives the agent real SQL work. Drug labels had neither |
| Demand forecast | Kept, and made complete | It covers the most skills in one build, on real public data. It was missing experiment tracking, retraining, a release step and an experiment |
| SQL agent | Kept as the third project, now on Project 2's data | You reuse work instead of starting again |
| The other six extras | Optional | None covers as many skills as these. Do one only if a job you want needs it |

**What changed on 28 December:** the skills that still had no project now sit inside these two, and each project has four or more GitHub projects to learn from.

**Skills for more senior jobs** wait for the [three projects in the longer plan](data_science_job_plan.md#projects-after-the-hyderabad-plan). Finish this plan first.

**Ideas I compared and left out**

- **Credit default or churn model:** useful skills, but very common as portfolio projects, and small data gives you little to run in production.
- **Payment fraud model:** the best fit for a bank's fraud team, but the open data is simulated. It stays as [Extra 6](#extra-6-payment-fraud-model).
- **Product recommender:** a good e-commerce project, but few of the postings ask for ranking.

**Already in your repos:** projects P5, P6, P7 and P12 in your [GenAI book](https://github.com/DhyanendraSinghSikarwar/genai_book/blob/main/genai_job_ready/PLAN.md) are the same kind of build as Project 1. Project 1 counts for all four, so use their pages as guides and don't build them separately.

## Which project covers which skill

**The two core projects cover every skill in the postings table except DSA, which the [DSA basics](practice_sessions/06_DSA_basics.md) cover.** ● means it is a main part, ○ means you use it lightly. P1 and P2 are the core projects, and E1 to E7 are the optional extras.

| Skill | P1 | P2 | E1 | E2 | E3 | E4 | E5 | E6 | E7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Python, clean and tested | ● | ● | ○ | ○ | ○ | ○ | ● | ● | ● |
| Generative AI and RAG | ● | | | | | | ○ | | |
| Agents | ● | | | | | | ● | | |
| LLM evaluation | ● | | | | | | ● | | |
| SQL | ● | ● | | ● | | ○ | ● | ○ | |
| pandas | ○ | ● | ○ | ● | ○ | ○ | | ● | ○ |
| Machine learning | | ● | ● | | ○ | | | ● | ● |
| Deep learning (PyTorch) | ● | ○ | | | | | | | ● |
| Fine-tuning a small language model | ● | | | | | | | | |
| Statistics | | ● | ○ | | ● | | | | |
| A/B testing | | ● | | | ● | | | | |
| Time series | | ● | | | | | | | |
| APIs, Docker and AWS | ● | ● | | | | | ● | | |
| CI/CD | ● | ● | | | | | ● | | |
| Experiment tracking and model versions (MLflow) | | ● | | | | | | | |
| Monitoring | ● | ● | | | | | | ● | |
| Drift and retraining | | ● | | | | | | ○ | |
| Spark | | ○ | | | | ● | | | |
| Dashboard (Power BI or Streamlit) | | ● | | ● | | | | | |
| Airflow and Kubernetes | | ○ | | | | | | | |
| Optimisation | | ○ | | | | | | | |
| ML system design, on one page | ● | ● | | | | | ○ | | |
| **Fintech:** disputes, rules and complaints | ● | | | | | | | | |
| **Fintech:** fraud and rare events | | | ○ | | | | | ● | |
| **Fintech:** credit risk, reason codes, fairness | | | ● | | | | | ○ | |
| **E-commerce:** stock and waste decisions | | ● | | | | | | | |
| **E-commerce:** ranking and recommendations | | | | | | | | | ● |
| **E-commerce:** customer behaviour and retention | | | | ● | ○ | | | | ○ |

### Explain each skill from your projects

If you can answer the last column aloud, without notes, you are ready for that skill.

| Skill | Where you build it | Explain this in the interview |
| --- | --- | --- |
| Python and tests | Step 1 of Project 1, then every step | How a test stopped a mistake from going live |
| SQL and pandas | Project 1, step 3. Project 2, steps 1 and 3 | How a window function builds "sales in the last 7 days" without seeing the future |
| Statistics and A/B testing | Project 2, steps 6 and 11b | How many stores you need, and why a false alarm rate near 5% is right |
| Machine learning | Project 2, steps 2 to 6 | Why the model beats last week's sales, and where it doesn't |
| Time series | Project 2, step 4 | Why you test on later dates and never on a random split |
| Deep learning and PyTorch | Project 2, step 6b. Project 1, part 2 | What a training loop does, and when a small model is not worth it |
| RAG | Project 1, steps 3 to 8 | Why keyword and embedding search together beat either one |
| Agents | Project 1, step 16 | What the agent may do alone, and what stops it |
| LLM evaluation | Project 1, steps 9 to 12 | How your 50 questions prove that a change helped |
| Fine-tuning | Project 1, part 2 | When to fine-tune, when RAG is enough, and when a simple model wins |
| APIs and Docker | Project 1, steps 1 and 13. Project 2, steps 7 and 8 | What is inside your container, and why |
| AWS | Project 1, steps 14 and 15. Project 2, step 9 | Why Lambda, what it costs, and when you would leave it |
| CI/CD and MLflow | Project 2, steps 4b and 10b | How a change reaches the live link, and how you go back |
| Monitoring, drift and retraining | Project 1, step 15. Project 2, step 10 | What raises an alarm, and who decides on the new model |
| Spark | Project 2, step 4a | What a partition and a shuffle are, and when pandas is enough |
| Dashboard | Project 2, step 11c | Which decision the store manager makes from it |
| Airflow and Kubernetes | Project 2, steps 14 and 15 | Why your project doesn't need them, and at what size it would |
| Optimisation | Project 2, step 16 | What you maximise, and which limit costs the most |
| ML system design | The one-page README of each project | The whole path from data to decision, in five minutes |
| Business cases and stories | Both READMEs, and your [case studies](../ml_industry_case_studies) | The result in waste, sales or hours, not in model scores |

### What a project can't honestly cover

| Gap | Who asks | What to do |
| --- | --- | --- |
| DSA | Amazon, and online tests elsewhere | The [DSA basics](practice_sessions/06_DSA_basics.md) for an easy test. Amazon needs the longer plan |
| Leading people | Senior interviews | Only work can show this. Write it up as a work story |
| Running a system for many real users | Senior interviews | Say what your project had: test traffic, one alarm set off on purpose, one release undone |
| A test on real customers | Consumer companies | Project 2 designs a store test and checks it on real data, but nobody receives a treatment. Say so. [Extra 3](#extra-3-did-the-ad-work) uses a real one |
| Airflow, Kubernetes and Spark at a large size | A few of these postings | You will have used each one on your own computer. Say "basic", never "experienced" |
| Snowflake | JPMorgan's analytics role and Blue Yonder | Your SQL carries over. Say you haven't used it |
| SAS | Some JPMorgan and Synchrony analytics roles, beside Python | Skip it. Apply where Python is accepted |

## Pitch it at 5 to 6 years

At this level the model is the easy part. Interviewers look for judgement, so each project needs these on one page in its README:

1. **The decision:** who acts on the output, and what they do differently.
2. **The baseline:** what a simple rule achieves, and whether your model is worth its extra cost.
3. **Two choices you rejected,** with the numbers behind them.
4. **The result in business terms:** waste, loss, sales or hours, with your assumptions written down.
5. **What breaks it:** drift, bad inputs, missing data, and the check that catches each one.
6. **The release plan:** test on a small share first, what would make you roll back, and who gets told.
7. **What you would hand to a junior,** and what you would review yourself.

Don't present a project as job experience. Say that you built it to show a skill, then connect it to a decision you made at work.

## Learn from GitHub, then build your own

Projects 1, 2 and the optional third have four or more GitHub projects worth studying. The other extras have two or three. They are there to show what good looks like. Yours should use different data, or answer a different question.

1. Read the README, and write down what a busy interviewer would remember.
2. Run it if you can. Note what broke.
3. Close it, then write your own version from your own notes.
4. Add one thing it doesn't do.

- **No licence means no copying.** You can read it, but the code stays the author's. With a licence such as MIT or Apache, credit what you reuse.
- **How I chose them:** each list mixes well-known projects, which show how good code is laid out, with small finished ones close to yours. Many of the small ones are new and have few or no stars, so I chose them for how complete they are.
- **Start with the first one in each table,** and use the others for the part named beside them. Reading all of them first would cost you a month.
- **What I checked:** I read each README in December 2026. For the two core projects and Extra 5, I also downloaded the code and looked at its files, tests, licence and last change. Star counts are from pages saved between October and December 2026. I didn't run any of it or repeat the results.

<a id="project-1-drug-label-assistant"></a>

## Project 1: card dispute assistant

**The problem:** a card customer writes "I was charged twice". A bank's support team must find the right rule, know the deadline and reply correctly. The assistant finds the rule, checks how common the problem is, and drafts a reply with its sources. A person approves it.

**The decision it helps:** what the bank owes this customer, by which date, and under which rule. For example, a US card customer has 60 days from the first statement to report a billing error, and the bank has 30 days to acknowledge it ([the rule](https://www.law.cornell.edu/cfr/text/12/1026.13)). Answers like these can be checked exactly, which makes testing honest.

**Why US rules:** many finance centres in Hyderabad serve US customers, and the rules come as clean text. The build is the same for Indian rules, as [project P5](https://github.com/DhyanendraSinghSikarwar/genai_book/blob/main/genai_job_ready/05_rag/project_P5.md) in your GenAI book shows, but that data needs more cleaning and has no complaints table.

| Data | What it is | Terms |
| --- | --- | --- |
| [Regulation Z](https://www.ecfr.gov/current/title-12/chapter-X/part-1026) for credit cards, and Regulation E (part 1005) for debit cards and transfers | The rules, by section, from the US government's [free service](https://www.ecfr.gov/reader-aids/ecfr-developer-resources). No key needed | US federal regulations. I found no licence text on the page, so link to the source and note the date |
| [Consumer complaints](https://www.consumerfinance.gov/data-research/consumer-complaints/) from the US consumer finance regulator | Product, issue, company, date and response, for SQL | Its page says the data is free for anyone to use, analyse and build on |
| [Complaint texts, by month](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/) | What customers wrote, up to August 2026. New texts are no longer published, so save one month now | Same source. The page states no separate terms |

Complaints show what people reported, not what was proved, and they are not a fair sample of all customers. Write that in your README, and don't rank companies with them.

```mermaid
flowchart LR
  Q[Customer message] --> A[Agent, limited steps]
  A --> R[Search the rules]
  A --> S[Read-only SQL on complaints]
  R --> D[Draft reply with sources]
  S --> D
  D --> H[A person approves]
```

| Step | Week | What to do | Hours | Done when |
| --- | --- | --- | --- | --- |
| 1 | 1 | Create the repo and a FastAPI app with one route and two tests, run on every push | 4 | The tests pass on your computer and on GitHub |
| 2 | 1 | Download the two rule sets and one month of complaints, and save them | 4 | The files are saved, and the README gives each source and date |
| 3 | 2 | Split the rules by section, and load the card complaints into an SQL table | 5 | Each piece keeps its section number, and you answered five questions with your own SQL |
| 4 | 3 | Write 10 sample questions with the right section for each | 3 | You checked all 10 by hand |
| 5 | 3 | Build keyword search as a baseline | 2 | You know how often the right section is in the top 5 |
| 6 | 4 | Add embedding search, then combine the two | 5 | It beats keyword search on the 10 questions |
| 7 | 5 | Answer only from the sections found, and name the source | 5 | Every answer shows its section number |
| 8 | 6 | Refuse when the rules have no answer, and hide card numbers in the input | 3 | It says "not in these rules" instead of guessing |
| 9 | 7 | Write 40 test questions, 10 with no answer in the rules | 5 | Each has an expected answer and section |
| 10 | 7 | Write a scoring script | 3 | One command gives the first scores |
| 11 | 8 | Read every failure, group them, and fix the two largest groups | 4 | You can name the main causes |
| 12 | 8 | Score again after each change | 2 | A table shows what helped and what didn't |
| 13 | 9 | Write the Dockerfile | 3 | It runs from the container on your computer |
| 14 | 10 | Set a budget alert, then deploy on AWS Lambda | 5 | A public link answers a question |
| 15 | 11 | Log cost and time per question, with an alarm on errors | 3 | One dashboard shows all three |
| 16 | 12 | Add the agent: it chooses rule search or read-only SQL, drafts a reply and waits for approval | 7 | It passes 10 new test questions that need the complaints table, and stops after five steps |
| 17 | 12 | Write the README, a diagram and a 2-minute demo | 2 | A stranger can follow it |

**Put on the page:** "A learning project. Not legal advice."

**If you fall behind,** the live link in step 14 comes first. The agent can move into early April, but keep it, because half of the postings ask for agents.

**Start from**

| Link | Use it for |
| --- | --- |
| [Free rules service](https://www.ecfr.gov/reader-aids/ecfr-developer-resources/rest-api-interactive-documentation) | Downloading one part of the rules as XML |
| [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) | The guide, step by step |
| [Build a RAG agent with LangGraph](https://docs.langchain.com/oss/python/langgraph/agentic-rag) | Step 16 |

**Learn from these GitHub projects**

| Project | What it really contains | Last change and licence | What yours should do differently |
| --- | --- | --- | --- |
| [RegRAG](https://github.com/djmoore-projects/regrag) | **Start here.** The same two rule sets, done very well: search with section numbers, 54 checked questions, a table showing what each change gained, refusals, tracing and Docker. It also writes down its own limits | Oct 2026. 11 commits. MIT | It only searches rules, and its scores for full answers are still missing. Yours adds complaints in SQL, an agent, a person approving, full answer scores and a live link on AWS |
| [Agent service toolkit](https://github.com/JoshuaC215/agent-service-toolkit) | About 4,600 stars. How to run LangGraph agents as a real service: FastAPI, a chat page, saved conversations, waiting for a person, Docker, 28 test files and tests on every push | Dec 2026, still active. MIT | It is a starter kit with no business problem and no test questions. Learn its layout for steps 1, 13 and 16 |
| [Production agentic RAG course](https://github.com/jamwithai/production-agentic-rag-course) | About 10,000 stars. Keyword search first, then combined search, tracing and an agent, with 16 test files, Docker and Airflow | Apr 2026. MIT | It searches research papers on your own computer. Yours is public and solves a bank's problem |
| [Clearline](https://github.com/Attila-Hartmann/clearline) | The best to learn agent safety from: read-only tools, a person approves every reply, and a release is blocked when test scores drop. 31 test cases and a live demo | Nov 2026. 5 commits. No licence, so read it, don't copy | Its bank and customers are made up. Yours uses real rules and real complaints |
| [Complaint resolution assistant](https://github.com/nebullii/complaint-resolution-agent) | The closest in idea, on the same rules and complaints: an agent with a person approving, an audit log and four test files. A simple model beats an LLM at sorting complaints, and it says so. No Dockerfile | Oct 2026. 4 commits. No licence, so read it, don't copy | It tests search on only 15 questions. Yours has 50, an SQL tool, refusals and a live link |

RegRAG is very close to your project, so close it before you write your own. It had one star and Clearline had none when I looked. I chose them for what the code does. None of these five runs on AWS, so for step 14 use [AWS's own FastAPI example](https://github.com/aws/aws-lambda-web-adapter/blob/main/examples/fastapi/README.md).

**What the finished project must show**

- A live link, and a README with a diagram and a 2-minute demo
- Scores before and after your changes: right section found, answers supported by the source, correct refusals, right tool chosen
- Cost and response time per question
- Two failures you found, and what you did about them

**CV line to fill in**

> Built and deployed an agent that answers card dispute questions from ____ sections of US banking rules and ____ public complaints, with sources and human approval. Raised correct answers from ____% to ____% on a 50-question test set, at ____ seconds and ____ per question. (Python, SQL, FastAPI, LangGraph, Docker, AWS)

**Likely interview questions**

1. Why did you split the rules by section, and not every 500 words?
2. When did keyword search beat embeddings, and why?
3. How do you know an answer is right? Show one it got wrong.
4. How does the agent choose between search and SQL, and what stops it from looping?
5. What stops it from changing data, or from obeying an instruction hidden in a complaint?
6. What does one question cost, and how would you halve that?
7. A rule changes tomorrow. What happens to your answers?

<a id="project-1-part-2-fine-tuning"></a>

### Project 1, part 2: fine-tuning

Do this after Project 2, in weeks 28 and 29. It adds one feature: sort each complaint by type before the agent sees it. Few of these postings ask for fine-tuning, so it comes after you start applying. It is also your main PyTorch work. Use the complaint texts you saved in step 2.

| Step | Week | What to do | Hours | Done when |
| --- | --- | --- | --- | --- |
| 18 | 28 | Sort complaint texts into five to seven types, using the regulator's own names. Split by date, then score TF-IDF with logistic regression, and an LLM with a good prompt | 2.5 | One table shows quality, cost and speed for both |
| 19 | 28 | Fine-tune a small transformer in PyTorch, such as DistilBERT, on a free online GPU | 2.5 | You can explain the training loop, and show where it stopped improving |
| 20 | 29 | Compare all three on the same later complaints, then use the winner in the assistant | 2.5 | You can say which one you would run, and why, even if the simplest wins |

Customers choose these types themselves, so some are wrong. Read 50 by hand before you trust a score.

**Start from:** [the Hugging Face guide to text classification](https://huggingface.co/docs/transformers/tasks/sequence_classification), which fine-tunes DistilBERT step by step.

**Learn from these GitHub projects**

| Project | What it really contains | Last change and licence | What yours should do differently |
| --- | --- | --- | --- |
| [Made With ML](https://github.com/GokuMohandas/Made-With-ML) | About 50,000 stars. Fine-tunes a transformer for text sorting in PyTorch, then tunes, tracks, tests and serves it. Its tests for data, code and model behaviour are the best part | Mar 2026. MIT | It trains across several machines. One free GPU is enough for yours |
| [Text classifier API](https://github.com/tracy-ml/text-classifier-api) | Small and easy to read: TF-IDF against DistilBERT behind one API, with Docker and tests on every push | Jan 2026. 4 commits. Its README says MIT, but the licence file is missing | It sorts news. Yours sorts real complaints, and compares cost |

The complaint resolution assistant above has a fine-tuning notebook on the same data too, but its result is still blank.

> Fine-tuned a small transformer on ____ bank complaints. Scored ____ F1 against ____ for TF-IDF and ____ for an LLM, at ____ of the LLM's cost per text. (PyTorch, Hugging Face)

**Likely interview questions:** When would you fine-tune and not use RAG? How did you know it was overfitting? What would change if you used LoRA on a larger model?

## Project 2: quick-commerce demand forecast

**The problem:** a quick-commerce store orders fresh food every day. Too little means lost sales, and too much means waste. Predict daily demand for each item and store, correct for the hours when it was sold out, and turn that into an order. This uses your machine learning strength on the kind of problem Swiggy and Flipkart write about.

**Data:** [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), from an online fresh grocery company in China. The [paper](https://arxiv.org/html/2505.16319v2) explains it.

| Checked | Result |
| --- | --- |
| Size | 50,000 store and product pairs, 898 stores, 18 cities, 115 MB |
| Period | About 90 days, 28 March to 25 June 2024 |
| Includes | Hourly sales and stock status, discounts, holidays, weather |
| Licence | CC BY 4.0: you can use and share it if you credit the source |

**Why not Instacart:** its data has no calendar dates and no prices, so it can't support a real demand forecast. The official download link I found is dead, and I couldn't confirm the terms of the copies. For a product recommender, see [Extra 7](#extra-7-product-recommender).

**The point to make in interviews:** when an item is sold out, sales show zero but demand isn't zero. A model trained on raw sales orders too little. In the paper, correcting for this cut one model's error from 31.75% to 29.02% and removed nearly all of its bias.

```mermaid
flowchart LR
  D[Sales and stock data] --> S[SQL features]
  S --> T[Train and test on later dates]
  T --> M[MLflow: runs and versions]
  M --> A[FastAPI on AWS]
  A --> F[7-day forecast and order]
  W[Weekly job: check data and drift] --> T
  W -->|new model must win| M
```

| Step | Week | What to do | Hours | Done when |
| --- | --- | --- | --- | --- |
| 1 | 13 | Load the data into an SQL database, pick one city, and measure with SQL how often items sell out | 3 | You have one page of findings, with the queries saved |
| 2 | 14 | Forecast "same as this day last week" on later dates | 3 | You have a baseline error and bias |
| 3 | 15 | Build features with SQL window functions and pandas: past sales, averages, discount, holidays, weather | 5 | A test proves that no feature uses the future |
| 4 | 15 | Train LightGBM, testing on several later date ranges | 4 | It beats the baseline |
| 4a | 16 | Build the same features again in PySpark, on your computer or on Databricks' free edition | 5 | They match the pandas version on every row, and you can say why one step was slow |
| 4b | 17 | Track every run with MLflow, and save the chosen model with a version number | 4 | You can name the live version, and the run it came from |
| 5 | 18 | Estimate demand for sold-out hours from similar hours in stock | 4 | You can explain the method in two sentences |
| 6 | 19 | Train again and compare, on days that were fully in stock | 3 | Error and bias, before and after |
| 6b | 19 | Try one small PyTorch model on the same dates | 3 | You can say whether it is worth its extra cost |
| 7 | 20 | Serve the live version with FastAPI, with tests | 4 | One request returns a 7-day forecast |
| 8 | 20 | Write the Dockerfile | 2 | It runs from the container |
| 9 | 21 | Deploy on AWS Lambda | 3 | A public link returns a forecast |
| 10 | 22 | Write a weekly job that checks new data and drift, retrains, and changes the model only if the new one wins | 6 | It catches a change you make on purpose, and it refuses a worse model |
| 10b | 23 | Release by itself: every push that passes the tests builds the container and deploys it | 3 | You went back to the last version in one step |
| 11 | 23 | Turn the forecast into an order quantity, with waste and lost sales | 3 | Your assumptions are written down |
| 11b | 24 | Design a store test for the new orders: which stores, how many and for how long | 5 | On past data with no change, your test raises a false alarm about 5% of the time |
| 11c | 25 | Build one dashboard page for the store manager, in Streamlit or Power BI: tomorrow's order, expected waste, and where the forecast was wrong last week | 2.5 | Someone else can name tomorrow's order in ten seconds |
| 12 | 26 | Write the README, a chart and a 2-minute demo | 3 | It states the 90-day limit |
| 13 | 26 | Fix the weak spots that interviews showed, in both projects | 2 | Both links work and both READMEs are current |
| 14 | 26 | Run the weekly job as an Airflow pipeline on your computer, with Docker | 2.5 | One failed task retries by itself, and a failed data check stops the rest |
| 15 | 27 | Run your container on a small Kubernetes cluster on your computer | 2.5 | You stop one copy, and it comes back without you |
| 16 | 27 | Split a limited delivery van between items, with a linear programme | 2.5 | It earns more than sharing the space equally, and you can say what one more crate is worth |

- **Keep the last four weeks aside.** Feed them to the weekly job one at a time, as if they were new. That is how you test retraining without a live shop.
- **Tests run on every push from step 1,** as in Project 1.
- **Steps 14 to 16 are a first look,** so that you can explain these tools from use. On the CV write "basic" beside Airflow and Kubernetes. The live project keeps its simpler weekly job, and knowing why is a good answer in itself.
- **If you fall behind,** steps 14 to 16 can wait. Spark and the dashboard can't, because 7 of the 24 postings ask for each.
- **Say the limit openly:** 90 days can't show yearly patterns such as festivals.
- **Read first:** your own case studies on [demand forecasting](../ml_industry_case_studies/qcommerce/05_qcommerce_demand_forecasting.md), [stock-outs](../ml_industry_case_studies/qcommerce/08_qcommerce_stockout_phantom_inventory.md) and [reordering](../ml_industry_case_studies/qcommerce/36_qcommerce_replenishment_reorder_optimisation.md).

**Start from**

| Link | Use it for |
| --- | --- |
| [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K) | The data. It loads in three lines of Python |
| [DuckDB in Python](https://duckdb.org/docs/2.0/clients/python/overview) | Running SQL on it, on your computer |
| [MLForecast walkthrough](https://nixtlaverse.nixtla.io/mlforecast/docs/getting-started/end_to_end_walkthrough.html) | The guide, from features to testing on past dates |
| [PySpark DataFrame quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html), and [Databricks' free edition](https://docs.databricks.com/aws/en/getting-started/free-edition) | Step 4a |
| [MLflow model registry tutorial](https://mlflow.org/docs/latest/ml/model-registry/tutorial/) | Step 4b |
| [Release to Lambda from GitHub](https://docs.aws.amazon.com/lambda/latest/dg/deploying-github-actions.html) | Step 10b |
| [Testing by area and time, DoorDash](https://careersatdoordash.com/blog/switchback-tests-and-randomized-experimentation-under-network-effects-at-doordash/) | Step 11b |
| [Streamlit's first app](https://docs.streamlit.io/get-started/tutorials/create-an-app) | Step 11c |
| [Airflow in Docker](https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/index.html). It needs at least 4 GB of free memory | Step 14 |
| [kind quick start](https://kind.sigs.k8s.io/docs/user/quick-start/), a Kubernetes cluster inside Docker | Step 15 |
| [Linear programming with OR-Tools](https://developers.google.com/optimization/lp/lp_example) | Step 16 |
| [Dataset owner's baseline](https://github.com/Dingdong-Inc/frn-50k-baseline) (Apache 2.0) | How the owners recover hidden demand, for step 5 |

**Learn from these GitHub projects**

| Project | What it really contains | Last change and licence | What yours should do differently |
| --- | --- | --- | --- |
| [Retail demand forecasting, end to end](https://github.com/parikshit-airex-lab/retail-demand-forecasting) | **Start here.** The best example of the whole path: data checks, features in pandas, Spark and SQL that match, MLflow versions, an API, Docker, weekly retraining with Airflow, drift reports and 40 tests, by its own count | Dec 2026. 18 commits. No licence, so read it, don't copy | Its data is clean and made for a contest. Yours handles sold-out items, runs on AWS and has a store test |
| [Sales forecast MLOps at scale](https://github.com/jomariya23156/sales-forecast-mlops-at-scale) | About 90 stars. Store sales with Airflow, Spark, MLflow, FastAPI, a Streamlit page and Kubernetes, with a demo video. The one to open for steps 14 and 15 | Apr 2024. MIT | It has almost no tests, and its author calls it "quite large and heavy". Yours is small enough to explain fully |
| [Energy forecasting, 7 lessons](https://github.com/iusztinpaul/energy-forecasting) | About 900 stars. A course that builds a daily forecast in separate pipelines, with data checks, an API, a forecast page, a monitoring page and automatic release | Apr 2024. MIT | It has no test files and runs on Google Cloud. Yours has tests and runs on AWS |
| [Retail forecast project](https://github.com/Bhuvaneshwari-bhu/retail-forecast-project) | The closest to your tools: LightGBM, MLflow, AWS Lambda, and a scheduled GitHub job that checks drift, retrains and keeps the better model | Its job still runs daily, Dec 2026. No licence, so read it, don't copy | It has no tests, and its log shows a retrain every day on the same saved data. Yours should retrain only when it needs to |
| [Retail sales and demand forecasting](https://github.com/Ugoddy/Retail-Demand-Forecasting) | The best business story: results in stock and lost sales, a clear README and a live dashboard on AWS. The one to open for step 11c | Dec 2026. 6 commits. No licence, so read it, don't copy | It has one test file and no model API. Yours adds both, and the store test |

The two from 2024 use older versions of their tools, so learn the design from them and take the commands from the current guides above. The last two had no stars when I looked, and I couldn't read the count for the first.

**What the finished project must show**

- A live link, and a README with one chart of forecast against actual sales
- Error and bias for the baseline, your model, and your model after the stock-out correction
- Testing on later dates only, never a random split
- A record of one retraining that was accepted and one that was refused
- What the result would mean for waste and lost sales, with your assumptions written down
- One dashboard page, and a note on what you would change for 100 times more data

**CV line to fill in**

> Built and deployed a daily demand forecast for ____ store and product pairs in quick commerce. Cut error from ____% to ____% against a same-day-last-week baseline, and bias from ____% to ____% by correcting for stock-outs. Retrains weekly and releases only a better model. (Python, SQL, PySpark, LightGBM, MLflow, FastAPI, Docker, GitHub Actions, AWS, Streamlit)

**Likely interview questions**

1. An item sold zero yesterday. Was demand zero?
2. How did you make sure no feature saw the future?
3. Why LightGBM and not a neural network? What did your PyTorch model show?
4. The error is fine but the bias is high. What happens in the store?
5. When do you retrain, and who decides that the new model goes live?
6. The forecast is wrong on Monday morning. How do you find out, and how do you go back?
7. Why test by store and not by customer? How many stores do you need?
8. When would you move these features from pandas to Spark? What was slow, and why?
9. Why does your weekly job not need Airflow or Kubernetes? When would it?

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

The weekly job runs on GitHub, not on AWS. GitHub's own machines are free for public repos, so keep the project public.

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

**You don't need these to apply.** The two core projects use every technical skill that these postings ask for often. Pick one only when a job you want needs that skill, or when you are ready for a third project, which is Extra 5.

| Extra | Project | Skill it proves | Domain | Hours |
| --- | --- | --- | --- | --- |
| 1 | Credit default model | Credit risk, cost-based cut-offs, fairness | Fintech | 16 |
| 2 | Retail sales analysis | SQL, pandas and a dashboard | E-commerce, and any role with a SQL round | 12 |
| 3 | Did the ad work? | Statistics and experiments | E-commerce | 14 |
| 4 | Features with Spark | PySpark | Both | 10 |
| 5 | SQL agent, the optional third project | AI agents, in depth | Both | 45 |
| 6 | Payment fraud model | Rare events, alerts and drift | Fintech | 16 |
| 7 | Product recommender | Ranking, recommendations and PyTorch | E-commerce | 20 |

**Check your repo first.** Its projects folder already has code for a credit scorecard (project 01), churn and offer testing (project 07) and a product recommender (project 06). If you can explain every choice in one of them, deploying and polishing it is faster than starting extras 1, 3 or 7 again.

### Extra 1: credit default model

- **Data:** [Default of credit card clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), 30,000 customers, CC BY 4.0.
- **Guide:** [Choosing a cut-off by business cost](https://scikit-learn.org/stable/auto_examples/model_selection/plot_cost_sensitive_learning.html), and [Book 1, Part 3](../interviews/Book1_DS_ML/Book1_DS_ML_Part03.md).
- **Steps:** logistic regression baseline, boosted trees, calibration, a cut-off chosen by cost, then a fairness check by age and gender.
- **Done when:** you can say what the chosen cut-off saves compared with 0.5, and why.
- **Good for:** DBS, Synchrony, JPMorgan's analytics roles and credit bureaus.

**Learn from these GitHub projects**

| Project | Why it is worth studying | Licence | What yours should add |
| --- | --- | --- | --- |
| [Credit risk scoring](https://github.com/Sudeepcpc/credit-risk-scoring) | Same data, taken all the way: a cost-based cut-off, reasons for each decision, fairness, drift, an API and automatic tests | None stated | A comparison with a simple points scorecard |
| [OptBinning](https://github.com/guillermo-navas-palencia/optbinning) | About 540 stars. A tested library for the points scorecards banks use | Apache 2.0 | Your own scorecard built with it, and what it loses against boosted trees |

> Built a credit default model on ____ customers. Choosing the cut-off by cost cut expected loss by ____% against the default cut-off. (Python, scikit-learn, LightGBM)

### Extra 2: retail sales analysis

- **Data:** [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), about 1.07 million sales lines over two years, CC BY 4.0.
- **Guide:** [Book 3, Part 6](../interviews/Book3_SQL/Book3_SQL_Part06.md) for retention, and [DuckDB in Python](https://duckdb.org/docs/2.0/clients/python/overview) to run SQL on your computer.
- **Steps:** clean cancellations, monthly retention by joining month, repeat purchase rate, top products by window function, then one dashboard page.
- **Done when:** ten saved queries answer ten business questions, and the page leads with one recommendation.
- **Good for:** any role with a live SQL round, and e-commerce analytics.

**Learn from these GitHub projects**

| Project | Why it is worth studying | Licence | What yours should add |
| --- | --- | --- | --- |
| [E-commerce analytics with dbt](https://github.com/dhia-sa/ecommerce-analytics-dbt) | Clean tables built in SQL with 66 data tests, a dashboard and automatic checks | None stated | Fewer tables, and one clear recommendation on the first page |
| [Intermediate SQL project](https://github.com/lukebarousse/Int_SQL_Project), by a SQL teacher | Three business questions, one page each. A good model for a short README | None stated | Real data. It uses a sample company, and doesn't say how its charts were checked |

> Analysed ____ sales lines in SQL to find why ____. Showed that ____% of first-time buyers return within ____ days, and recommended ____. (SQL, pandas, Power BI)

### Extra 3: did the ad work?

- **Data:** [Criteo uplift data](https://huggingface.co/datasets/criteo/criteo-uplift), about 14 million users from randomised ad tests. Its licence is for non-commercial use, which covers a portfolio. Start with a 1 million row sample.
- **Guide:** [Randomised experiments](https://matheusfacure.github.io/python-causality-handbook/02-Randomised-Experiments.html) and [evaluating causal models](https://matheusfacure.github.io/python-causality-handbook/19-Evaluating-Causal-Models.html).
- **Steps:** check the groups match, measure the effect with an interval, work out the sample size needed, then test who responds most.
- **Done when:** a one-page note says whether to run the ad, for whom, and how sure you are.
- **Good for:** e-commerce and consumer companies, plus Roche, Syneos Health, Cohere Health and Amgen.

**Learn from these GitHub projects**

| Project | Why it is worth studying | Licence | What yours should add |
| --- | --- | --- | --- |
| [Experimentation lab](https://github.com/DGskywalker/experimentation-lab) | The best model for this extra: checks the groups, sizes the test, shows why early peeking misleads, then decides whether to launch | None stated | A decision note for one manager, on one page |
| [Uplift modeling](https://github.com/soundaryaXai/uplift-modeling) | Tests who responds on two datasets, with intervals, and reports openly where nothing worked | MIT | What targeting saves in ad spend |

> Analysed a randomised ad test on ____ users. Measured a lift of ____ (95% interval ____ to ____), and showed that targeting the top ____% keeps ____% of the gain. (Python, statistics)

### Extra 4: features with Spark

**Project 2's step 4a is the short version of this.** Do the full one only for a job that leads with Spark or Databricks.

- **Data:** the same [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), 4.85 million rows, so you already know it.
- **Guide:** [PySpark DataFrame quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html) and [Spark SQL](https://spark.apache.org/docs/latest/sql-getting-started.html).
- **Steps:** rebuild Project 2's features in PySpark on your computer, check that they match pandas, then time both.
- **Done when:** both versions match, and you can explain partitions and why one step was slow.
- **Where to run it:** your computer is enough. To put Databricks on the CV too, repeat it on the [free edition](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations), which is for non-commercial use and has daily limits.
- **Good for:** DBS, SEI, Synchrony, Advance Auto Parts and Amgen.

**Learn from these GitHub projects**

| Project | Why it is worth studying | Licence | What yours should add |
| --- | --- | --- | --- |
| [PySpark example project](https://github.com/AlexIoannides/pyspark-example-project) | About 2,100 stars. How to lay out and test a Spark job. No longer updated since August 2026 | None seen | A speed comparison with pandas |
| [Many model forecasting](https://github.com/databricks-industry-solutions/many-model-forecasting) | The next step up: Spark used to train many models | Databricks' own licence | A small version you can explain fully |

> Rebuilt a feature pipeline for ____ million rows in PySpark, cutting run time from ____ to ____ minutes. (PySpark, Spark SQL)

### Extra 5: SQL agent

This is the optional third project: a data analyst agent. A store manager asks a question in plain English, and the agent writes the SQL, runs it, and shows the answer with the query.

- **Data:** Project 2's database, so you start with tables you know. Then [BIRD Mini-Dev](https://github.com/bird-bench/mini_dev), 500 questions over 11 databases with correct answers, CC BY-SA 4.0, to compare with others.
- **Guide:** [Build a SQL agent](https://docs.langchain.com/oss/python/langchain/sql-agent), and the Uber and Swiggy posts below.
- **Steps:**
  1. Write 40 questions with correct SQL, and score one plain prompt as the baseline.
  2. Let it find the right tables first, then add tools to list tables, read columns and run a query.
  3. Make it read only, with a row limit, a time limit and a cost limit.
  4. Repair failed queries, and stop after three tries. Ask back when a question is unclear.
  5. Score every version on the same questions, then add the API, Docker and release from Project 2.
- **Done when:** you have a score for each version, it can't change any data, and it stops at its cost limit.
- **Good for:** JPMorgan's applied AI role, and Koantek, which asks for this directly. It is also the agent project in the longer plan's weeks 25–30.

**Learn from these GitHub projects**

| Project | What it really contains | Last change and licence | What yours should do differently |
| --- | --- | --- | --- |
| [SQL agent evaluation](https://github.com/oladri-renuka/sql-agent-eval) | Tests every change on 1,534 questions, and checks whether the gain is real. Its score rose only from 63.6% to 66.6%, and it says so. Docker and tests on every push | Oct 2026. 1 commit. No licence, so read it, don't copy | Your own business tables, and cost per correct answer |
| [WrenAI](https://github.com/Canner/WrenAI) | About 18,500 stars. A full product: it keeps the meaning of each business number in files, so that agents write the right SQL. Read how it describes tables and measures | Dec 2026, updated daily. Several licences, by folder | It is far too large to copy. Take one idea: write down what each column means |
| [Vanna](https://github.com/vanna-ai/vanna) | About 23,800 stars. A well-known text-to-SQL library with limits by user, an activity log and a chat page | Feb 2026. MIT. Closed to changes since March 2026 | Learn the design, and don't build on it, because nobody maintains it now |
| [Semantic text-to-SQL agent](https://github.com/kolihhan/semantic-text2sql-agent) | Checks each query before it runs, repairs it within a fixed limit, and reads only. 27 test files and an offline demo | Nov 2026. No licence for the whole project, so read it, don't copy | A list of questions it should refuse, and a live link |

> Built an agent that turns questions into SQL. Raised correct answers from ____% to ____% on ____ questions, at ____ per question. (Python, LangGraph, SQL)

**Likely interview questions:** How do you know the SQL is right when it runs without an error? What stops an expensive query? When would a dashboard be better than this agent?

### Extra 6: payment fraud model

- **Data:** the [simulated card payments](https://fraud-detection-handbook.github.io/fraud-detection-handbook/Chapter_3_GettingStarted/SimulatedDataset.html) from the free Fraud Detection Handbook: about 1.75 million payments, 5,000 customers and 183 days, with 0.8% fraud. Say in the README that it is simulated.
- **Guide:** the handbook's chapter on [measuring fraud models](https://fraud-detection-handbook.github.io/fraud-detection-handbook/Chapter_4_PerformanceMetrics/Introduction.html), your [fraud case study](../ml_industry_case_studies/finance/02_finance_fraud_detection.md), and [Book 1, Part 3](../interviews/Book1_DS_ML/Book1_DS_ML_Part03.md).
- **Steps:**
  1. Test on later dates only, with a gap, because fraud is confirmed days after the payment (2 h).
  2. Build spending and risk history features in SQL, using only past payments (4 h).
  3. Compare a simple rule, logistic regression and boosted trees (3 h).
  4. Score by average precision, and by fraud caught in the 100 alerts a team can check each day (2 h).
  5. Choose the cut-off by cost, and give three plain reasons for each alert (3 h).
  6. Write a drift check, then change the fraud pattern on purpose to test it (2 h).
- **Done when:** you can say how much fraud the team catches with 100 alerts a day, against the simple rule, and how you would notice a new pattern.
- **Good for:** JPMorgan, Synchrony, Tide, Wise, Mastercard, and refund fraud teams in e-commerce.

**Learn from these GitHub projects**

| Project | Why it is worth studying | Licence | What yours should add |
| --- | --- | --- | --- |
| [Fraud Detection Handbook](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook) | About 750 stars. A whole book with code, and the source of your data | GPL v3 for code, CC BY-SA 4.0 for text | Your own model code, costs and alert reasons |
| [Fraud Guard](https://github.com/CapCoder0/Fraud-Guard) | The production side: live scoring with reasons, comparing two models, and going back to the old one when data drifts | None seen | An honest score. It also uses made-up payments, and you need far fewer tools |

> Built a payment fraud model on ____ simulated card payments. At 100 alerts a day it caught ____% of fraud, against ____% for a rule, with a reason for each alert. (Python, SQL, LightGBM, SHAP)

### Extra 7: product recommender

- **Data:** [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) again, so the cleaning from Extra 2 carries over. CC BY 4.0.
- **Guide:** [the implicit library's tutorial](https://benfred.github.io/implicit/tutorial_lastfm.html), your [add-on recommendation](../ml_industry_case_studies/qcommerce/32_qcommerce_cart_addon_recommendation.md) and [search ranking](../ml_industry_case_studies/qcommerce/31_qcommerce_search_ranking.md) case studies, and [Book 1, Part 7](../interviews/Book1_DS_ML/Book1_DS_ML_Part07.md).
- **Steps:**
  1. Split by date, and recommend the most popular products as a baseline (3 h).
  2. Find candidates from shared purchases, with matrix factorisation (4 h).
  3. Train a small two-tower model in PyTorch, one side for customers and one for products (6 h).
  4. Rank the candidates with LightGBM (4 h).
  5. Report results separately for new, light and heavy customers (2 h).
  6. Write the A/B test you would run before launch (1 h).
- **Done when:** one table compares all four against the popularity list, for each customer group, including where they lose.
- **Good for:** Amazon, Blue Yonder, and Swiggy, Flipkart or Meesho in Bengaluru later.

**Learn from these GitHub projects**

| Project | Why it is worth studying | Licence | What yours should add |
| --- | --- | --- | --- |
| [Recommenders](https://github.com/recommenders-team/recommenders) | About 22,000 stars. The standard library of methods and measures | MIT | One method explained well, not ten |
| [Personalized recommender course](https://github.com/decodingai-magazine/personalized-recommender-course) | About 650 stars. Finding candidates with two towers, then ranking, on H&M fashion data with a live demo | MIT | Your own data and a simpler setup |
| [E-commerce recommender](https://github.com/hosnahatami04/ecommerce-recommender) | Small and honest: it shows its first model losing to a popularity list, explains why, then fixes it, with tests, an API and Docker | MIT | The PyTorch model, and the A/B test design |

> Built a two-stage product recommender on ____ purchases. Raised NDCG@10 from ____ to ____ against a popularity list, with separate results for new customers. (Python, PyTorch, LightGBM)

## Blogs: one post a week

About 30 minutes each Sunday. After each post, write three lines: the problem, what they tried, and how they measured it. These become your interview examples.

**Want more?** The [tech blog reading list](tech_blog_reading_list.md) has 40 other posts by topic, from Zomato, Swiggy, PhonePe, Flipkart, Meesho, Zepto and global companies, for whenever you have time. Any of your tutors can go through a post with you: say "explain blog 2", or "explain the week 3 blog" for one from this table.

| Week | Post | What it teaches |
| --- | --- | --- |
| 1 | Swiggy: [Hermes V3, a conversational AI analyst](https://bytes.swiggy.com/hermes-v3-building-swiggys-conversational-ai-analyst-a41057a2279d) * | Asking data questions in plain English. [InfoQ's report](https://www.infoq.com/news/2026/01/swiggy-hermes-conversational-ai) says accuracy rose from 54% to 93% |
| 2 | Eugene Yan: [Patterns for building LLM systems](https://eugeneyan.com/writing/llm-patterns/) | RAG, evaluation, caching and guardrails in one long post |
| 3 | Uber: [QueryGPT](https://www.uber.com/en-US/blog/query-gpt/) | Splitting one hard LLM job into small agents, and what still fails |
| 4 | Bayer and Thoughtworks: [Building reliable agentic AI](https://martinfowler.com/articles/reliable-llm-bayer.html) | A search assistant over old study reports, built like Project 1 |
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

<a id="cv-weeks-7-and-8"></a>

### CV, weeks 11 and 12

- Start each line with the result, then how you got it. For example: "Cut ____ by ____% by replacing ____ with a boosted-tree model used by ____."
- Use only numbers you can explain. If you don't have a business number, use error reduction, hours saved or people using it.
- Add the filled-in line and live link for each project near the top. Tools go in one short line each.
- Keep it to one or two pages, and match its words to each posting.
- Read the [CV guide](https://www.techinterviewhandbook.org/resume/), then ask two people to read yours.

### Referrals, from week 1

Referrals get you seen, but most hires still come from direct applications. In [one US hiring software company's data for 2021 to 2024](https://www.ashbyhq.com/talent-trends-report/reports/referrals?read=full), 40% of referred applicants got an interview, against 3% of direct ones. Do both.

1. **Weeks 1–8:** contact two people a week at your target companies, one in fintech and one in e-commerce or retail where you can. Start with alumni and former colleagues, and ask about their work first.
2. **From week 12:** ask for a referral when a real opening fits, with the link and three lines on why.

<a id="applying-from-week-9"></a>

### Applying, from week 13

1. **Weeks 13–14:** five applications a week. Begin with consulting and data services to get practice.
2. **Weeks 15–29:** five to eight a week, half through referrals. Aim for three in fintech and banking, one in e-commerce or retail, and the rest in pharma, health and other large companies.
3. **After every interview:** write down each question the same day, and practise the ones you missed.
4. **After ten applications with no call:** fix the CV before you send more.
5. **When a recruiter calls:** ask for the level, the rounds, whether there is a coding test, and what the team builds.
6. **At the offer:** try to have two at the same time. Choose the team where you will own a model or an AI product in production, because the longer plan depends on that experience.

## Ready to apply?

You don't need the whole plan. Start when you can tick these:

- [ ] Solve a medium window-function question in 15 minutes
- [ ] The six DSA basics lessons are done, and you can solve an easy list question in 20 minutes
- [ ] Project 1 is live, with scores on 50 questions
- [ ] Project 1's agent works, and you can say what stops it
- [ ] Explain Project 1 in 3 minutes, including what failed
- [ ] The CV has a result with a number in every recent role
- [ ] For your lead domain, you can explain one of its case studies from start to finish
- [ ] You have spoken to at least five people at target companies

## How the two plans fit together

You don't do both at full speed. This plan takes the time until late July. Its DSA is only the basics, so the longer plan's DSA starts after that.

| Period | This plan | The longer plan |
| --- | --- | --- |
| 2 Jan – 25 Apr 2027 | Practice, projects and applying | Only the DSA basics, 21 Jan to 22 Mar |
| 26 Apr – 25 Jul | Project 2, fine-tuning and interviews | [DSA for later](practice_sessions/07_DSA_for_later.md), only if you have spare time |
| 26 Jul until you join | Interviews, 2 h a week | The main plan |
| First 3 months in the new job | | 6 h a week: DSA 4 h, reading 2 h |

**What carries over**

| From this plan | Replaces in the longer plan |
| --- | --- |
| The DSA basics | Nothing yet, but its DSA weeks 1 to 10 will feel easier |
| The SQL and pandas sessions | SQL weeks 1–14 |
| Project 2 as an API, or Extra 1 or 6 | The scoring API in weeks 1–6 |
| Project 1 with its test questions | The RAG project in weeks 7–14, and part of LLM evaluation |
| Docker, AWS, MLflow, release, monitoring and retraining | Most of weeks 15–24 |
| Project 1, part 2 | The first steps of the fine-tuning project: the data and the simple baseline |
| Extra 5, if you build it | The data analyst agent in weeks 25–30 |
| Extra 7, if you build it | The first steps of the longer plan's recommender |

So when you go back to it, start the longer plan's DSA at its week 1, join its SQL and its building at week 15, and skip what Project 2 already did.

**Then build its senior projects.** The skills that senior jobs want and this plan doesn't reach are in [three projects in the longer plan](data_science_job_plan.md#projects-after-the-hyderabad-plan), each with example repos: a recommender at scale, the data analyst agent, and a language model that you fine-tune and serve yourself.

**What can wait until after the first move**

- DSA past the basics: [29 sessions](practice_sessions/07_DSA_for_later.md), up to medium
- Fine-tuning a larger language model with LoRA, and training large deep learning models
- Long system design rounds
- Applications to Microsoft, Google, Uber, Flipkart, Walmart and Amazon's applied scientist roles

**What it costs:** the longer plan was due to end on 7 November 2027. With this move first it ends later, more so because its DSA now starts from the beginning. How much later depends on your hours after July. In return you should have production AI work on your CV, which most of its target jobs ask for. About a year in the new job before the second move is a sensible aim.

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

**Read later:**

| Role in Hyderabad | Years | Posted | Asks for |
| --- | --- | --- | --- |
| [Applied AI ML Senior Associate, JPMorgan](https://finddatasciencejobs.com/jobs/applied-ai-ml-senior-associate-jpmorgan-chase-465818) | Not stated | Early December | LLM apps in production, FastAPI, LangGraph, evaluation, PyTorch |
| [Quant Analytics Senior Associate, JPMorgan](https://finddatasciencejobs.com/jobs/quant-analytics-senior-associate-jpmorgan-chase-452464) | 6+, or 4+ with an advanced degree | About October | Strong SQL, Python or SAS, Snowflake or Databricks, Tableau |
| [Associate Data Scientist, Advance Auto Parts](https://gullyhire.in/job/advanceauto-associate-data-scientist-c682de) | 4–7 | 26 Nov | Forecasting, optimisation, PySpark, Databricks, drift checks |
| [Data Science Consultant, Blue Yonder](https://finddatasciencejobs.com/jobs/data-science-consultant-machine-learning-advanced-analytics-python-sql-jda-452216) | 5–7 | About October | ML, SQL, Snowflake, statistics, operations research, Power BI or Streamlit |
| [Data Scientist II, Amazon](https://gullyhire.in/job/amazon-data-scientist-ii-international-seller-services-386e05) | 2+ | 1 Dec | ML, SQL, a master's degree. Generative AI preferred |

| [Specialist, AI Engineering, MSD](https://gullyhire.in/job/msd-specialist-ai-engineering-69833e) | 5+ | 25 Dec | Agents, RAG, LLM evaluation, AWS and GCP, tracing. Databricks preferred |
| [AI / ML Engineer, Accenture](https://gullyhire.in/job/accenture-ai-ml-engineer-dcd91f) | 5+, but 7.5 elsewhere on the page | 22 Dec | Python, ML, deep learning, generative AI, cloud |
| [Data Scientist, GTN, Bristol Myers Squibb](https://gullyhire.in/job/bristol-myers-squibb-data-scientist-gtn-d65674) | 6+, but 4 to 5 in its header | 19 Dec | Statistics, experiments, RAG, agents, LLM evaluation, CI/CD, monitoring |
| [Machine Learning Engineer 2, Crowe](https://gullyhire.in/job/crowe-machine-learning-engineer-2-4745d3) | 4–8 | 15 Dec | Python APIs in production, Kubernetes, cloud, monitoring |
| [Data Scientist, Solenis](https://gullyhire.in/job/solenis-data-scientist-737c50) | 5–8 | 27 Nov | Python, SQL, ML, A/B tests, generative AI, agents, MLflow, Databricks |
| [Data Scientist, Amgen](https://finddatasciencejobs.com/jobs/data-scientist-amgen-459830) | 5–9 | About November | Statistics, ML, forecasting, Python and SQL. Generative AI preferred |

**Best matches for the two projects:** Syren Cloud and Advance Auto Parts ask for hands-on forecasting. JPMorgan's applied AI role, MSD, Koantek and Bristol Myers Squibb ask for agents, RAG or both.

### Limits of this research

- 24 postings is a small sample, and all came from three job sites. Check that a role is still open.
- Counts include a skill whether it was required or preferred.
- What each domain asks for rests on about ten postings, some of them closed, so treat it as a guide.
- "None" means I found no opening in December 2026. It doesn't mean the company never hires for this in Hyderabad.
- Hours, dates and offer timing are estimates.
