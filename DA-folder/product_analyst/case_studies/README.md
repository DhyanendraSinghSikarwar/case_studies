# Five product case studies

Each case has a situation, a "stop and try" part, the approach, a worked answer, a way to say it in an interview, and practice questions with answers. Read one in a sitting, and do not skip the "stop and try".

| # | Case | You learn | Needs |
|---|---|---|---|
| 1 | [Did the new feature work?](01_did_the_new_feature_work.md) | Main metric, guardrails, metric tree, selection bias | Paper |
| 2 | [Orders fell by 11%](02_orders_fell_10_percent.md) | Finding the cause, cutting a funnel | SQL or Excel |
| 3 | [The sign-up funnel nobody trusts](03_the_sign_up_funnel_nobody_trusts.md) | Tracking faults, cleaning events, tracking plan | SQL or Python |
| 4 | [Launched without a test](04_launched_without_a_test.md) | Difference in differences, fair comparisons | Python or Excel |
| 5 | [What should we build next?](05_what_should_we_build_next.md) | Sizing, RICE, unit economics, competitors, user stories | Paper or Excel |

`Product_analyst_case_studies.pdf` holds all five in one file, with pages sized for a phone.

**All companies and numbers in the cases are made up for teaching.** The faults in `practice_data` are planted, so that you can find them. Do not put these numbers on a resume.

To see a worked answer run: `pip install duckdb pandas numpy`, then

- `python solutions/run_sql.py case_2_orders_fell`
- `python solutions/run_sql.py case_3_signup_events`
- `python solutions/case_4_instant_refund.py`
