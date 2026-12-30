# Which areas around Hyderabad have the most unbilled homes, and is it improving?

**Want every detail?** [FULL_PROJECT_EXPLAINED.md](FULL_PROJECT_EXPLAINED.md) explains the data, each step, each decision and each number.

A personal Excel project on public electricity data for Hyderabad and southern Telangana, June 2021 to November 2026. Tools: Excel, Power Query, Python for checks.

## What I found

| Question | Answer |
|---|---|
| How many homes are not billed? | **664,512 of 8.94 million** in November 2026, which is 7.43%. |
| Is it improving? | It did, then it stopped. The share fell from 9.91% (Jun 2021) to 7.96% (Jun 2022), and has moved between 7.4% and 7.7% since the start of 2023. |
| Who drove the improvement? | Three circles: Wanaparthy, Mahaboobnagar and Nagarkurnool each fell by 16 to 18 points. |
| Where is the problem now? | Outside the city. Ten mostly rural circles hold **31% of homes but 62% of the unbilled ones**. Their average is 14.6%, against 4.2% elsewhere. |
| Which single areas stand out? | Balaji Nagar (6,404 unbilled homes a month) is the largest. Tirumalagiri Sagar has the highest share, 38.9%. |

![Report preview](excel/report_preview.png)

*Preview made with LibreOffice. Excel may draw the charts slightly differently.*

## The data

- TGSPDCL domestic consumption files from Open Data Telangana (Open Government Licence India). 66 monthly CSV files, 999,729 rows.
- The portal did not open for me, so I used a copy on GitHub (`Adeen0504/Telangana_Domestic_Electricity_Consumption`). I compared two months with copies held by two other people: July 2026 and October 2025 give the same totals.

## How it works

| Step | File | What it does |
|---|---|---|
| 1 | `python/01_check_files.py` | Checks each month: missing columns, repeats, text in number columns, blanks, missing months |
| 2 | `python/02_build_summary.py` | Cleans 66 files and saves four small tables |
| 3 | `python/03_make_workbook.py` | Builds the workbook. The report page is all live formulas: SUMIFS, INDEX, MATCH, LARGE, EDATE |
| 4 | `excel/power_query_steps.txt` | Does the import inside Excel, from the folder to the data model |
| 5 | `excel/refresh_and_save_pdf.bas` | Small macro: refresh, then save the page as a PDF |
| Tests | `tests/test_checks.py` | Breaks a file on purpose in different ways and makes sure the checks notice |

## Run it

1. `pip install pandas openpyxl pytest`, then `python run_all.py`. It unpacks the data first.
2. Open `excel/unbilled_homes_report.xlsx` and change the yellow cells.
3. Do the Power Query steps and import the macro. **Both are written but not yet run in Excel**, so follow the check at the end of each.

## What I found wrong in the data

1. **Repeats.** August 2025 holds 2,695 exact repeats. Left in, they add 1.5 million homes that do not exist.
2. **A blank that means zero.** In 19,513 rows the billed count is blank. Units are zero in every one of them, and no row in the data says "0 billed". So blank means nobody was billed. Skipping these rows would hide the worst areas.
3. **Negative units.** 1,286 rows, which look like corrections to old bills. They do not affect this report.

## Limits

- **Unbilled is not the same as money lost.** The data does not say why a home was not billed.
- Only homes are covered, not shops, farms or factories.
