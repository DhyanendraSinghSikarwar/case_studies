# US drug demand dashboard: the full project explained

This file explains the whole project from the first question to the last measure. The README is the short version. This is the long one.

**How to read it:** go through parts 1 to 5 first. Then open each file beside parts 7 to 11 and follow along. Parts 14 to 16 are for revision.

## Contents

1. [The project in one minute](#1-the-project-in-one-minute)
2. [What has been run and what has not](#2-what-has-been-run-and-what-has-not)
3. [How the problem was approached](#3-how-the-problem-was-approached)
4. [Words to know](#4-words-to-know)
5. [The data, file by file](#5-the-data-file-by-file)
6. [Every file in the folder](#6-every-file-in-the-folder)
7. [Step 1: clean in Python and build the star schema](#7-step-1-clean-in-python-and-build-the-star-schema)
8. [Step 2: load the star schema into PostgreSQL](#8-step-2-load-the-star-schema-into-postgresql)
9. [Step 3: the analysis in SQL](#9-step-3-the-analysis-in-sql)
10. [Step 4: check the totals in Excel](#10-step-4-check-the-totals-in-excel)
11. [Step 5: the Power BI model, measures and pages](#11-step-5-the-power-bi-model-measures-and-pages)
12. [How the numbers were checked](#12-how-the-numbers-were-checked)
13. [What the business should do, and the limits](#13-what-the-business-should-do-and-the-limits)
14. [Questions people ask about this project](#14-questions-people-ask-about-this-project)
15. [Numbers to remember](#15-numbers-to-remember)

---

## 1. The project in one minute

**The question:** Which medicines and which US states are growing, and is the growth coming from more prescriptions or from a higher cost per prescription?

**Why a business cares:** A drug company, an insurer or a pharmacy chain plans in a very different way for each. More prescriptions means more stock and more staff. A higher cost means talks about price.

**The data:** Public data from Medicare, the US health insurance for people of 65 and over and some younger people with disabilities. It covers 3,625 medicines for 2020 to 2024.

**The answer:**

- Spend reached $288.67bn in 2024, 4.7% more than in 2023.
- For medicines still listed in 2024, spend grew by $94.58bn since 2020. $60.55bn is more prescriptions, $31.34bn is medicines that are new, and only $2.68bn is higher cost per claim.
- Ozempic grew most (+$11.51bn), almost all from more prescriptions.
- Among newer diabetes medicines, Washington (+278%) and Oregon (+267%) grew fastest.

**The flow of the whole project:**

```
CMS files (CSV)
   |  python/01_prepare_data.py     clean, reshape, check
   v
5 small CSV files = star schema (powerbi/data)
   |                         |
   |  sql/01, sql/02         |  read directly
   v                         v
PostgreSQL answers        Power BI model and 3 pages
   |
   |  python/02_make_excel_check.py
   v
Excel workbook that adds everything up again
```

Python, SQL, Excel and Power BI all work from the **same five files**. So if two of them disagree, the reason is the calculation and not the data.

## 2. What has been run and what has not

This matters. Never claim something that has not been done.

| Part | State |
|---|---|
| Both Python scripts | Run, and run a second time from a clean copy with exactly the same results |
| Both SQL files | Run on PostgreSQL 16, twice, same results |
| Excel check workbook | All formulas were calculated, in LibreOffice and not in Excel. All totals match SQL |
| Power BI model (tables, relationships, measures, four roles) | Written as text files. Microsoft's own model library reads it without errors |
| Three report pages | Written as text files. The format matches Microsoft's published rules |
| **Opening the report in Power BI Desktop** | **Not done yet.** The measures have never been calculated by Power BI |
| `powerbi/preview_*.png` | Pictures drawn in Python from the same data. They are not Power BI screenshots |
| A printable (paginated) report | Not made. It is an idea for later |

To finish it, follow `powerbi/OPEN_IN_POWER_BI.md` and compare the pages with `powerbi/expected_values.csv`.

## 3. How the problem was approached

1. **Split the question in two.** "Growing" can mean more prescriptions or more money per prescription. Spend is one times the other: `spend = claims × cost per claim`. So growth in spend can be split between the two.
2. **Look for a trustworthy source.** CMS, the agency that runs Medicare, publishes yearly totals for every medicine. It is official, free, and has both claims and spend.
3. **Learn how the file is built before adding anything up.** This is where the two big traps were found (part 7).
4. **Do the split for each medicine, not for the total.** The total hides that people move from cheap medicines to expensive ones.
5. **Keep national and state data apart.** The national number already includes the states.
6. **Check the same total in three tools.** Python, SQL and Excel must agree before a dashboard is built.
7. **Three pages for three readers.** An overview for a manager, one medicine for a brand team, and states for a sales team.

### Main choices, and what was not done

| Choice | Why | What was not done, and why |
|---|---|---|
| Star schema | Simple filters, fast, and easy to explain | One big flat table. It would repeat names thousands of times and mix national with state rows |
| 2020 to 2024 | The newest five years in the CMS file | Older years come from another file with some different names |
| Python for the cleaning | The file is wide (one block of columns per year) and has to be turned | Power Query can do it too, but Python makes the checks easy to repeat |
| Newer diabetes medicines on the state page | This is the state data that could be read and checked | All medicines by state. The CMS site did not open during the work, so the full state files could not be downloaded |
| Growth split with averages of both years | Nothing is left over, and neither year is favoured | Using only the 2020 price leaves a mixed remainder that is hard to explain |

## 4. Words to know

| Word | Meaning |
|---|---|
| Medicare Part D | The part of Medicare that pays for medicines from a pharmacy |
| CMS | Centers for Medicare and Medicaid Services, the agency that runs it |
| Claim | One prescription filled, first time or refill. It can cover 30 or 90 days |
| Spend / gross drug cost | What was paid at the pharmacy: by the plan, the government and the patient. **Before** rebates |
| Rebate | Money that the maker pays back later. It is mostly secret |
| Cost per claim | Spend divided by claims |
| Brand and generic name | Ozempic is the brand, semaglutide is the active ingredient |
| GLP-1, SGLT2, DPP-4 | Three families of newer medicines for type 2 diabetes, such as Ozempic, Jardiance and Januvia |
| Star schema | Fact tables (numbers) in the middle, dimension tables (who, when, what) around them |
| Fact table / dimension table | Events with numbers / the names used to filter and group them |
| Grain | What one row stands for. For example, "one medicine in one year" |
| Measure | A DAX formula that is worked out when somebody looks at the page |
| Calculated column | A DAX formula that is worked out once per row, when the data loads |
| Filter context | The filters that apply to one number: the year chosen, the bar it belongs to |
| Row-level security (RLS) | A rule that limits which rows a person can see |

## 5. The data, file by file

All files are in `data/raw`. Data made by the US government is free to use.

### cms_spending_by_drug_2020_2024.csv: 14,536 rows, the main file

"Medicare Part D Spending by Drug", published in 2026 with data up to 2024. The file was read from a copy that `moonlit-data` holds on GitHub.

One row is one medicine **and one maker**. The years sit side by side: there is a block of columns for each year.

| Column | Meaning | Ozempic, "Overall" row, 2020 |
|---|---|---|
| Brnd_Name | Brand name. A `*` at the end is a footnote mark | Ozempic |
| Gnrc_Name | Active ingredient | Semaglutide |
| Tot_Mftr | How many makers | 1 |
| Mftr_Name | The maker, or the word "Overall" | Overall |
| Tot_Spndng_2020 | Total spend | $1,455,812,267 |
| Tot_Dsg_Unts_2020 | Dosage units (tablets, millilitres) | 3,813,092 |
| Tot_Clms_2020 | Claims | 1,204,138 |
| Tot_Benes_2020 | Patients. Empty when 10 or fewer | 269,663 |
| Avg_Spnd_Per_... | Averages worked out by CMS | not used |
| Outlier_Flag_2020 | CMS marks unusual unit prices | not used |

The same columns come again for 2021, 2022, 2023 and 2024.

**Look at the "Overall" row.** Ozempic has two rows, "Overall" and "Novo Nordisk", with the same numbers. Metformin has one "Overall" row and a row for each of its makers. So every dollar is in the file twice.

### cms_spending_by_drug_2016_2020.csv: 13,570 rows

The same kind of file, published earlier. It is used for **one** thing: the true total for 2020 (see trap 2).

### state_diabetes_medicines_2019_2024.csv and state_diabetes_medicine_names.csv

Claims, 30-day fills and cost by state, medicine and year, for **47 newer diabetes medicines**. They come from the CMS file "Medicare Part D Prescribers by Geography and Drug". Another analyst, `udaytripathi51` on GitHub, added them up and shares the result.

| Column | Meaning |
|---|---|
| data_year | 2019 to 2024. This project uses 2020 to 2024 |
| state_fips | Official state number. Alabama is "01". The zero in front must stay |
| state_name | State |
| product_id | Links to the names file |
| total_claims, total_30day_fills, total_drug_cost | Claims, fills in units of 30 days, spend |

### cms_state_file_2024_glp1_extract.csv

A second, separate copy of a small part of the same CMS file, from `ayushgupta-15` on GitHub. It is used **only to check** the state numbers.

**Why trust data that other people hold?** Because it was checked, not just believed. The Ozempic claims for 2024, added up over 51 states, are 10,368,143 in both copies. And in every year the states add up to about 98% of the national CMS file.

## 6. Every file in the folder

| File | What it is |
|---|---|
| `README.md` | Short summary |
| `FULL_PROJECT_EXPLAINED.md` | This file |
| `run_all.py` | Runs all steps in order |
| `python/01_prepare_data.py` | Cleans the files and writes the star schema |
| `python/02_make_excel_check.py` | Builds the Excel check |
| `sql/01_load_star_schema.sql` | Creates and fills five tables |
| `sql/02_analysis.sql` | Seven questions in SQL |
| `outputs/01_*.csv` | Data checks |
| `outputs/02_*.csv` to `08_*.csv` | Results of the SQL questions |
| `excel/totals_check.xlsx` | Excel adds up the same data and compares it with SQL |
| `docs/findings_note.md` | Half a page for the commercial team |
| `powerbi/Drug Demand.pbip` | The file to open in Power BI Desktop |
| `powerbi/Drug Demand.SemanticModel` | Tables, relationships, measures and roles as text |
| `powerbi/Drug Demand.Report` | Three pages as text |
| `powerbi/data/*.csv` | The five star schema files |
| `powerbi/expected_values.csv` | What the measures should show |
| `powerbi/OPEN_IN_POWER_BI.md` | Steps to open and check it |

## 7. Step 1: clean in Python and build the star schema

**File:** `python/01_prepare_data.py`.

### 7.1 Keep one row per medicine (trap 1: double counting)

```python
raw = pd.read_csv(RAW / "cms_spending_by_drug_2020_2024.csv")
# TRAP: each drug has an "Overall" row AND one row per maker. Adding every row counts the money twice.
nat = raw[raw["Mftr_Name"] == "Overall"].copy()
nat["Brnd_Name"], nat["Gnrc_Name"] = clean_name(nat["Brnd_Name"]), clean_name(nat["Gnrc_Name"])
assert not nat.duplicated(["Brnd_Name", "Gnrc_Name"]).any()
```

- The script keeps only the "Overall" rows: 3,625 of 14,536.
- `clean_name` removes the `*` and extra spaces. Without this, "Stelara\*" and "Stelara" would be two medicines.
- `assert` stops the script if a brand and ingredient pair appears twice. It is a cheap alarm for the next time that the file changes.

**What happens without this step?** The 2024 total becomes $577.34bn instead of $288.67bn, exactly double.

### 7.2 Put medicines into groups

```python
GROUPS = [   # our own grouping of newer type 2 diabetes medicines, by the active ingredient
    ("GLP-1 (such as Ozempic)", r"semaglutide|tirzepatide|dulaglutide|liraglutide|exenatide|lixisenatide|albiglutide"),
    ("DPP-4 and SGLT2 together", r"empaglifloz\w*/linaglip|dapaglifloz\w*/saxaglip|ertuglifloz\w*/sitaglip"),
    ("SGLT2 (such as Jardiance)", r"empaglifloz|dapaglifloz|canaglifloz|ertuglifloz"),
    ("DPP-4 (such as Januvia)", r"sitaglip|saxaglip|linaglip|aloglip"),
]


def diabetes_group(brand, generic):
    # Left out: mixes with insulin, and the two brands sold for weight loss. The state file leaves them out too.
    if "insulin" in generic.lower() or brand in ("Wegovy", "Zepbound"):
        return "Other medicine"
```

- The group is found from the **active ingredient**, not from the brand. A new brand with the same ingredient is then grouped by itself.
- `r"...|..."` is a regular expression: "this or that or that".
- **The order matters.** A medicine with two ingredients, such as empagliflozin with linagliptin, would also match the single groups. So "DPP-4 and SGLT2 together" is tested first.
- Mixes with insulin, and the two brands sold for weight loss (Wegovy and Zepbound), are left out, because the state file leaves them out too. National and state groups then mean the same thing.

### 7.3 Build the medicine table

Names from both files are put together, made unique without looking at capital letters, and given a number, `drug_id`. Some brands have more than one ingredient. For those, the display name becomes "Brand (ingredient)", so that every name on the page is unique.

### 7.4 Turn the years from columns into rows

```python
fact = pd.concat([
    nat[["drug_id", f"Tot_Clms_{y}", f"Tot_Spndng_{y}", f"Tot_Benes_{y}"]]
    .set_axis(["drug_id", "claims", "spend", "patients"], axis=1).assign(year=y)
    for y in YEARS
]).dropna(subset=["spend"])
fact = fact[["year", "drug_id", "claims", "spend", "patients"]].sort_values(["year", "drug_id"])
```

This is called **unpivot** or wide to long. For each year, the script takes that year's three columns, gives them the plain names `claims`, `spend`, `patients`, and adds the year. Then it stacks the five pieces.

**Why?** With years as columns, a chart over time needs five measures and a slicer for the year is impossible. With years as rows, one measure is enough, and next year's data is just more rows.

`dropna(subset=["spend"])` removes years in which a medicine had no sales. The result has 16,192 rows: 2,887 medicines in 2020, 3,054 in 2021, 3,221 in 2022, 3,405 in 2023 and 3,625 in 2024.

**Empty patient counts.** CMS hides the count when a medicine had 10 patients or fewer. 544 values are empty. They stay empty. Writing 0 would be a lie: there were between 1 and 10.

### 7.5 The state table

`dtype={"state_fips": str}` keeps "01" from turning into 1. Each state gets a region (Northeast, Midwest, South, West) from the list of the US Census Bureau. The result has 8,258 rows for 51 areas: 50 states and Washington DC.

### 7.6 The five files

| File | One row is | Rows |
|---|---|---:|
| fact_drug_year.csv | one medicine in one year, national | 16,192 |
| fact_state_drug_year.csv | one medicine in one state in one year, newer diabetes medicines | 8,258 |
| dim_drug.csv | one medicine | 3,629 |
| dim_state.csv | one state | 51 |
| dim_year.csv | one year | 5 |

`dim_drug` has 3,629 rows and not 3,625, because four older diabetes medicines are in the state names but not in the national file.

### 7.7 The checks (trap 2: medicines that disappeared)

| check | value | what it means |
|---|---:|---|
| Rows in the CMS file | 14536.0 |  |
| Rows kept (Overall rows only) | 3625.0 | One per drug |
| 2024 spend, Overall rows, $bn | 288.67 | Correct total |
| 2024 spend if every row is added, $bn | 577.34 | Exactly double. This is the trap |
| 2020 spend in this file, $bn | 194.09 | Too low: the file lists only drugs still sold in 2024 |
| 2020 spend in the CMS file published earlier, $bn | 198.65 | Used as the true 2020 total |
| Patient counts hidden by CMS | 544.0 | 10 patients or fewer. Left blank, not set to zero |
| Ozempic 2024 claims, sum of 51 states | 10368143.0 |  |
| Ozempic 2024 claims, same states in a second copy of the CMS file | 10368143.0 | Must match the line above |
| Ozempic 2024 claims, national file | 10417182.0 | A little higher: also counts Puerto Rico, territories and unknown |

**Trap 2 in detail.** All 3,625 medicines in the file have sales in 2024. That is suspicious. In five years, some medicines must have been withdrawn. The reason: CMS lists only medicines of the newest year and shows their past. So the 2020 column misses everything that was gone by 2024.

The older CMS file has the full 2020. It says $198.65bn, not $194.09bn. This changes the growth:

- With the new file alone: 288.67 / 194.09 = **48.7%** growth.
- With the true 2020 total: 288.67 / 198.65 = **45.3%** growth.

This mistake is called **survivorship bias**: looking only at those who are still there. 2021, 2022 and 2023 are probably a little too low for the same reason. The project could not correct those, and says so.

**States against national:**

| year | state_claims | national_claims | states_as_pct_of_national |
|---:|---:|---:|---:|
| 2020 | 18511855 | 18869885 | 98.1 |
| 2021 | 21679168 | 22097286 | 98.11 |
| 2022 | 26594640 | 27114216 | 98.08 |
| 2023 | 36210482 | 36887084 | 98.17 |
| 2024 | 46359070 | 47222072 | 98.17 |

The states reach 98.1% to 98.2% of the national claims in every year. The rest is Puerto Rico, other territories, unknown places, and rows that CMS leaves out because a state had fewer than 11 claims. A steady gap is a good sign. A gap that jumps from year to year would point to a mistake.

## 8. Step 2: load the star schema into PostgreSQL

**File:** `sql/01_load_star_schema.sql`.

```sql
CREATE TABLE dim_year  (year INT PRIMARY KEY);
CREATE TABLE dim_state (state_id TEXT PRIMARY KEY, state TEXT, region TEXT);
CREATE TABLE dim_drug  (drug_id INT PRIMARY KEY, drug TEXT, brand TEXT, generic TEXT, diabetes_group TEXT);
CREATE TABLE fact_drug_year (
    year INT REFERENCES dim_year, drug_id INT REFERENCES dim_drug, claims BIGINT, spend NUMERIC, patients BIGINT,
    PRIMARY KEY (year, drug_id));
CREATE TABLE fact_state_drug_year (
    year INT REFERENCES dim_year, state_id TEXT REFERENCES dim_state, drug_id INT REFERENCES dim_drug, claims BIGINT, spend NUMERIC,
    PRIMARY KEY (year, state_id, drug_id));
```

- `REFERENCES` makes a **foreign key**. PostgreSQL then refuses a fact row with a medicine that is not in `dim_drug`. It is a free check of the Python step.
- The primary key of a fact table is made of its dimension keys. One medicine can have only one row a year.
- `state_id` is `TEXT` because of the zero in front.

## 9. Step 3: the analysis in SQL

**File:** `sql/02_analysis.sql`. These are the same questions that the dashboard answers. The SQL answers are used to check the dashboard.

### 9.1 Totals per year

```sql
WITH t AS (SELECT year, SUM(claims) AS claims, SUM(spend) AS spend FROM fact_drug_year GROUP BY year)
SELECT  year, claims, ROUND(spend, 2) AS spend, ROUND(spend / claims, 2) AS cost_per_claim,
        ROUND(100 * (spend / LAG(spend) OVER (ORDER BY year) - 1), 1) AS spend_growth_pct,
        ROUND(100.0 * (claims / (LAG(claims) OVER (ORDER BY year))::NUMERIC - 1), 1) AS claims_growth_pct
FROM t ORDER BY year
```

`LAG` fetches the year before. For claims, `::NUMERIC` is needed: both numbers are whole numbers, and in SQL 5 / 2 would give 2.

| year | claims | spend | cost_per_claim | spend_growth_pct | claims_growth_pct |
|---:|---:|---:|---:|---:|---:|
| 2020 | 1454422165 | 194092038339.14 | 133.45 |  |  |
| 2021 | 1483268229 | 213513349360.93 | 143.95 | 10.0 | 2.0 |
| 2022 | 1539211134 | 239779215689.48 | 155.78 | 12.3 | 3.8 |
| 2023 | 1616688565 | 275808918752.70 | 170.60 | 15.0 | 5.0 |
| 2024 | 1711657015 | 288667842058.40 | 168.65 | 4.7 | 5.9 |

**What it says:** Spend grew faster each year until 2023 (10.0%, 12.3%, 15.0%) and then slowed to 4.7%. Claims kept growing (5.9% in 2024). In 2024 the average cost per claim fell for the first time in this period, from $170.60 to $168.65.

### 9.2 The growth split: the heart of the project

For each medicine, with claims `c0` and `c1` and spend `s0` and `s1` in 2020 and 2024:

```
price in 2020 = s0 / c0          price in 2024 = s1 / c1

from more claims    = (c1 - c0) × average of the two prices
from cost per claim = (price 2024 - price 2020) × average of c0 and c1
```

The two parts always add up **exactly** to `s1 - s0`. If a medicine had no claims in 2020, there is no old price, so its whole 2024 spend counts as "new since 2020".

```sql
CREATE VIEW growth_split AS
WITH p AS (
    SELECT d.drug_id, d.drug, d.diabetes_group,
           COALESCE(a.claims, 0) AS c0, COALESCE(b.claims, 0) AS c1, COALESCE(a.spend, 0) AS s0, COALESCE(b.spend, 0) AS s1
    FROM dim_drug d
    LEFT JOIN fact_drug_year a ON a.drug_id = d.drug_id AND a.year = 2020
    LEFT JOIN fact_drug_year b ON b.drug_id = d.drug_id AND b.year = 2024
)
SELECT *, s1 - s0 AS change,
       CASE WHEN c0 > 0 AND c1 > 0 THEN (c1 - c0) * (s0 / c0 + s1 / c1) / 2 ELSE 0 END AS from_more_claims,
       CASE WHEN c0 > 0 AND c1 > 0 THEN (s1 / c1 - s0 / c0) * (c0 + c1) / 2 ELSE 0 END AS from_cost_per_claim,
       CASE WHEN c0 = 0 THEN s1 ELSE 0 END                                             AS from_new_medicines
FROM p;
```

- A **view** is a saved query. The next three questions use it.
- `LEFT JOIN` twice to the same fact table brings 2020 and 2024 side by side.
- `COALESCE(..., 0)` turns "no row" into 0.

**Worked example: Eliquis**

| | 2020 | 2024 |
|---|---:|---:|
| Claims | 14,847,081 | 24,061,332 |
| Spend | $9,936,069,814 | $20,774,929,225 |
| Cost per claim | $669.23 | $863.42 |

- Change in spend: $10.84bn.
- More claims: 9,214,251 × ($669.23 + $863.42) / 2 = 9,214,251 × $766.32 = **$7.06bn**.
- Cost per claim: $194.19 × (14,847,081 + 24,061,332) / 2 = $194.19 × 19,454,207 = **$3.78bn**.
- $7.06bn + $3.78bn = $10.84bn. Nothing is left over.

So about 65% of the growth of Eliquis is more prescriptions, and 35% is higher cost.

**The total:**

| spend_2020_bn | more_prescriptions_bn | new_medicines_bn | cost_per_claim_bn | spend_2024_bn | unexplained |
|---:|---:|---:|---:|---:|---:|
| 194.09 | 60.55 | 31.34 | 2.68 | 288.67 | 0.00 |

**Why the average is misleading.** The average cost per claim rose from $133.45 to $168.65, which is 26%. Many people would say "medicines became 26% more expensive". The split says something else. For the same medicine, prices changed by only $2.68bn in total. The average rose because people **moved to more expensive medicines**. This is called a **mix effect**.

A small example: 100 people take a $10 medicine. Next year, 50 of them take a $100 medicine instead. No price changed, but the average went from $10 to $55.

And the small $2.68bn is itself the result of two big moves: rises of $27.4bn and falls of $24.7bn. Insulin alone fell by $7.3bn, after makers cut its list prices.

### 9.3 The biggest changes

| list | drug | spend_2020_bn | spend_2024_bn | change_bn | more_prescriptions_bn | cost_per_claim_bn | new_medicine_bn |
|---|---|---:|---:|---:|---:|---:|---:|
| Grew most | Ozempic | 1.46 | 12.97 | 11.51 | 11.30 | 0.21 | 0.00 |
| Grew most | Eliquis | 9.94 | 20.77 | 10.84 | 7.06 | 3.78 | 0.00 |
| Grew most | Jardiance | 2.38 | 11.44 | 9.06 | 8.23 | 0.83 | 0.00 |
| Grew most | Mounjaro | 0.00 | 6.34 | 6.34 | 0.00 | 0.00 | 6.34 |
| Grew most | Farxiga | 0.74 | 5.29 | 4.55 | 4.29 | 0.26 | 0.00 |
| Grew most | Trelegy Ellipta | 1.49 | 5.29 | 3.81 | 3.40 | 0.41 | 0.00 |
| Grew most | Entresto | 1.20 | 4.02 | 2.82 | 2.20 | 0.62 | 0.00 |
| Grew most | Lenalidomide | 0.00 | 2.64 | 2.64 | 0.00 | 0.00 | 2.64 |
| Grew most | Vyndamax | 0.25 | 2.83 | 2.58 | 2.40 | 0.18 | 0.00 |
| Grew most | Stelara | 1.11 | 3.38 | 2.27 | 1.82 | 0.45 | 0.00 |
| Fell most | Lantus Solostar | 2.66 | 0.70 | -1.96 | 0.35 | -2.31 | 0.00 |
| Fell most | Levemir Flextouch | 1.55 | 0.00 | -1.55 | -0.97 | -0.58 | 0.00 |
| Fell most | Novolog Flexpen | 1.84 | 0.32 | -1.53 | -0.40 | -1.12 | 0.00 |
| Fell most | Symbicort | 1.98 | 0.60 | -1.38 | -0.84 | -0.54 | 0.00 |
| Fell most | Victoza 3-Pak | 1.55 | 0.20 | -1.34 | -1.12 | -0.22 | 0.00 |
| Fell most | Latuda | 1.32 | 0.04 | -1.28 | -1.33 | 0.06 | 0.00 |
| Fell most | Revlimid | 5.36 | 4.18 | -1.18 | -1.52 | 0.34 | 0.00 |
| Fell most | Advair Diskus | 1.16 | 0.07 | -1.09 | -0.76 | -0.33 | 0.00 |
| Fell most | Lantus | 1.06 | 0.14 | -0.92 | -0.25 | -0.67 | 0.00 |
| Fell most | Tecfidera | 1.05 | 0.16 | -0.89 | -0.90 | 0.00 | 0.00 |

**What to notice:**

- **Ozempic:** $11.30bn of $11.51bn is more prescriptions, which is 98%.
- **Mounjaro** is new, so all of it is in the last column.
- **Lenalidomide** is also "new", but it is the cheaper generic copy of **Revlimid**, which is in the "fell most" list. One replaced part of the other.
- **Lantus Solostar** had slightly more prescriptions, yet spend fell by $1.96bn, because its cost per claim dropped.

### 9.4 Ranks

`RANK() OVER (PARTITION BY f.year ORDER BY f.spend DESC)` ranks inside each year. `MAX(...) FILTER (WHERE year = 2020)` then puts two years side by side. This is a pivot in plain SQL.

| drug | rank_2020 | rank_2024 | share_2024_pct |
|---|---:|---:|---:|
| Eliquis | 1 | 1 | 7.2 |
| Ozempic | 20 | 2 | 4.5 |
| Jardiance | 8 | 3 | 4.0 |
| Mounjaro |  | 4 | 2.2 |
| Xarelto | 3 | 5 | 2.2 |
| Trulicity | 5 | 6 | 1.9 |
| Trelegy Ellipta | 19 | 7 | 1.8 |
| Farxiga | 55 | 8 | 1.8 |
| Humira(Cf) Pen | 9 | 9 | 1.5 |
| Revlimid | 2 | 10 | 1.4 |

Ozempic went from rank 20 to rank 2. Farxiga went from 55 to 8.

### 9.5 Newer diabetes medicines by group

| diabetes_group | year | claims | spend_bn | cost_per_claim |
|---|---:|---:|---:|---:|
| DPP-4 (such as Januvia) | 2020 | 8421986 | 6.63 | 787 |
| DPP-4 (such as Januvia) | 2021 | 8001419 | 6.88 | 860 |
| DPP-4 (such as Januvia) | 2022 | 7501633 | 6.90 | 920 |
| DPP-4 (such as Januvia) | 2023 | 7007956 | 6.80 | 970 |
| DPP-4 (such as Januvia) | 2024 | 6905291 | 6.16 | 892 |
| DPP-4 and SGLT2 together | 2020 | 84359 | 0.08 | 900 |
| DPP-4 and SGLT2 together | 2021 | 121280 | 0.11 | 929 |
| DPP-4 and SGLT2 together | 2022 | 164841 | 0.16 | 977 |
| DPP-4 and SGLT2 together | 2023 | 208318 | 0.22 | 1036 |
| DPP-4 and SGLT2 together | 2024 | 252335 | 0.24 | 962 |
| GLP-1 (such as Ozempic) | 2020 | 5822125 | 7.02 | 1206 |
| GLP-1 (such as Ozempic) | 2021 | 7667603 | 9.95 | 1298 |
| GLP-1 (such as Ozempic) | 2022 | 10158264 | 13.91 | 1370 |
| GLP-1 (such as Ozempic) | 2023 | 16235030 | 22.21 | 1368 |
| GLP-1 (such as Ozempic) | 2024 | 21621939 | 27.21 | 1259 |
| SGLT2 (such as Jardiance) | 2020 | 4541415 | 3.99 | 878 |
| SGLT2 (such as Jardiance) | 2021 | 6306984 | 6.03 | 956 |
| SGLT2 (such as Jardiance) | 2022 | 9289478 | 9.41 | 1013 |
| SGLT2 (such as Jardiance) | 2023 | 13435780 | 14.24 | 1060 |
| SGLT2 (such as Jardiance) | 2024 | 18442507 | 17.96 | 974 |

GLP-1 medicines grew from $7.02bn to $27.21bn. DPP-4 medicines, the older of these families, lost prescriptions every year.

### 9.6 States

The same split is done inside each state. The result has all 51 areas. Here are the first ten:

| state | region | spend_2020_mn | spend_2024_mn | spend_growth_pct | claims_growth_pct | cost_per_claim_2020 | cost_per_claim_2024 |
|---|---|---:|---:|---:|---:|---:|---:|
| Washington | West | 210 | 792 | 278 | 229 | 994 | 1140 |
| Oregon | West | 120 | 440 | 267 | 238 | 1014 | 1100 |
| Rhode Island | Northeast | 40 | 142 | 257 | 210 | 823 | 949 |
| Colorado | West | 145 | 517 | 256 | 209 | 997 | 1147 |
| Arkansas | South | 139 | 495 | 256 | 209 | 845 | 973 |
| Utah | West | 82 | 288 | 252 | 207 | 966 | 1105 |
| Idaho | West | 67 | 233 | 250 | 205 | 949 | 1088 |
| Michigan | Midwest | 544 | 1828 | 236 | 190 | 985 | 1143 |
| Oklahoma | South | 205 | 681 | 232 | 184 | 897 | 1051 |
| Wisconsin | Midwest | 250 | 806 | 222 | 177 | 962 | 1120 |

And the last five:

| state | region | spend_2020_mn | spend_2024_mn | spend_growth_pct | claims_growth_pct | cost_per_claim_2020 | cost_per_claim_2024 |
|---|---|---:|---:|---:|---:|---:|---:|
| Delaware | South | 73 | 189 | 159 | 126 | 1120 | 1284 |
| Pennsylvania | Northeast | 915 | 2352 | 157 | 118 | 892 | 1049 |
| Hawaii | West | 85 | 214 | 151 | 123 | 1154 | 1303 |
| New Jersey | Northeast | 588 | 1434 | 144 | 107 | 953 | 1124 |
| New York | Northeast | 1639 | 3987 | 143 | 100 | 895 | 1086 |

**What it says:** Growth is high everywhere, at least 143%. In dollars, California ($4,666 million), Texas and New York are still the biggest. **Growth in percent and size in dollars are two different questions.**

### 9.7 Regions

| region | spend_2020_bn | spend_2024_bn | growth_pct |
|---|---:|---:|---:|
| Midwest | 3.54 | 10.69 | 202 |
| South | 7.13 | 21.03 | 195 |
| West | 3.08 | 8.92 | 189 |
| Northeast | 3.96 | 10.21 | 158 |

## 10. Step 4: check the totals in Excel

**File:** `python/02_make_excel_check.py` makes `excel/totals_check.xlsx`. It has two sheets.

- **Data:** all 16,192 rows of the national fact table.
- **Totals check:** formulas that add up the data again, next to the SQL answers.

The main formula:

```
=SUMIFS(Data!$D$2:$D$16193, Data!$A$2:$A$16193, A5)
```

It reads: add up column D (claims) where column A (year) equals the year in A5. The `$` signs keep the ranges fixed when the formula is copied down.

The SQL answers are typed numbers in blue. The Excel results are formulas in black. A third column shows the difference, and `=IF(AND(D5=0,G5=0),"Yes","No")` gives the verdict. **All five years say "Yes".**

The second block repeats the growth split for the ten medicines that grew most, and checks that the parts add up to the change. All ten say "Yes".

**Why do this at all?** Many teams trust only what they can see in Excel. If a manager asks "how do you know?", this file is the answer.

**A task to try:** insert a pivot table on the Data sheet with Year in rows and Spend in values. It must give the same totals.

## 11. Step 5: the Power BI model, measures and pages

> Reminder: this part has been written and checked as files. It has not been opened in Power BI Desktop yet.

### 11.1 Relationships

```
dim_year  1 ---- * fact_drug_year          (year)
dim_drug  1 ---- * fact_drug_year          (drug_id)
dim_year  1 ---- * fact_state_drug_year    (year)
dim_drug  1 ---- * fact_state_drug_year    (drug_id)
dim_state 1 ---- * fact_state_drug_year    (state_id)
```

Two fact tables share the year and the medicine table. This is sometimes called a galaxy. `dim_state` is linked only to the state table, so choosing a state never changes a national number. That is correct, because the national table has no states.

### 11.2 How the files are read

Each table has a short Power Query: `Csv.Document`, then `Table.PromoteHeaders`, then `Table.TransformColumnTypes`. The folder is a parameter called `DataFolder`. The key columns are hidden from report users.

### 11.3 Measures for the national table

```dax
Spend = SUM(fact_drug_year[spend])
```
```dax
Claims = SUM(fact_drug_year[claims])
```
Simple sums. Everything else is built from these two.

```dax
Cost per claim = DIVIDE([Spend], [Claims])
```
Total divided by total. `DIVIDE` returns empty when the bottom is zero, and a plain `/` would show an error. Expected for 2024: $168.65.

```dax
Spend last year =
VAR thisYear = MAX(dim_year[year])
RETURN CALCULATE([Spend], REMOVEFILTERS(dim_year), dim_year[year] = thisYear - 1)
```
- `VAR` stores a value once. `MAX(dim_year[year])` is the year of the current bar, row or slicer.
- `REMOVEFILTERS(dim_year)` takes the year filter away. Then the new filter asks for one year earlier.
- `DATEADD` is not used, because the model has years and no dates.

```dax
Spend growth % = DIVIDE([Spend] - [Spend last year], [Spend last year])
```
Expected for 2024: 4.7%. **One year has to be chosen.** With no year chosen, `Spend` adds up all five years and the result makes no sense.

```dax
Share of spend % = DIVIDE([Spend], CALCULATE([Spend], REMOVEFILTERS(dim_drug)))
```
The bottom is the spend of all medicines in the same year, because only the medicine filter is removed. Expected for Ozempic in 2024: 4.5%.

```dax
Rank by spend = IF(HASONEVALUE(dim_drug[drug]) && NOT ISBLANK([Spend]), RANKX(ALL(dim_drug), [Spend],, DESC))
```
- `RANKX` goes through all medicines, works out `Spend` for each, and finds the place of the current one.
- `ALL(dim_drug)` is needed. Without it, each medicine would be compared only with itself and always be number 1.
- `HASONEVALUE` leaves the total row empty, because a total has no rank.

```dax
Change since 2020 = CALCULATE([Spend], dim_year[year] = 2024) - CALCULATE([Spend], dim_year[year] = 2020)
```
Always 2024 minus 2020, whatever year the reader chooses, because `CALCULATE` replaces the year filter. Expected: $94.58bn.

```dax
From more prescriptions =
SUMX(
    VALUES(dim_drug[drug_id]),
    VAR claimsStart = CALCULATE([Claims], dim_year[year] = 2020) + 0
    VAR claimsEnd = CALCULATE([Claims], dim_year[year] = 2024) + 0
    VAR spendStart = CALCULATE([Spend], dim_year[year] = 2020) + 0
    VAR spendEnd = CALCULATE([Spend], dim_year[year] = 2024) + 0
    RETURN IF(claimsStart > 0 && claimsEnd > 0, (claimsEnd - claimsStart) * (DIVIDE(spendStart, claimsStart) + DIVIDE(spendEnd, claimsEnd)) / 2)
)
```
This is the growth split in DAX.

- `VALUES(dim_drug[drug_id])` is the list of medicines that are visible now. For one bar it is one medicine. For the total it is all of them.
- `SUMX` goes through that list, does the calculation for each medicine, and adds up the results. **This is the key.** Doing the calculation once on the total would mix the medicines and give a wrong split.
- `CALCULATE` inside `SUMX` turns the current medicine into a filter. This is called **context transition**.
- `+ 0` turns an empty value into 0, so that the comparison `> 0` works as intended.

Expected: $60.55bn.

```dax
From cost per claim =
SUMX(
    VALUES(dim_drug[drug_id]),
    VAR claimsStart = CALCULATE([Claims], dim_year[year] = 2020) + 0
    VAR claimsEnd = CALCULATE([Claims], dim_year[year] = 2024) + 0
    VAR spendStart = CALCULATE([Spend], dim_year[year] = 2020) + 0
    VAR spendEnd = CALCULATE([Spend], dim_year[year] = 2024) + 0
    RETURN IF(claimsStart > 0 && claimsEnd > 0, (DIVIDE(spendEnd, claimsEnd) - DIVIDE(spendStart, claimsStart)) * (claimsStart + claimsEnd) / 2)
)
```
The same pattern with the price part. Expected: $2.68bn.

```dax
From new medicines =
SUMX(
    VALUES(dim_drug[drug_id]),
    VAR claimsStart = CALCULATE([Claims], dim_year[year] = 2020) + 0
    VAR claimsEnd = CALCULATE([Claims], dim_year[year] = 2024) + 0
    VAR spendStart = CALCULATE([Spend], dim_year[year] = 2020) + 0
    VAR spendEnd = CALCULATE([Spend], dim_year[year] = 2024) + 0
    RETURN IF(claimsStart = 0, spendEnd)
)
```
Only medicines without claims in 2020. Expected: $31.34bn.

### 11.4 Measures for the state table

```dax
State spend = SUM(fact_state_drug_year[spend])
```
```dax
State claims = SUM(fact_state_drug_year[claims])
```
```dax
State cost per claim = DIVIDE([State spend], [State claims])
```
The word "State" is in the name on purpose. Nobody should mix them up with the national measures, which cover all medicines.

```dax
State growth since 2020 % =
VAR spendStart = CALCULATE([State spend], dim_year[year] = 2020)
VAR spendEnd = CALCULATE([State spend], dim_year[year] = 2024)
RETURN DIVIDE(spendEnd - spendStart, spendStart)
```
Expected for Washington: 278%.

```dax
State spend 2024 = CALCULATE([State spend], dim_year[year] = 2024)
```
```dax
State cost per claim 2024 = CALCULATE([State cost per claim], dim_year[year] = 2024)
```
Fixed to 2024, so that the state page always shows the newest year. Expected: $50.85bn in total, and $1,140 for Washington.

```dax
State from more prescriptions =
SUMX(
    VALUES(dim_drug[drug_id]),
    VAR claimsStart = CALCULATE([State claims], dim_year[year] = 2020) + 0
    VAR claimsEnd = CALCULATE([State claims], dim_year[year] = 2024) + 0
    VAR spendStart = CALCULATE([State spend], dim_year[year] = 2020) + 0
    VAR spendEnd = CALCULATE([State spend], dim_year[year] = 2024) + 0
    RETURN IF(claimsStart > 0 && claimsEnd > 0, (claimsEnd - claimsStart) * (DIVIDE(spendStart, claimsStart) + DIVIDE(spendEnd, claimsEnd)) / 2)
)
```
The same split, inside the chosen state. The total row is worked out for all states together, medicine by medicine. So it can differ a little from the sum of the rows above it. That is normal for this kind of measure.

### 11.5 Number format

`\$#,0.00,,,"bn"` shows billions. Each comma after the number divides by 1,000, so three commas divide by one billion. The real value does not change, only how it looks.

### 11.6 Who sees what: four roles

Each role has one rule on `dim_state`, for example:

```dax
dim_state[region] = "South"
```

The rule filters `dim_state`, and the relationship passes the filter on to the state fact table. A South manager sees $21.03bn on the state page and not $50.85bn. The national pages do not change, because `dim_state` is not linked to the national table.

- **Test it:** Modeling > View as > South manager.
- **In a real company:** after publishing, people are added to each role in the Power BI service. With many regions, one role with a table of email addresses and `USERPRINCIPALNAME()` is easier to keep up. It is not built here, because it would need made-up email addresses.

### 11.7 The three pages

**Page 1, Overview**

| Part | What it shows |
|---|---|
| Year list | Changes the four cards. **Choose 2024 first** |
| Four cards | Spend, growth on last year, prescriptions filled, cost per claim |
| Columns | Spend by year |
| Stacked bars | Where growth came from, by medicine group |
| Large stacked bars | The ten medicines that grew most, split into the three reasons |

The top ten is made with a **Top N filter** on `Change since 2020`. The stacked bar was chosen because the reader sees two things at once: how much a medicine grew (length) and why (colour).

**Page 2, One medicine**

A list to choose a medicine, three small column charts (spend, prescriptions, cost per claim) and a table for each year with rank, share and growth. Three charts are used and not one chart with two axes, because two axes can be made to show anything.

**Page 3, States**

Bars for the 15 fastest growing states, a scatter chart of growth against cost per claim with bubble size for spend, and a table of all states. Two lists filter by region and medicine group. A map was not used: big empty states would catch the eye, and small ones such as Rhode Island would not be seen.

## 12. How the numbers were checked

1. **Against the source:** the "Overall" rows and the maker rows add up to the same total, which proves the double counting.
2. **Two copies of the state data:** Ozempic claims for 2024 are the same, 10,368,143.
3. **States against national:** 98.1% to 98.2% in every year.
4. **Three tools:** Python, SQL and Excel give the same totals for all five years.
5. **The split adds up:** $0.00 is unexplained.
6. **Rerun from zero:** a clean copy gave identical output files.
7. **Expected values:** 16 values for Power BI were worked out in Python.

## 13. What the business should do, and the limits

**What to do**

1. Plan stock and staff on prescription growth, state by state.
2. Watch the medicines that fall. Lantus Solostar, Levemir Flextouch, Novolog Flexpen and Symbicort lost $6.4bn between them.
3. Before ranking states on potential, add the number of Medicare members in each state.

**Limits**

- **Cost is before rebates.** Real spending is lower, and for some medicines much lower.
- **A claim is not a fixed amount.** If people move from 30-day to 90-day supplies, the cost per claim goes up although no price changed.
- **"New since 2020"** also holds new names and generic copies, not only new inventions.
- **2020 to 2023 are slightly too low** in the main file (trap 2).
- **The state page is only about newer diabetes medicines.**
- **It is about the US**, and mostly about older people.
- CMS leaves out small state counts for privacy.

**What could come next:** the full state file for all medicines, members per state, and a comparison by 30-day fills and not by claims.

## 14. Questions people ask about this project

**What was the hardest part?** Seeing that the file lists only medicines that still exist. Nothing in the file warns about it. It came out because no medicine ever disappeared, which is not normal.

**Why a star schema?** Each name is stored once, filters flow in one direction, and the measures stay short.

**Why two fact tables?** They have a different grain. One is national for all medicines, the other is by state for 47 medicines. In one table, the same prescriptions would be counted twice.

**What is the difference between SUM and SUMX?** `SUM` adds up a column. `SUMX` goes row by row (or medicine by medicine), does a calculation, and adds up the results.

**What does CALCULATE do?** It works out a measure after changing the filters.

**What is the difference between ALL, REMOVEFILTERS and ALLSELECTED?** `REMOVEFILTERS` takes filters away. `ALL` does the same inside `CALCULATE` and can also give back a full table. `ALLSELECTED` keeps what the reader chose on the page and removes only the filter of the single bar or row.

**Measure or calculated column?** Growth, share and rank depend on what the reader chooses, so they must be measures. A fixed label, such as the medicine group, belongs in a column. Here it was made in Python.

**Why average the two years in the split?** Using only the 2020 price gives one answer, using only the 2024 price gives another. The average treats both the same and leaves nothing over.

**How would you explain the result to a manager?** "We are not paying much more for the same medicine. More people are taking the expensive ones."

**What if the Power BI total does not match SQL?** First look for a filter on the page. Then check the row count of the table, then the relationships, then the measure. `expected_values.csv` shows which number is off.

**How would you refresh it next year?** Put the new CMS file in the folder, change the file name and the years in the Python script, run it, and refresh. Because years are rows, no measure for totals changes. The measures with 2020 and 2024 in them need the new end year.

**What would you improve?** The start and end year should be choices on the page and not fixed in the measures.

**Why is the patient count not used?** Some are hidden, and one patient can take several medicines, so patients cannot be added up over medicines.

## 15. Numbers to remember

| Number | What it is |
|---:|---|
| 3,625 | medicines in 2024 |
| $288.67bn | spend in 2024 |
| 4.7% | growth from 2023 to 2024 |
| $94.58bn | growth since 2020, medicines still listed |
| $60.55bn / $31.34bn / $2.68bn | more prescriptions / new medicines / higher cost per claim |
| 26% | rise of the average cost per claim, mostly because of the mix |
| $11.51bn, 98% | growth of Ozempic, and the part that is more prescriptions |
| 35% | part of the growth of Eliquis that is higher cost |
| $577.34bn | the wrong total if every row is added |
| 45.3%, not 48.7% | true growth, after adding the medicines that disappeared |
| 278% / 143% | growth in Washington / New York, newer diabetes medicines |
| 18 | DAX measures |
