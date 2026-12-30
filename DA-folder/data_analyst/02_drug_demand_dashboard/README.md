# Which medicines are growing, and is it more prescriptions or higher cost?

**Want every detail?** [FULL_PROJECT_EXPLAINED.md](FULL_PROJECT_EXPLAINED.md) explains the data, each step, each decision and each number.

A personal Power BI project on public US Medicare data, 2020 to 2024. Tools: Power BI, DAX, PostgreSQL, Python, Excel.

## What I found

| Question | Answer |
|---|---|
| How big is it? | Medicare drug spend was **$288.7bn in 2024**, up 4.7% on 2023. |
| What drove growth since 2020? | For medicines still listed in 2024: **$60.6bn from more prescriptions**, $31.3bn from medicines that are new since 2020, and only $2.7bn from higher cost per claim. |
| Then why did the average claim get 26% dearer? | People moved to more expensive medicines. The same medicine did not get much dearer on average: $27.4bn of rises (such as Eliquis) were nearly cancelled out by $24.7bn of falls (insulin alone fell $7.3bn). |
| Which medicines grew most? | Ozempic (+$11.5bn), Eliquis (+$10.8bn), Jardiance (+$9.1bn). Ozempic went from rank 20 to rank 2. **98%** of its growth is more prescriptions. For Eliquis, 35% is higher cost per claim. |
| Which states grow fastest? | For newer diabetes medicines, Washington (+278%) and Oregon (+267%). New York grew slowest (+143%). |

![Overview preview](powerbi/preview_1_overview.png)

*The pictures are previews drawn in Python. The Power BI file is in `powerbi`.*

## The data

- **National:** "Medicare Part D Spending by Drug", published by CMS, the US agency that runs Medicare. 3,625 medicines, 2020 to 2024. US government data, free to use.
- **States:** built from the CMS file "Medicare Part D Prescribers by Geography and Drug". It covers **47 newer type 2 diabetes medicines only**, because I used a summary that another analyst shares on GitHub (`udaytripathi51/medicare-diabetes-market-dashboard`). I checked it two ways: Ozempic's 2024 claims match a second copy of the CMS file exactly (10,368,143), and the state totals are 98.1% to 98.2% of the national figure every year. The rest is Puerto Rico, the territories and small counts that CMS hides.
- Links: data.cms.gov, then search for the two names above.

## The star schema

```
dim_year ──┬── fact_drug_year ──────┬── dim_drug
           └── fact_state_drug_year ┘
                      │
                  dim_state
```

National and state numbers stay in **two separate fact tables**. Adding them together would count the same prescriptions twice.

## Run it

1. Create an empty PostgreSQL database called `drugs`, then `pip install pandas openpyxl`.
2. `python run_all.py`. It cleans the files, runs the SQL and builds the Excel check.
3. Open the dashboard with `powerbi/OPEN_IN_POWER_BI.md`.

## Traps I found in the data

1. **Double counting.** Each medicine has an "Overall" row and one row per maker. Adding every row gives exactly double: $577bn, not $289bn.
2. **Medicines that disappeared.** The file lists only medicines still sold in 2024, so its 2020 total ($194.1bn) is too low. The file CMS published earlier gives $198.7bn. True growth is **45%**, not 49%.
3. **Hidden small counts.** CMS hides patient counts of 10 or fewer. I left 544 of them blank. Zero would be wrong.

## Limits

- Cost is before the rebates that makers pay back, so real spending is lower. Rebates are not public by medicine.
- A claim can cover 30 or 90 days, so cost per claim also moves when people get longer supplies.
- "New since 2020" includes cheaper copies. Lenalidomide is the generic version of Revlimid.
- The state view does not adjust for how many people live in each state.
