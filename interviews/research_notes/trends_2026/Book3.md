# Trend brief: Book 3 (SQL + pandas) — 2026-12-24
All evidence is WebSearch snippets; no page was opened. Stars are editor judgement.

## (a) Rising now (ranked)
1. **SQL remains a core DS screen** (all parts; Parts 1–8 first). https://www.interviewquery.com/p/data-interview-statistics-2026 — SQL 31.1% of DS reports in its table (20% in its chart); data Jan 2023–Jun 2025, older. Medium.
2. **Auditing AI-written SQL: query runs but answer is wrong (grain, fan-out, definitions)** (Parts 2, 8, 12). https://letsdatascience.com/news/dbt-labs-tells-lds-why-valid-ai-written-sql-can-report-the-w-7d25a5d8 ; https://dev.to/gowthampotureddi/sql-data-analyst-jobs-in-2026-salary-interviews-top-hiring-markets-49k5 ; https://ascc.wsu.edu/blog/2026/07/15/data-analyst-interviews-are-changing-with-ai/ (Jul 2026). Low-medium (vendor/blog).
3. **Logic and explanation scored, not only a running query; AI sometimes available** (Part 12). https://builder.ai2sql.io/blog/sql-interview-questions-ai-practice — single anecdote. Low.
4. **Define the metric before writing the query** (Part 8). https://kdnuggets.com/can-ai-pass-a-data-science-interview-but-fail-the-actual-job — definition, not syntax, is the hard part. Low-medium.
5. **Core patterns: metric aggregation, funnels, retention, window functions** (Parts 4–8). https://www.coursera.org/articles/data-scientist-interview-questions (2026 guide). Medium-low.
6. **Meta-style product analytics: SQL + product sense + experiment in one loop** (Parts 8, 12). https://prepfully.com/interview-guides/facebook-data-scientist-product-analytics (undated). Low-medium.

## (b) Candidate new questions
Already covered (grep): fan-out (Part 8 Q10, Part 11 Q19), two dashboards disagree (Part 8 Q19), funnel debugging (Part 8 Q9), ambiguous metric (Part 8 Q16). No question found that frames an LLM-generated query as the thing to review.
- P12 ★★★ "An AI assistant wrote this revenue query. It runs. Find three reasons the number can be wrong." (join fan-out, NULL in NOT IN, time-zone boundary)
- P12 ★★ "How would you verify an AI-generated query when you cannot eyeball the data?" (row counts at each grain, reconciliation totals, small hand-checked fixture)
- P8 ★★ "Cost and usage for an LLM feature: from llm_calls(request_id, user_id, model, input_tokens, output_tokens, latency_ms, status, ts) and a price table with validity dates, compute cost per successful task and p95 latency." (editor judgement; not found)
- P6 or P8 ★★ "Adoption and retention of an AI assistant: retention of users who used it vs not, and why that is not causal." (editor judgement; not found)
- P11 ★ "A warehouse query scans too much and costs money. What do you check?" Part 11 Q32 covers pruning; add only a cost angle.

## (c) Declining or dated
- Down-rank (editor judgement): recursive-CTE depth (Part 9), dynamic pivot, SQLite-specific internals (Part 11 Q31, Q34), string-casting trivia (Part 10).
- Check pandas version claims: the parts cite pandas 3.0.x/3.1.0; reviewers should run code rather than trust version statements. No search was done on pandas releases.
- Put at top (editor judgement): GROUP BY/HAVING, anti-joins, latest row per key, top-N per group, running totals, LAG/MoM, retention, funnel, gaps-and-islands.

## (d) Evidence limits
Nothing quantified SQL sub-topic frequency or AI-assisted SQL rounds; no India-specific SQL trend found. Ordering of sub-topics is editor judgement. Claim-to-URL mapping relies on search summaries.
