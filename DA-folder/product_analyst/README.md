# Product analyst projects and case studies

Personal portfolio work on public data. It is not paid work or work for a company.

**New here? Read [START_HERE.md](START_HERE.md).** It has the skills that job ads ask for, where each one is taught, and the order to go in.

| Project | Question | Tools |
|---|---|---|
| [1. Shop funnel](01_shop_funnel) | Revenue doubled. Did the shop really get better? | SQL, Python, Power BI |
| [2. Learning site retention](02_learning_site_retention) | Who comes back, and can we see early who will not? | SQL, Python, Excel, Mixpanel or Amplitude |
| [3. Search experiment](03_search_experiment) | One version wins by 50 points. Can we believe it? | Python, SQL, statistics |

| Case studies | |
|---|---|
| [Five cases](case_studies) | Success metrics, a falling number, broken tracking, a launch without a test, what to build next |

Each project has a README (what I found, how to run it, its limits) and a `FULL_PROJECT_EXPLAINED.md` (every step with its reason, and interview questions).

## What has been run

All SQL and Python ran on the real data. The Power BI file has not been opened in Power BI Desktop, nothing has been sent to a real Mixpanel or Amplitude project, and the BigQuery extra has not been run in BigQuery. Each guide says how to do and check these.

## Data credits

- **Shop:** "eCommerce events history in electronics store", collected by REES46, shared on Kaggle by Michael Kechinov. No open licence was found, so the raw file is downloaded by a script and not copied here.
- **Learning site:** Open University Learning Analytics Dataset, Kuzilek, Hlosta and Zdrahal (2017), doi.org/10.1038/sdata.2017.171, CC BY 4.0. Only the columns used here were kept, saved as Parquet files.
- **Search:** Wikimedia Foundation, `wikimedia-research/Discovery-Hiring-Analyst-2016`. No licence is stated, so the raw file is downloaded by a script.
- **Case studies:** all companies and numbers are made up.
- **Power BI base theme file:** from Microsoft's Analysis-Services samples (MIT licence, copyright Microsoft Corporation).
