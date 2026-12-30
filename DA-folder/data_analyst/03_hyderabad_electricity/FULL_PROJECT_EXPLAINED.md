# Hyderabad unbilled electricity: the full project explained

This file explains the whole project from the first question to the last formula. The README is the short version. This is the long one.

**How to read it:** go through parts 1 to 5 first. Then open the Python files and the workbook beside parts 7 to 11 and follow along. Parts 15 and 16 are for revision.

## Contents

1. [The project in one minute](#1-the-project-in-one-minute)
2. [What has been run and what has not](#2-what-has-been-run-and-what-has-not)
3. [How the problem was approached](#3-how-the-problem-was-approached)
4. [Words to know](#4-words-to-know)
5. [The data](#5-the-data)
6. [Every file in the folder](#6-every-file-in-the-folder)
7. [Step 1: check every file](#7-step-1-check-every-file)
8. [The two decisions that change the answer](#8-the-two-decisions-that-change-the-answer)
9. [Step 2: clean and build small tables](#9-step-2-clean-and-build-small-tables)
10. [Step 3: the Excel report, sheet by sheet](#10-step-3-the-excel-report-sheet-by-sheet)
11. [Step 4: Power Query and the macro](#11-step-4-power-query-and-the-macro)
12. [Results](#12-results)
13. [How the numbers were checked](#13-how-the-numbers-were-checked)
14. [What the company should do, and the limits](#14-what-the-company-should-do-and-the-limits)
15. [Questions people ask about this project](#15-questions-people-ask-about-this-project)
16. [Numbers to remember](#16-numbers-to-remember)

---

## 1. The project in one minute

**The question:** How many homes around Hyderabad have an electricity connection but got no bill, where are they, and is it getting better?

**Why a business cares:** An electricity company is paid through its bills. A home without a bill may be using power that nobody pays for, or it may be empty. Either way, the company wants to know.

**The data:** Public files from TGSPDCL, the power company for Hyderabad and southern Telangana. 66 monthly files, June 2021 to November 2026, 999,729 rows.

**The answer:**

- In November 2026, 664,512 of 8,942,966 homes were not billed: 7.43%.
- It got better at first, from 9.91% in June 2021 to 7.96% in June 2022. Since the start of 2023 it has hardly moved.
- Ten mostly rural circles hold 31% of all homes but 62% of the unbilled ones.

**The flow of the whole project:**

```
66 monthly CSV files
   |  python/01_check_files.py      is each file fit to use?
   v
   |  python/02_build_summary.py    clean, add up
   v
4 small tables (outputs)
   |  python/03_make_workbook.py    build the workbook
   v
Excel report: live formulas, 2 lists, 2 charts

Inside Excel, still to be run once:
   excel/power_query_steps.txt      read the folder with one Refresh
   excel/refresh_and_save_pdf.bas   macro: refresh and save as PDF
```

## 2. What has been run and what has not

This matters. Never claim something that has not been done.

| Part | State |
|---|---|
| All three Python scripts | Run, and run a second time from a clean copy with the same results |
| Seven tests of the checks | Run. All pass |
| Formulas in the workbook (2,259) | Calculated in LibreOffice. Every result was compared with a separate calculation in Python and matches |
| Look of the report in Excel | Seen in LibreOffice only. Excel may draw the charts a little differently |
| **Power Query code** | **Written, but not run in Excel yet** |
| **Macro** | **Written, but not run in Excel yet** |
| Pivot table on the data model | A step in the Power Query guide. Not made yet |

The guide in `excel/power_query_steps.txt` ends with two numbers to compare. If they match, the import works.

## 3. How the problem was approached

1. **Define "unbilled".** The files have total connections and billed connections. Unbilled = total minus billed. The unbilled share = unbilled divided by total.
2. **Do not call it "loss".** The data does not say why a home was not billed. Many people would jump to "theft" or "lost money". The project does not.
3. **Check the files before adding them up.** 66 files were made in 66 different months. One bad file can spoil the trend.
4. **Look at strange values before deciding about them.** Two of them change the answer (part 8).
5. **Use both a count and a share.** The count shows where most homes are. The share shows where the problem is worst.
6. **Compare fairly over time.** Electricity use goes up and down with the seasons. So the area tables compare the **last 12 months** with the **12 months before**, and not one month with the month before.
7. **Give the reader one page.** A manager should see the answer in ten seconds and be able to choose a circle.

### Main choices, and what was not done

| Choice | Why | What was not done, and why |
|---|---|---|
| Excel for the report | Most offices use it, and it works without a licence for another tool | Power BI is used in the other projects |
| Python for checks and cleaning | A million rows is heavy for a sheet, and checks have to run the same way each month | Checking by eye. Nobody can do that for 66 files |
| Small summary tables in the workbook | Fast, and a small file | Pasting a million rows. A sheet holds 1,048,576 rows at most |
| Only sections with 1,000 or more connections in the ranking | In a tiny section, ten homes can move the share a lot | Ranking all of them. The list would be full of tiny places |
| Homes only | The files cover the domestic category | Shops, farms and factories are in other files |

## 4. Words to know

| Word | Meaning |
|---|---|
| TGSPDCL | Telangana Southern Power Distribution Company Limited |
| Connection / service | One electricity meter. The data calls it a service. This project says "home" for a domestic one |
| Billed service | A connection that got a bill in that month |
| Unit | One kilowatt-hour (kWh) of electricity |
| Load | The most power that the homes are allowed to draw at one time, in kilowatts |
| Circle > division > subdivision > section > area | How the company divides its region, from large to small. There are 20 circles |
| Percentage point | The difference between two percentages. From 9.91% to 7.43% is 2.48 points |
| Duplicate / repeated row | A row that is exactly the same as another |
| Median | The middle value. One extreme month does not move it |
| Data model | A store inside Excel that is not on a sheet and can hold many millions of rows |
| Power Query | The part of Excel that reads and cleans data, and repeats the steps with one Refresh |
| Unit test | A small program that checks another program |

## 5. The data

**Source:** Open Data Telangana, the state's open data site, file group "TGSPDCL domestic consumption". Licence: Open Government Licence India, which allows reuse with credit.

**How it was read:** The site did not open during the work. The files were read from a copy on GitHub held by `Adeen0504` (`Telangana_Domestic_Electricity_Consumption`).

**Can the copy be trusted?** Two months were compared with copies that two other people hold. July 2026: 15,947 rows, 8,867,827 connections, the same in both. October 2025: 15,724 domestic rows and 8,725,838 connections, also the same in both.

**One file is one month.** The month is only in the file name (`Jul 2026.csv`), not in a column.

**One row is one area in that month.** The columns:

| Column | Meaning | Example |
|---|---|---|
| circle | Largest unit | BANJARA HILLS |
| division | | GREEN LANDS |
| subdivision | | GREENLANDS |
| section | The local office | GREENLANDS |
| area | Smallest unit | B.S.MAKTHA |
| catdesc | Category. Always DOMESTIC here | DOMESTIC |
| catcode | Category number. Always 1 | 1 |
| totservices | All connections | 603 |
| billdservices | Connections that got a bill | 588 |
| units | Units sold | 92376 |
| load | Allowed load in kW | 779.22 |

In this example, 603 - 588 = 15 homes were not billed, which is 2.5%.

**Size:** 66 files, 999,729 rows, about 89 MB. A month has between 14,005 rows (June 2021) and 16,029 rows (November 2026). August 2025 has 18,337, and that is the first sign that something is wrong with it.

## 6. Every file in the folder

| File | What it is |
|---|---|
| `README.md` | Short summary |
| `FULL_PROJECT_EXPLAINED.md` | This file |
| `run_all.py` | Unpacks the data, then runs all three steps |
| `data/raw/monthly.zip` | The 66 monthly files |
| `python/checks.py` | The check rules and the cleaning rules, in one place |
| `python/01_check_files.py` | Uses the checks on every file |
| `python/02_build_summary.py` | Cleans and adds up |
| `python/03_make_workbook.py` | Builds the Excel report |
| `tests/test_checks.py` | Seven tests with files that are broken on purpose |
| `outputs/01_file_checks.csv` | One line per file |
| `outputs/02_month.csv` | One line per month |
| `outputs/02_circle_month.csv` | One line per circle and month (1,320 lines) |
| `outputs/02_section_12_months.csv` | One line per section, last 12 months and 12 before (484 lines) |
| `excel/unbilled_homes_report.xlsx` | The report |
| `excel/report_preview.png` | A picture of the report, made with LibreOffice |
| `excel/power_query_steps.txt` | How to do the import inside Excel, with the code |
| `excel/refresh_and_save_pdf.bas` | The macro |
| `docs/findings_note.md` | Half a page for the billing head |

## 7. Step 1: check every file

**Files:** `python/checks.py` and `python/01_check_files.py`.

Every column is first read **as text** (`dtype=str`). If pandas were allowed to guess the type, a word in a number column could slip through or change the whole column without a warning.

```python
def check_file(df, name):
    """Return one dictionary of findings for a monthly file. 'problem' is empty when the file can be used."""
    df = df.rename(columns=lambda c: c.strip().lower())
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        return {"file": name, "rows": len(df), "problem": "Missing columns: " + ", ".join(missing)}
    num = df[NUMBERS].apply(pd.to_numeric, errors="coerce")
    text_in_numbers = int((num.isna() & df[NUMBERS].notna()).sum().sum())
    repeated = int(df.duplicated(COLUMNS).sum())
    billed_blank = num["billdservices"].isna()
    problems = []
    if text_in_numbers:
        problems.append(f"{text_in_numbers} number cells hold text")
    if num["totservices"].isna().any():
        problems.append("blank total connections")
    if (num["billdservices"] > num["totservices"]).any():
        problems.append("more billed than total connections")
    if (billed_blank & (num["units"].fillna(0) != 0)).any():
        problems.append("billed count is blank although units were sold")
    return {
        "file": name, "rows": len(df), "repeated_rows": repeated,
        "blank_billed_count": int(billed_blank.sum()),
        "negative_units": int((num["units"] < 0).sum()),
        "connections": int(num["totservices"].sum()),
        "problem": "; ".join(problems),
    }
```

Reading it from top to bottom:

- `rename(...)` makes column names small letters without spaces, so that "Units " and "units" are the same.
- **Missing columns** stop the check at once. Nothing else makes sense then.
- `pd.to_numeric(..., errors="coerce")` turns text into numbers. What cannot be turned becomes empty.
- `num.isna() & df[NUMBERS].notna()` finds cells that **became** empty but were not empty before. Those hold text such as "five hundred".
- `duplicated(COLUMNS)` counts exact repeats.
- **More billed than total** is impossible, so it is a problem.
- **Billed count is blank although units were sold** would mean that the blank hides a real number. Then the rule "blank = 0" would be wrong.

Some findings stop a file (`problem`). Others are only counted: repeats, blanks and negative units. They can be handled.

### Checks across files

```python
months = pd.to_datetime(report["file"], format="%b %Y")
missing_months = pd.date_range(months.min(), months.max(), freq="MS").difference(months)
# A sudden jump in rows is how the repeated rows of Aug 2025 were first noticed.
```

- `pd.date_range` makes the full list of months. What is in the full list but not in the files is missing. Here: none.
- **Rows against the usual number:** each file is compared with the median of itself and its two neighbours. August 2025 is 16.9% above. The next largest difference is under 1%.

The script ends with `sys.exit(1)` when something is wrong. Other programs can see that and stop.

### What the checks found

| Check | Found |
|---|---|
| Files | 66 |
| Rows | 999,729 |
| Missing months | none |
| Missing columns, text in numbers, more billed than total | none |
| Repeated rows | 2,695, all in August 2025 |
| Blank billed counts | 19,535 (19,513 after removing repeats) |
| Negative units | 1,287 (1,286 after removing repeats) |

### Testing the checks themselves

A check that never complains may simply not work. So `tests/test_checks.py` takes a small good file and breaks it in one way at a time:

```python
def test_missing_column(good):
    assert "billdservices" in check_file(good.drop(columns="billdservices"), "x")["problem"]


def test_repeated_rows_are_counted_and_removed(good):
    twice = pd.concat([good, good])
    assert check_file(twice, "x")["repeated_rows"] == 2
    assert len(clean(twice)) == 2
```

`@pytest.fixture` makes a fresh good file for each test, so one test cannot spoil the next. All seven tests pass.

## 8. The two decisions that change the answer

### Decision 1: the repeated rows of August 2025

2,695 rows in that file are exact copies. With them, August 2025 has 10,234,990 connections. The months around it have about 8.7 million. Without them it has 8,684,623, which fits.

So the repeats would add **1,550,367 homes that do not exist**. They also change the share: 6.98% with them, 7.57% without them. A manager could have seen a "good month" that never happened.

**Why is it safe to delete them?** They match in all 11 columns, including units and load. Two real areas with the same name, the same place and the same number of units to the last digit are not realistic.

### Decision 2: a blank that means zero

In 19,513 rows the billed count is empty. There are three ways to treat it:

| Way | What happens |
|---|---|
| Delete the rows | The worst areas vanish from the report |
| Say "unknown" | They fall out of the share |
| Count as 0 billed | All homes in these areas count as unbilled |

The data gives the answer:

- In **every one** of these rows, the units are zero.
- In all the other rows, the billed count is never 0. The smallest number is 1.

So the system leaves the field empty when nobody was billed. **Blank means zero.** The project counts it that way, and the check in step 1 warns if a blank ever comes with units.

**The lesson:** never fill or delete blanks by habit. First ask what they mean.

### A third oddity that was left alone

1,286 rows have negative units, together about -1.7 million units. They look like corrections of older bills. Units are not used for the unbilled share, so these rows stay as they are. The report says so.

## 9. Step 2: clean and build small tables

**Files:** `clean()` in `python/checks.py`, and `python/02_build_summary.py`.

```python
def clean(df):
    """Apply the cleaning decisions: drop repeated rows, blank billed count = 0 billed, tidy names."""
    df = df.rename(columns=lambda c: c.strip().lower())[COLUMNS].drop_duplicates().copy()
    for c in ["circle", "division", "subdivision", "section", "area"]:
        df[c] = df[c].fillna("NOT GIVEN").str.strip().replace("", "NOT GIVEN")
    for c in NUMBERS:
        df[c] = pd.to_numeric(df[c])
    df["billdservices"] = df["billdservices"].fillna(0)
    df["unbilled"] = df["totservices"] - df["billdservices"]
    return df
```

- `drop_duplicates()` is decision 1. `fillna(0)` is decision 2.
- 3,954 rows have no area name. They become "NOT GIVEN". They still have homes, so they must stay.
- The new column `unbilled` is total minus billed.

The month comes from the file name:

```python
for f in (ROOT / "data" / "raw" / "monthly").glob("*.csv"):
    d = clean(pd.read_csv(f, dtype=str))
    d["month"] = pd.to_datetime(f.stem, format="%b %Y")
    parts.append(d)
df = pd.concat(parts, ignore_index=True)
```

**Result:** 997,034 clean rows. Then `groupby` adds them up into the small tables.

**The 12-month comparison:**

```python
last = df["month"].max()
this_year = df[df["month"] > last - pd.DateOffset(months=12)]
year_before = df[(df["month"] <= last - pd.DateOffset(months=12)) & (df["month"] > last - pd.DateOffset(months=24))]
```

The last 12 months are December 2025 to November 2026. The sums are divided by 12, so that the tables show an **average month**. Otherwise a section with 30,000 homes would appear with 360,000.

**A section is identified by four columns together:** circle, division, subdivision and section. The section name alone is not enough, because the same name can be used in different places.

## 10. Step 3: the Excel report, sheet by sheet

**File:** `excel/unbilled_homes_report.xlsx`, made by `python/03_make_workbook.py`.

| Sheet | What it holds |
|---|---|
| Report | The one page to read |
| Trend | 66 months for the chosen circle, for the line chart |
| Circle month | 1,320 rows: 20 circles × 66 months |
| Sections | 484 sections with 12-month averages |
| Lists | The choices for the two lists |
| File checks | The result of step 1 |
| Notes | Cleaning decisions and source |

**The rule:** data sits on data sheets, and every number on the Report sheet is a formula. If the data changes, the report changes.

### The two yellow cells

- **C4, Circle:** "ALL" or one of the 20 circles.
- **C5, Month:** any month.

They use **data validation** with a list, so nobody can type a wrong name.

### The five cards

**Connections**

```
=SUMIFS('Circle month'!C:C, 'Circle month'!A:A, C5, 'Circle month'!B:B, IF(C4="ALL","*",C4))
```

(The real formula has fixed ranges such as `$C$2:$C$1321`. The idea is the same.)

- `SUMIFS(what to add, column 1, condition 1, column 2, condition 2)`.
- The trick is `IF(C4="ALL","*",C4)`. The `*` is a wildcard and matches any text. So one formula works for one circle and for all.

**Unbilled** is the same formula on the unbilled column. **Unbilled %** divides the two, and gives 0 if there are no connections.

**A year earlier** uses `EDATE(C5,-12)`, which gives the same day 12 months before. If there is no data for that month, the card says "no data" and not an error.

**Change, points** is (this year minus last year) × 100.

### The ten sections with the most unbilled homes

This is the cleverest part. Excel has to find the ten biggest values, but only for the chosen circle.

**Step A, a hidden helper column on the Sections sheet:**

```
=IF(OR(Report!$C$4="ALL", A2=Report!$C$4), E2+ROW()/1000000, 0)
```

- A section of the chosen circle gets its number of unbilled homes. All others get 0.
- `ROW()/1000000` adds a tiny number that is different in every row. Without it, two sections with the same count would both be found as the first one, and the list would show one of them twice.

**Step B, on the Report sheet:**

```
LARGE(helper, 1)            the biggest value (then 2, 3, ... 10)
MATCH(that value, helper, 0)   the row where it stands
INDEX(section names, that row) the name in that row
```

**Why INDEX and MATCH, and not VLOOKUP?** VLOOKUP can only look to the right of the search column, and it breaks when somebody adds a column in between. INDEX with MATCH has neither problem. XLOOKUP is newer and simpler, but older Excel versions do not have it.

**Why not a pivot table?** A pivot has to be refreshed by hand and cannot sit so freely on a page. Formulas change at once.

### All circles

For each circle, `SUMIFS` with two date conditions adds up the last 12 months:

```
">"&EDATE(newest month, -12)
```

The `&` joins the sign and the date into one condition. The table is sorted by the share, and blue bars inside the cells show the size (conditional formatting).

### The two charts

- **Line:** unbilled share by month for the chosen circle. The axis starts at 0, so that a small change does not look like a big one.
- **Bars:** unbilled share of all circles. One colour only, because there is only one kind of thing.

### Page setup

Landscape, A4, fit to one page. So the page can be printed or saved as a PDF without any changes.

## 11. Step 4: Power Query and the macro

> Reminder: both are written, but neither has been run in Excel yet.

### Power Query

Python is a good tool, but a colleague may only have Excel. Power Query can do the same import inside Excel. The code is in `excel/power_query_steps.txt`. The steps:

| Step in the code | What it does |
|---|---|
| `Folder.Files` | Lists all files in the folder |
| `Table.SelectRows` | Keeps only `.csv` |
| `ReadOne` | A small function: read one file and use its first row as headers |
| `Table.AddColumn ... "Data"` | Uses this function on each file |
| `"Month"` | Makes a date from the file name: "Jul 2026.csv" becomes 1 July 2026 |
| `Table.ExpandTableColumn` | Puts all files under each other |
| `Table.Distinct` | Removes repeats (decision 1) |
| `Table.TransformColumnTypes` | Sets number types |
| `Table.ReplaceValue(null, 0)` | Blank billed count becomes 0 (decision 2) |
| `"Unbilled"` | New column: connections minus billed |

It is loaded into the **data model** and not onto a sheet. The clean data has 997,034 rows and grows by about 16,000 a month. A sheet ends at 1,048,576 rows, so it would be full in about three months.

**How to know that it works:** the clean row count must be 997,034. If it is 999,729, the repeats are still in. November 2026 must show 8,942,966 connections and 664,512 unbilled.

**What is gained:** next month, put the new file in the folder and press Refresh.

### The macro

```vba
Sub RefreshAndSavePdf()
    Dim pdfPath As String

    If ThisWorkbook.Path = "" Then
        MsgBox "Save the workbook first, so that the PDF has a folder to go to."
        Exit Sub
    End If

    ThisWorkbook.RefreshAll
    Application.CalculateUntilAsyncQueriesDone      ' wait until every query has finished
    Application.Calculate

    pdfPath = ThisWorkbook.Path & Application.PathSeparator & _
              "Unbilled homes " & Format(ThisWorkbook.Worksheets("Report").Range("C5").Value, "yyyy-mm") & ".pdf"

    ThisWorkbook.Worksheets("Report").ExportAsFixedFormat Type:=xlTypePDF, Filename:=pdfPath, OpenAfterPublish:=False
    MsgBox "Saved: " & pdfPath
End Sub
```

- `Option Explicit` at the top of the file forces every variable to be declared. A typing mistake then gives an error and not a wrong result.
- The first `If` stops when the workbook has never been saved, because then there is no folder.
- `RefreshAll` starts all queries. `CalculateUntilAsyncQueriesDone` waits for them. Without the wait, the PDF could show old numbers.
- The file name holds the chosen month, for example "Unbilled homes 2026-11.pdf".

A workbook with a macro must be saved as `.xlsm`.

## 12. Results

### The trend

| Month | Homes | Unbilled | Share |
|---|---:|---:|---:|
| Jun 2021 | 7,446,926 | 737,688 | 9.91% |
| Jun 2022 | 7,805,686 | 621,178 | 7.96% |
| Jun 2023 | 8,000,347 | 606,706 | 7.58% |
| Jun 2024 | 8,341,002 | 626,647 | 7.51% |
| Jun 2025 | 8,626,412 | 647,123 | 7.50% |
| Jun 2026 | 8,848,027 | 658,043 | 7.44% |
| Nov 2026 | 8,942,966 | 664,512 | 7.43% |

**How to read it:** Almost all of the progress came in the first year. Since the start of 2023 the share has stayed between 7.37% and 7.70%. Because the number of homes keeps growing, a flat share means **more** unbilled homes: from 606,706 in June 2023 to 664,512 now. A report that shows only the share would hide this.

### By circle, average month of the last 12

| Circle | Unbilled homes | Share |
|---|---:|---:|
| Gadwal | 30,540 | 19.2% |
| Nagarkurnool | 39,353 | 18.5% |
| Wanaparthy | 27,016 | 17.2% |
| Vikarabad | 39,581 | 15.6% |
| Nalgonda | 75,591 | 14.9% |
| Suryapet | 47,191 | 14.1% |
| Yadadri | 38,541 | 13.6% |
| Siddipet | 46,621 | 12.9% |
| Medak | 26,853 | 12.5% |
| Mahaboobnagar | 32,731 | 11.5% |
| Rajendra Nagar | 42,305 | 7.8% |
| Sangareddy | 38,139 | 5.7% |
| Habsiguda | 35,994 | 4.2% |
| Hyderabad South | 23,442 | 4.0% |
| Banjara Hills | 13,365 | 4.0% |
| Cybercity | 22,169 | 3.7% |
| Secunderabad | 16,878 | 3.7% |
| Hyderabad Central | 18,388 | 3.4% |
| Saroornagar | 22,052 | 3.2% |
| Medchal | 20,177 | 2.5% |

The first ten are all above 11%, and the rest are all below 8%. The first ten hold 2.77 million homes (31%) and 404,017 unbilled ones (62%). Their average share is 14.6%, against 4.2% in the other ten.

**Nalgonda** has the most unbilled homes, although four circles have a higher share. This is why the report shows both.

### Who improved, June 2021 to November 2026

| Circle | Jun 2021 | Nov 2026 | Change in points |
|---|---:|---:|---:|
| Wanaparthy | 34.8% | 17.1% | -17.7 |
| Mahaboobnagar | 28.7% | 11.5% | -17.2 |
| Nagarkurnool | 34.7% | 18.6% | -16.1 |
| Medak | 19.1% | 12.5% | -6.6 |
| Gadwal | 17.1% | 19.3% | +2.2 |

Three circles made most of the progress. Gadwal is the only one that is clearly worse than in 2021.

### Sections

- **Most unbilled homes:** Balaji Nagar in Habsiguda, 6,404 in an average month (19.4%). It lies in a circle with a share of only 4.2%. The circle average hides it.
- **Highest share:** Tirumalagiri Sagar in Nalgonda, 38.9%.
- The ten sections on the report page hold 6.5% of all unbilled homes.

## 13. How the numbers were checked

1. **Seven tests** make sure that the checks notice broken files.
2. **A second copy** of July 2026 has the same rows, connections and units.
3. **Every formula in the workbook** was compared with a separate calculation in Python: the cards, 66 trend rows, the ten sections, 20 circles and all 484 sections. All match. Only two sections have an empty "12 months before", because they did not exist then.
4. **A circle was chosen on purpose** (Gadwal), and the whole workbook was calculated and compared again. All values match.
5. **Rerun from zero** from the zipped files gave the same output files.

## 14. What the company should do, and the limits

**What to do**

1. Ask what Wanaparthy and Mahaboobnagar did in 2021 and 2022, and try it in Gadwal and Nalgonda.
2. Visit the ten sections on the report page.
3. Record a **reason** for each unbilled home: locked, empty, new, faulty meter. Without it, nobody can say how much money is involved.

**Limits**

- **Unbilled is not lost money.** The data gives no reason.
- **Why the three circles improved is unknown.** It may be better work, or a change in how connections are counted.
- Only homes, and only the southern company. The north of Telangana has another one.
- The files were read from a copy, not from the official site.
- The report cannot follow a single home from month to month. It sees totals for areas.

**What could come next:** the same view for shops and farms, a map of sections, and a check whether the same areas are unbilled every month.

## 15. Questions people ask about this project

**What was the hardest part?** The blank billed counts. Deleting them looks like normal cleaning, but it would hide the areas where nobody was billed.

**How did a million rows fit into Excel?** They did not go on a sheet. Python adds them up first, and the workbook holds 1,320 and 484 rows. The data model is the way to hold all rows inside Excel.

**How do you know that the repeated rows are mistakes?** They are the same in all 11 columns, they are all in one file, and without them the month fits its neighbours.

**What is the difference between percent and percentage points?** From 10% to 8% is 2 percentage points, but it is 20 percent less.

**Why 12 months and not one?** One month can be special. Twelve months hold every season once.

**What does SUMIFS do that SUMIF does not?** It takes more than one condition.

**What happens when two sections have the same number?** The tiny row number in the helper column keeps them apart.

**Why is there a macro, if Python can do everything?** The person who uses the report may not have Python. A button that refreshes and saves a PDF is enough for them.

**How long does a new month take?** Add the file, run the check, run the build. About 20 seconds in total. With Power Query, it is one Refresh, once the import has been set up.

**What if a new file has a different column name?** The check says "Missing columns" with the name. The file is not used until somebody has looked at it.

**Is a high share a sign of theft?** The data cannot say that. It may be, but empty and locked homes look the same.

**Why does the share differ so much between city and villages?** The data does not explain it. Possible reasons are homes far apart, people who work elsewhere, and old connections that nobody has closed. These are guesses and should be named as guesses.

**What would you do first in a real job here?** Take one section with a high share, get the list of its unbilled homes, and find out the reasons for 100 of them.

## 16. Numbers to remember

| Number | What it is |
|---:|---|
| 66 / 999,729 | files / rows |
| 997,034 | rows after cleaning |
| 2,695 | repeated rows, all in August 2025 |
| 1.55 million | homes that do not exist, if the repeats stay in |
| 19,513 | rows with a blank that means zero |
| 8,942,966 | homes in November 2026 |
| 664,512 (7.43%) | not billed |
| 9.91% to 7.96% | first year, Jun 2021 to Jun 2022 |
| 31% / 62% | ten rural circles: share of homes / share of unbilled homes |
| 14.6% / 4.2% | average share there / elsewhere |
| 19.2% / 2.5% | Gadwal / Medchal |
| 20 / 484 | circles / sections in the ranking |
