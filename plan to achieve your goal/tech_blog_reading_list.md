# Tech blogs to read when you have time

40 posts from company data science and engineering blogs, Indian companies first. This is a list to dip into: nothing here has a date. The [one post a week](hyderabad_first_move_plan.md#blogs-one-post-a-week) in the Hyderabad plan stays as it is, and its posts aren't repeated here.

**Ask any of your tutors.** Say "explain blog 2", say a title, or paste a link from anywhere. The tutor goes through the post with you part by part in simple English, asks what you understood, and clears your doubts.

## Read these first

| Order | Post | Why first |
| --- | --- | --- |
| 1 | Zomato: delivery time, blogs 1 and 2 | Machine learning you already know, from data to a live service. The best match for your forecast project |
| 2 | Stripe: fraud detection primer, blog 7 | Precision, recall and the cost of a wrong block, with small numbers you can work out |
| 3 | Zomato: ranking restaurant ads, blog 13 | Ranking explained from the start, with offline measures and an A/B test |
| 4 | Netflix: false positives, blog 23 | p-values explained with coin flips |
| 5 | DoorDash: support assistant, blog 31 | RAG, guardrails and checking answers. Close to your card dispute project |

## How to read one

Write three lines after each post: the problem, what they tried, and how they measured it. These are good examples to bring up in an interview. Say "I read how Zomato did this", never that you did it.

- **Level:** easy, medium or hard, for someone who knows machine learning well.
- **Star (\*):** the post didn't open for me on 28 December 2026, so I haven't read it. What it teaches is a guess from its title.
- All other posts opened that day, and the notes here come from their text. Their charts weren't checked.

## Delivery time, forecasting and planning

Best with the case study tutor.

| No. | Post | What it teaches | Helps with | Level |
| --- | --- | --- | --- | --- |
| 1 | Zomato: [The accurate ETA, part one](https://blog.zomato.com/the-accurate-eta-to-customer-satisfaction-part-one) | Why arrival times are hard to predict in Indian cities, and choosing measures customers feel, such as "within 5 minutes" | Project 2, regression measures | Easy |
| 2 | Zomato: [The accurate ETA, part two](https://blog.zomato.com/the-accurate-eta-to-customer-satisfaction-part-two) | LightGBM for skewed times, a model for each city, SHAP, and serving with FastAPI in 2 to 3 ms | Project 2, model choice, deployment | Medium |
| 3 | Zalando: [Inventory optimisation system](https://engineering.zalando.com/posts/2025/06/inventory-optimisation-system.html) | From a 12-week forecast with uncertainty to how much to order, for 5 million products | Project 2, ordering | Medium |
| 4 | Zepto: [Right people, right shift](https://blog.zepto.com/right-people-right-shift-right-time-optimizing-workforce-planning-at-zepto-11a8e706c7c3) | Planning dark store shifts under limits, in two steps, and following whether stores keep to the plan | Project 2, optimisation | Medium |
| 5 | Swiggy: [Where is my order? Part one](https://bytes.swiggy.com/how-ml-powers-when-is-my-order-coming-part-i-4ef24eae70da) \* | Predicting delivery time after an order is placed. Compare it with Zomato's way | Regression, case interviews | |
| 6 | Swiggy: [When is my order coming? Part two](https://bytes.swiggy.com/how-ml-powers-when-is-my-order-coming-part-ii-eae83575e3a9) \* | The second half of the same story | Regression, case interviews | |

## Fraud, risk and credit

Best with the case study tutor.

| No. | Post | What it teaches | Helps with | Level |
| --- | --- | --- | --- | --- |
| 7 | Stripe: [Primer on machine learning for fraud](https://stripe.com/en-nl/guides/primer-on-machine-learning-for-fraud-protection) | Precision, recall and false positives on ten payments, and the point where blocking starts to pay | Classification, thresholds, fintech interviews | Easy |
| 8 | Stripe: [Similarity clustering to catch fraud rings](https://stripe.com/blog/similarity-clustering) | Scoring pairs of accounts with XGBoost, then joining similar ones into groups for a person to review | Clustering, features, fraud | Medium |
| 9 | Grab: [Graph for fraud detection](https://engineering.grab.com/graph-for-fraud-detection) | Finding fraud through shared phones and devices when few cases are labelled | Fraud, graph models | Hard |
| 10 | Nubank: [Modelling risk for credit limits](https://building.nu.com/how-nubank-models-risk-for-smarter-scalable-credit-limit-increases/) | When a customer may default, not only whether: survival curves, and why ranking is kept apart from calibration. No results given | Credit risk, monitoring | Medium |
| 11 | Swiggy: [DeFraudNet](https://bytes.swiggy.com/defraudnet-an-end-to-end-weak-supervision-framework-to-detect-fraud-in-online-food-delivery-22366ddce461) \* | Detecting fraud with weak labels in place of hand-checked ones | Fraud with few labels | |
| 12 | Swiggy: [Identifying fraud rings](https://bytes.swiggy.com/identifying-fraud-rings-using-domain-aware-weighted-community-detection-6a14c27c43e0) \* | Finding groups of linked fraudsters. Compare it with blogs 8 and 9 | Fraud, graphs | |

## Search, ranking and recommendations

Best with the case study tutor.

| No. | Post | What it teaches | Helps with | Level |
| --- | --- | --- | --- | --- |
| 13 | Zomato: [Restaurant ads with machine learning](https://blog.zomato.com/powering-restaurant-ads-on-zomato) | Three ways to learn a ranking, choosing negative examples, testing on later dates, and a 50/50 A/B test. No size of the gain given | Recommender project, ranking measures | Medium |
| 14 | Zomato: [Rethinking search, part one](https://blog.zomato.com/rethinking-zomato-search-pt-1) | Search suggestions, spelling mistakes that sound alike, and ranking. No numbers given | Search cases, product sense | Easy |
| 15 | Airbnb: [Search ranking of Experiences](https://medium.com/airbnb-engineering/machine-learning-powered-search-ranking-of-airbnb-experiences-110b4b1a0789) | Growing a model in four stages as data grows, with the gain in bookings at each stage | "How would you start?" questions | Medium |
| 16 | Meesho: [Quality focused re-ranking](https://www.meesho.io/blog/quality-focused-feed-re-ranking) | Why an average rating hides unhappy buyers, a better measure, and balancing quality with relevance | Metric design, LightGBM | Medium |
| 17 | Instacart: [Replacements for out-of-stock products](https://tech.instacart.com/how-instacart-uses-machine-learning-to-suggest-replacements-for-out-of-stock-products-8f80d03bb5af) | What to do for new products with no history, and mixing past behaviour with a model | Cold start, recommender project | Medium |
| 18 | Zepto: [Your cart has a story](https://blog.zepto.com/your-cart-has-a-story-heres-how-we-learned-to-read-it-10ba9188f534) | Reading a cart like a sentence, with a transformer that fills in the missing item | Transformers, quick commerce | Hard |
| 19 | Meesho: [From XGBoost to multi-task deep learning](https://www.meesho.io/blog/evolving-search-ranking-from-xgboost-to-multi-task-deep-learning-with-knowledge-distillation) | Predicting clicks and orders in one model, and the bias from training only on clicked items | Senior ranking questions | Hard |
| 20 | Swiggy: [Ranking autocomplete in real time, part one](https://bytes.swiggy.com/real-time-ml-ranking-in-autocomplete-part-1-3cdbbd44f85a) \* | Ranking search suggestions inside the search engine | Search, serving | |

## Metrics, A/B tests and cause and effect

Best with the interview tutor. Blogs 21 and 22 are from education technology, your current field.

| No. | Post | What it teaches | Helps with | Level |
| --- | --- | --- | --- | --- |
| 21 | Duolingo: [Meaningful metrics, the growth model](https://blog.duolingo.com/growth-model-duolingo/) | Splitting daily users into seven states, and finding the one rate that moves growth most | Metric questions, EdTech | Easy |
| 22 | Duolingo: [One experiment at a time](https://blog.duolingo.com/improving-duolingo-one-experiment-at-a-time) | A test that raised revenue but was stopped, because fewer learners came back | Guardrail metrics, EdTech | Easy |
| 23 | Netflix: [False positives and significance](https://netflixtechblog.com/interpreting-a-b-test-results-false-positives-and-statistical-significance-c1522d0db27a) | p-values, rejection regions and confidence intervals with 100 coin flips | Statistics questions | Easy |
| 24 | Netflix: [False negatives and power](https://netflixtechblog.com/interpreting-a-b-test-results-false-negatives-and-power-6943995cf3a8) | Why tests miss real effects, and three ways to raise power. Read after 23 | Sample size questions | Easy |
| 25 | Microsoft: [Sample ratio mismatch](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/) | A check to run before any result: did the 50/50 split really come out 50/50? About 6% of its tests fail it | "What could be wrong with this test?" | Medium |
| 26 | Airbnb: [Interleaving](https://medium.com/airbnb-engineering/beyond-a-b-test-speeding-up-airbnb-search-ranking-experimentation-through-interleaving-7087afa09c8e) | Comparing two rankings inside one user's results, up to 50 times faster than an A/B test, and when that misleads | Senior test questions | Medium |
| 27 | Nubank: [Beyond prediction machines](https://building.nu.com/beyond-prediction-machines/) | Why the customer most likely to buy isn't the one to send a coupon to. The numbers are made up to explain the idea | Uplift, marketing cases | Easy |
| 28 | Uber: [Causal inference at Uber](https://www.uber.com/en-GB/blog/causal-inference-at-uber/) | A map of the methods, with and without an experiment, and when to use each | Causal questions | Medium |
| 29 | DoorDash: [Smarter promotions](https://careersatdoordash.com/blog/doordash-smarter-promotions-with-causal-machine-learning) | Who gets an offer and how large, within a budget. Similar extra orders for about half the cost | Uplift, optimisation | Hard |
| 30 | Spotify: [Targeting in-app messages](https://engineering.atspotify.com/2023/6/experimenting-with-machine-learning-to-target-in-app-messaging) | Messages that help some users and annoy others, and testing a targeting rule on old data first | Uplift, offline evaluation | Medium |

## Generative AI in real products

Best with the GenAI tutor.

| No. | Post | What it teaches | Helps with | Level |
| --- | --- | --- | --- | --- |
| 31 | DoorDash: [Support automation with LLMs](https://careersatdoordash.com/blog/large-language-modules-based-dasher-support-automation/) | RAG over past cases, a cheap check before an expensive one, and tests that stop a bad prompt | Project 1, guardrails, evaluation | Medium |
| 32 | Grab: [Grading an analytics agent like an exam](https://engineering.grab.com/part-1-grading-an-analytics-agent) | From 18 of 119 right to 91.4% in four months, and why that isn't a fair before and after | Project 1's test questions, the data analyst agent | Medium |
| 33 | Flipkart: [Plato AI](https://blog.flipkart.tech/plato-ai-revolutionising-flipkarts-data-interaction-with-natural-language-081644ac6b16) | Asking business data questions in plain English with several agents, and what goes wrong | The data analyst agent | Medium |
| 34 | Flipkart: [One prompt to evaluate summaries](https://blog.flipkart.tech/one-prompt-to-rule-them-all-llms-for-opinion-summary-evaluation-d5dd4eb6f225) | Checking whether an LLM judge agrees with people, and why ROUGE doesn't | LLM evaluation | Medium |
| 35 | Flipkart: [Guardrails for shopping assistants](https://blog.flipkart.tech/flipkart-enhances-ai-safety-in-e-commerce-implementing-nvidia-nemo-guardrails-cb2f293b29c0) | Checking what goes in and what comes out, and the time those checks add | Project 1, safety | Medium |
| 36 | Instacart: [The intent engine](https://tech.instacart.com/building-the-intent-engine-how-instacart-is-revamping-query-understanding-with-llms-3ac8051ae7ac) | A large model teaching a small one with LoRA, and bringing 700 ms down to 300 ms | Fine-tuning and serving | Hard |
| 37 | Swiggy: [Hermes, text to SQL](https://bytes.swiggy.com/hermes-a-text-to-sql-solution-at-swiggy-81573fb4fb6e) \* | The first version of the tool in week 1 of the Hyderabad plan's blogs | The data analyst agent | |

## Keeping models healthy in production

Best with the interview tutor.

| No. | Post | What it teaches | Helps with | Level |
| --- | --- | --- | --- | --- |
| 38 | PhonePe: [Fixing training-serving skew](https://tech.phonepe.com/how-we-fixed-training-serving-skew-in-our-ml-models) | Why a model gets worse when its data steps are written twice, and one shared code path. No results measured, as it says itself | Project 2, MLOps questions | Medium |
| 39 | Uber: [Safer model deployment](https://www.uber.com/us/en/blog/raising-the-bar-on-ml-model-deployment-safety/) | Shadow tests, small first releases, automatic rollback and drift alarms | Project 2, "how do you release a model?" | Medium |
| 40 | Swiggy: [Building rock-solid ML systems](https://bytes.swiggy.com/building-rock-solid-ml-systems-d1d5ab544f0e) \* | Good habits for running models every day | MLOps questions | |

## If a post doesn't open

- **For you:** try again later, or in another browser. A few Medium posts may ask you to sign in.
- **For a tutor:** it tells you, and doesn't guess what the post says. Open the post yourself and paste its text, or share it as a PDF or screenshots. The tutor then goes on from there. This is likely with Swiggy's posts.

The numbers stay the same when posts are added, so "blog 2" always means the same post.
