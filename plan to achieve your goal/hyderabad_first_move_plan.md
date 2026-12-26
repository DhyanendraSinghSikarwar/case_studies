# Hyderabad first move plan

Updated 26 December 2026.

Eight weeks of preparation, then apply while you keep building. At 15 hours a week from 4 January 2027, you can send your first applications on 1 March and finish the plan on 25 April.

This is the near-term plan: a stronger data science or AI job in Hyderabad first, in fintech, banking or e-commerce, at 5 to 6 years of experience. The [longer plan](data_science_job_plan.md) for senior roles at large product companies stays as it is, and [this section](#how-the-two-plans-fit-together) shows how the two fit in one week.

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

This counts 13 Hyderabad postings from October to December 2026, each read in full, across all industries. What fintech and e-commerce add is [further down](#which-domain). Nine of them accept 5 years. The level is inferred from the title and the years asked.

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

**Lead with fintech and banking, and apply to e-commerce and retail beside it.** Fintech has more employers in Hyderabad. E-commerce has fewer openings, but they fit Project 2 well. In my 13 postings, pharma and health was still the largest group with 5, so keep it as your third search.

| | Fintech and banking | E-commerce and retail |
| --- | --- | --- |
| Problems | Fraud, money laundering, credit risk, collections | Demand forecasting, stock, ranking, recommendations, pricing |
| Machine learning | Rare events, cut-offs chosen by cost, honest probabilities | Time series, boosted trees, ranking, optimisation |
| What interviewers push on | Can you explain a declined customer? How do you catch drift? | Did it raise sales or cut waste? How did you test it? |
| Tools beyond Python and SQL | PySpark or Databricks, sometimes SAS or Snowflake | PySpark or Databricks, Snowflake, Power BI or Streamlit |
| Generative AI | Central in JPMorgan's applied AI role | A plus at Advance Auto Parts and Amazon |
| Your projects | Project 1, Extra 6, Extra 1 | Project 2, Extra 7, Extra 3 |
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

Spend one hour on the [PySpark DataFrame quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html) before applying to DBS, SEI, Amgen, Synchrony or Advance Auto Parts.

## How many projects

Two core projects, finished properly, then the extras for your domain. Both core projects run on AWS with cost, speed and error tracking.

| Project | Proves | Hours | Weeks |
| --- | --- | --- | --- |
| 1. Drug label assistant, or the same build on banking rules | Generative AI, RAG, agents, evaluation, APIs, Docker, AWS | 64 | 1–8 |
| 2. Quick-commerce demand forecast | Machine learning, time series, statistics, production work, e-commerce problems | 48 | 9–14 |

Apply once Project 1 is live. Then add by domain:

| If you want | Do these, in this order | Extra hours |
| --- | --- | --- |
| Fintech and banking | Extra 6 (payment fraud), then Extra 1 (credit default) | 32 |
| E-commerce and retail | Extra 7 (recommender), then Extra 3 (did the ad work?) | 34 |
| Every skill in the table below | Extras 6, 7, 3, 2 and 4 | 72 |

**If a fintech interview comes first,** do Extra 6 in weeks 9 and 10 and move Project 2 back by two weeks.

## Which project covers which skill

**The two core projects and seven extras together cover all the skills in the 13 postings and most of what fintech and e-commerce add.** What they don't cover is listed under the table. ● means it is a main part, ○ means you use it lightly.

| Skill | P1 | P2 | E1 | E2 | E3 | E4 | E5 | E6 | E7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Python, clean and tested | ● | ● | ○ | ○ | ○ | ○ | ● | ● | ● |
| Generative AI and RAG | ● | | | | | | ○ | | |
| Agents | ○ | | | | | | ● | | |
| LLM evaluation | ● | | | | | | ● | | |
| SQL | | | | ● | | ○ | ● | ○ | |
| pandas | ○ | ● | ○ | ● | ○ | ○ | | ● | ○ |
| Machine learning | | ● | ● | | ○ | | | ● | ● |
| Deep learning (PyTorch) | | | | | | | | | ● |
| Statistics | | ○ | ○ | | ● | | | | |
| A/B testing | | | | | ● | | | | |
| Time series | | ● | | | | | | | |
| APIs, Docker and AWS | ● | ● | | | | | | | |
| CI/CD | ● | ● | | | | | | | |
| Monitoring and drift | ● | ● | | | | | | ● | |
| Spark | | | | | | ● | | | |
| Power BI or Tableau | | | | ● | | | | | |
| **Fintech:** fraud and rare events | | | ○ | | | | | ● | |
| **Fintech:** credit risk, reason codes, fairness | | | ● | | | | | ○ | |
| **E-commerce:** ranking and recommendations | | | | | | | | | ● |
| **E-commerce:** stock and waste decisions | | ● | | | | | | | |
| **E-commerce:** customer behaviour and retention | | | | ● | ○ | | | | ○ |

**Not covered by any project**

| Gap | Who asks | What to do |
| --- | --- | --- |
| SAS | Some JPMorgan and Synchrony analytics roles, beside Python | Skip it. Apply where Python is accepted |
| Snowflake | JPMorgan's analytics role and Blue Yonder | Your SQL carries over. Say you haven't used it |
| Fine-tuning a language model | JPMorgan's applied AI role | Know when it beats RAG. Building it belongs to the longer plan |
| Full optimisation and operations research | Blue Yonder, Advance Auto Parts | Project 2 turns a forecast into an order quantity. Read [reordering](../ml_industry_case_studies/qcommerce/36_qcommerce_replenishment_reorder_optimisation.md) for the rest |
| DSA | Amazon, and online tests elsewhere | The [practice set](interview_practice/README.md) |
| Leading people | Senior interviews | Only work can show this. Write it up as a work story |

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

Each project below has two or three GitHub projects worth studying. They are there to show what good looks like. Yours should use different data, or answer a different question.

1. Read the README, and write down what a busy interviewer would remember.
2. Run it if you can. Note what broke.
3. Close it, then write your own version from your own notes.
4. Add one thing it doesn't do.

- **No licence means no copying.** You can read it, but the code stays the author's. With a licence such as MIT or Apache, credit what you reuse.
- **How I chose them:** one well-known project where I found one, plus small finished projects that report honest results. Many of the small ones are new and have few or no stars, so I chose them for how complete they are.
- **What I checked:** I read each README in December 2026. I didn't run the code or repeat the results.

## Project 1: drug label assistant

An assistant that answers questions from official drug labels and shows its source. It covers the skill most postings ask for, in the industry with the most openings I found.

- **Data:** US [drug labels from openFDA](https://open.fda.gov/data/spl/), updated weekly. The FDA [dedicates most of its data to the public domain](https://open.fda.gov/license/). Start with about 200 labels.
- **Leading with fintech?** Use public RBI circulars instead, as in the longer plan, and choose in week 1. The 17 steps are the same, but the documents need more cleaning, so start with 50. Link to the circulars rather than copying them into your repo. Good test questions compare an old rule with the one that replaced it.
- **Leading with e-commerce?** Keep the drug labels. Project 2 and Extra 7 carry that domain.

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

**Learn from these GitHub projects**

| Project | Why it is worth studying | Licence | What yours should add |
| --- | --- | --- | --- |
| [Production agentic RAG course](https://github.com/jamwithai/production-agentic-rag-course) | About 10,000 stars. Keyword search first, then combined search, tracing and an agent, with tests | MIT | A public link. It runs only on your own computer |
| [Fitness assistant](https://github.com/alexeygrigorev/fitness-assistant), by the LLM Zoomcamp teacher | A finished app that scores both its search and its answers, with a cost dashboard | None stated | Correct refusals, and the source shown with every answer |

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

**Learn from these GitHub projects**

| Project | Why it is worth studying | Licence | What yours should add |
| --- | --- | --- | --- |
| [Retail demand forecasting](https://github.com/Ugoddy/Retail-Demand-Forecasting) | Closest to a full job: tests for leaking future data, testing on several past dates, a stock simulation, a live dashboard and AWS | None seen | The correction for sold-out hours |
| [Dataset owner's baseline](https://github.com/Dingdong-Inc/frn-50k-baseline) | How the owners recover hidden demand, on the same data | Apache 2.0 | A simpler model, an API and a live link |
| [Many model forecasting](https://github.com/databricks-industry-solutions/many-model-forecasting), by Databricks | How a company trains forecasts for thousands of products at once with Spark | Databricks' own licence, so read its terms | One clear business result |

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

These are optional and come after the two core projects, so they don't delay your first applications. Do one at a time, and [start with your domain](#how-many-projects). All seven take about 112 hours, so nobody needs all of them before applying.

| Extra | Project | Skill it proves | Domain | Hours |
| --- | --- | --- | --- | --- |
| 1 | Credit default model | Credit risk, cost-based cut-offs, fairness | Fintech | 16 |
| 2 | Retail sales analysis | SQL, pandas and a dashboard | E-commerce, and any role with a SQL round | 12 |
| 3 | Did the ad work? | Statistics and experiments | E-commerce | 14 |
| 4 | Features with Spark | PySpark | Both | 10 |
| 5 | SQL agent | AI agents | Both | 24 |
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

- **Data:** [BIRD Mini-Dev](https://github.com/bird-bench/mini_dev), 500 questions over 11 databases with correct answers, CC BY-SA 4.0.
- **Guide:** [Build a SQL agent](https://docs.langchain.com/oss/python/langchain/sql-agent), and the Uber and Swiggy posts below.
- **Steps:** a plain prompt as baseline, then table search, error repair, read-only access and a cost limit. Score each version on the same questions.
- **Done when:** you have a score for each version, and it can't change any data.
- **Good for:** JPMorgan's applied AI role, and Koantek, which asks for this directly. It is also the agent project in the longer plan's weeks 25–30.

**Learn from these GitHub projects**

| Project | Why it is worth studying | Licence | What yours should add |
| --- | --- | --- | --- |
| [SQL agent evaluation](https://github.com/oladri-renuka/sql-agent-eval) | Tests every change on 1,534 questions and checks whether the gain is real. Its score rose only from 63.6% to 66.6%, and it says so | None stated | Cost per correct answer |
| [Semantic text-to-SQL agent](https://github.com/kolihhan/semantic-text2sql-agent) | Read-only access, a limit on repairs, and tests that remove one part at a time | None stated | A list of the questions it should refuse |

> Built an agent that turns questions into SQL. Raised correct answers from ____% to ____% on ____ benchmark questions, at ____ per question. (Python, LangGraph, SQL)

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

1. **Weeks 1–8:** contact two people a week at your target companies, one in fintech and one in e-commerce or retail where you can. Start with alumni and former colleagues, and ask about their work first.
2. **Week 8:** ask for a referral when a real opening fits, with the link and three lines on why.

### Applying, from week 9

1. **Weeks 9–10:** five applications a week. Begin with consulting and data services to get practice.
2. **Weeks 11–16:** five to eight a week, half through referrals. Aim for three in fintech and banking, one in e-commerce or retail, and the rest in pharma, health and other large companies.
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
- [ ] For your lead domain, you can explain one of its case studies from start to finish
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
| Project 2 as an API, or Extra 1 or 6 | The scoring API in weeks 1–6 |
| Project 1 with its test questions | The RAG project in weeks 7–14, and part of LLM evaluation |
| Docker, AWS and automatic tests | Part of weeks 15–24 |
| Extra 5, if you build it | The data analyst agent in weeks 25–30 |

So on 26 April, join the longer plan at its week 10 for coding practice and its week 15 for building.

**What can wait until after the first move**

- DSA from trees onward: heaps, graphs and dynamic programming
- Fine-tuning, and training large deep learning models
- Long system design rounds
- Applications to Microsoft, Google, Uber, Flipkart, Walmart and Amazon's applied scientist roles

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

**Read later for the two domains,** and not in the counts above:

| Role in Hyderabad | Years | Posted | Asks for |
| --- | --- | --- | --- |
| [Applied AI ML Senior Associate, JPMorgan](https://finddatasciencejobs.com/jobs/applied-ai-ml-senior-associate-jpmorgan-chase-465818) | Not stated | Early December | LLM apps in production, FastAPI, LangGraph, evaluation, PyTorch |
| [Quant Analytics Senior Associate, JPMorgan](https://finddatasciencejobs.com/jobs/quant-analytics-senior-associate-jpmorgan-chase-452464) | 6+, or 4+ with an advanced degree | About October | Strong SQL, Python or SAS, Snowflake or Databricks, Tableau |
| [Associate Data Scientist, Advance Auto Parts](https://gullyhire.in/job/advanceauto-associate-data-scientist-c682de) | 4–7 | 26 Nov | Forecasting, optimisation, PySpark, Databricks, drift checks |
| [Data Science Consultant, Blue Yonder](https://finddatasciencejobs.com/jobs/data-science-consultant-machine-learning-advanced-analytics-python-sql-jda-452216) | 5–7 | About October | ML, SQL, Snowflake, statistics, operations research, Power BI or Streamlit |
| [Data Scientist II, Amazon](https://gullyhire.in/job/amazon-data-scientist-ii-international-seller-services-386e05) | 2+ | 1 Dec | ML, SQL, a master's degree. Generative AI preferred |

**Best matches for the two projects:** Syren Cloud and Advance Auto Parts ask for hands-on forecasting. Koantek and Amgen ask for RAG and agents.

### Limits of this research

- 13 postings is a small sample, and all came from two job sites. Check that a role is still open.
- Counts include a skill whether it was required or preferred.
- What each domain asks for rests on about ten postings, some of them closed, so treat it as a guide.
- "None" means I found no opening in December 2026. It doesn't mean the company never hires for this in Hyderabad.
- Hours, dates and offer timing are estimates.
