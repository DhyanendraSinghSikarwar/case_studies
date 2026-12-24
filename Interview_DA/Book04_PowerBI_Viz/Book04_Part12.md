# Book 4 — Power BI & Visualization | Part 12: How to Develop Power BI Skills 🟢🟡

**Target:** 20 questions | **Actual:** 25 questions
**Scope:** learning-journey interview questions plus the full zero-to-job-ready Power BI skill-development plan (roadmap, daily plan, free resources, datasets, mini-projects, self-check tests).

## Questions

**Pandas setup for the checks that use the 9-row `Employees` table (shown in {{Q4}}; run this once, then those checks run as written; the other checks are self-contained):**
```python
import pandas as pd
emp = pd.DataFrame({
    "EmpID": ["E001","E002","E003","E004","E005","E006","E007","E008","E009"],
    "Dept":  ["Sales","Sales","HR","HR","IT","IT","IT","Sales","HR"],
    "JoinDate": pd.to_datetime(["2022-03-01","2021-06-15","2020-01-10","2023-04-01","2019-09-01",
                                "2022-11-01","2024-02-01","2024-07-01","2025-03-01"]),
    "ExitDate": pd.to_datetime([None,"2025-02-10",None,"2024-08-20",None,"2025-05-05",None,None,None]),
    "Salary": [40000,38000,45000,36000,70000,65000,60000,35000,42000]})
```

### Q1 ⭐⭐⭐ 🟢 How did you learn Power BI, and how long did it take you?
**Asked at:** commonly asked (no company-specific report found). Learning-journey questions are a standard opener for entry-level analyst interviews; no report of them at a named company was found.
**What the interviewer is checking:** Whether your path is honest, structured and backed by something you built.
**Say this in the interview:** "I learned it over about twelve weeks, roughly two hours a day, on Power BI Desktop, which is free. I went in order: Power Query to clean data, then the data model, then basic DAX, then visuals and publishing. I practised on HR-style data and built two small dashboards. I am comfortable with day-to-day reporting and still strengthening advanced DAX."
**Explain simply:**
- **Power BI Desktop** is the free Windows program where you build reports. **Power Query** cleans data, the **data model** links tables, **DAX** (Data Analysis Expressions) is the formula language for calculations.
- Give a time frame you can defend. If your real timeline is different, say your real one; the 12-week plan here is a suggestion, not a fact about you.
- Name one thing you built and one honest gap.
- "How long" is not "how good": add a proof point, such as a project or a self-test score ({{Q23}}).
**Example:** Weeks 1-3: Power Query on an attendance export. Weeks 4-5: link Employees, Departments and Calendar tables. Weeks 6-8: DAX measures (headcount, attrition %). Weeks 9-12: dashboard, publishing, one portfolio project.
**Steps:** Not run here. No click-path needed; the order is explained in {{Q11}}.
**Version / licensing note:** Desktop is free and Windows-only per Microsoft's "Download Power BI Desktop" page (noted in earlier research, not re-read).
**Edge cases:** If you only watched videos, say so and describe what you then practised yourself.
**Likely follow-ups:**
- *Show me something you built?* Be ready to open a .pbix file (Power BI's report file) and explain it ({{Q20}}).
- *Hardest part?* See {{Q4}}.
**Common mistakes:** Claiming "2 years of advanced Power BI" after 3 months; listing ten courses you opened once; no project to show.

### Q2 ⭐⭐⭐ 🟢 How would you rate yourself in Power BI out of 10, and why?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Self-awareness: a calibrated number with evidence.
**Say this in the interview:** "About 6 out of 10 for a fresher. I can clean data in Power Query, build a star-schema model, write measures with SUM, DIVIDE and CALCULATE, and publish a dashboard. I am slower on time-intelligence, row-level security and performance tuning. I would rather give an honest 6 I can prove than a 9 I cannot."
**Explain simply:**
- Use a visible ladder (my own teaching scale, not an industry standard): 3-4 = drag-and-drop visuals; 5-6 = Power Query, relationships, basic measures; 7 = CALCULATE, time intelligence, row-level security; 8-9 = performance tuning, complex models, governance.
- **Star schema** means one central fact table (the event rows, e.g. attendance) linked to small lookup tables (employees, dates).
- Back the number with a test score or project ({{Q23}}).
- Never say 9 or 10 at entry level; the next question will be hard.
**Example:** After Week 10 of the plan and one finished HR dashboard, "5 to 6" is defensible. After Week 4, say "4".
**Version / licensing note:** Not version-specific.
**Edge cases:** If asked "why not higher?", name exactly what you lack; it sounds confident, not weak.
**Likely follow-ups:**
- *What makes it an 8?* A year of real work models, performance tuning, governance.
- *Prove it.* Offer to write an attrition-rate measure live.
**Common mistakes:** Saying 10/10; refusing to give a number; saying "2, I am just a beginner".

### Q3 ⭐⭐⭐ 🟢 You come from HR with no technical background. How did you learn Power BI?
**Asked at:** commonly asked (no company-specific report found); it is the standard switcher question.
**What the interviewer is checking:** Whether you can learn independently and connect HR knowledge to data work.
**Say this in the interview:** "I started from what I already knew: HR reports in Excel. I rebuilt those same reports in Power BI, which made each new idea concrete. My HR background is useful: I know what attrition, headcount and time-to-hire mean, so I can tell when a number looks wrong."
**Explain simply:**
- Start from familiar Excel work ({{Q6}}), not from theory.
- Learn the tool in small steps ({{Q11}}), each ending in something visible.
- Use HR data: attrition, attendance, payroll, hiring funnel.
- Your domain knowledge is your edge: you can check numbers against what you know about the business.
**Example:** "I took our monthly attendance sheet (about 300 rows), cleaned it in Power Query, linked it to an employee list, and built a page showing absence % by department."
**Version / licensing note:** Desktop is free (Microsoft's download page, noted in earlier research, not re-read).
**Edge cases:** Avoid sharing real employee data in a portfolio; use public or made-up data ({{Q22}}).
**Likely follow-ups:**
- *Did you learn SQL or Python?* Be honest; say what you plan next ({{Q24}}).
- *Why switch?* Link to impact: faster, more accurate people reports.
**Common mistakes:** Apologising for no technical background; hiding HR experience; claiming real company data you cannot show.

### Q4 ⭐⭐⭐ 🟡 Which Power BI topic did you find hardest (Power Query, data modelling or DAX), and how did you overcome it?
**Asked at:** commonly asked (no company-specific report found). A Coursera Power BI interview guide (updated Dec 2025) lists project and data-model questions, but no learning-journey question.
**What the interviewer is checking:** Honest reflection and a real learning method.
**Say this in the interview:** "DAX, specifically filter context: the same measure gives different answers in different visuals. I overcame it by writing small measures on a nine-row table, predicting the result by hand, then checking in Power BI. Once I could predict the answers, CALCULATE made sense."
**Explain simply:**
- **Filter context** = the filters active where a measure is evaluated (slicers, rows, columns of the visual). It is why a total row can differ from the rows above it.
- Method: shrink the data, predict, check, then scale up ({{Q13}}).
- Pick one topic and be specific; "everything was hard" says nothing.
**Example:** Share of payroll by department. Plain `SUM` per row gives the dept's payroll; dividing by the grand total needs `ALL`, which removes the dept filter.
**Sample data:** Table `Employees` (9 rows, made up; Salary per month):

| EmpID | Dept | JoinDate | ExitDate | Salary |
|---|---|---|---|---|
| E001 | Sales | 2022-03-01 | | 40000 |
| E002 | Sales | 2021-06-15 | 2025-02-10 | 38000 |
| E003 | HR | 2020-01-10 | | 45000 |
| E004 | HR | 2023-04-01 | 2024-08-20 | 36000 |
| E005 | IT | 2019-09-01 | | 70000 |
| E006 | IT | 2022-11-01 | 2025-05-05 | 65000 |
| E007 | IT | 2024-02-01 | | 60000 |
| E008 | Sales | 2024-07-01 | | 35000 |
| E009 | HR | 2025-03-01 | | 42000 |

**DAX / Steps:** Not run here (no Power BI or DAX engine available).
```dax
Total Payroll = SUM ( Employees[Salary] )
Payroll Share =
DIVIDE ( [Total Payroll], CALCULATE ( [Total Payroll], ALL ( Employees[Dept] ) ) )
```
**Alternative:** `ALLSELECTED ( Employees[Dept] )` in place of `ALL` makes the share relative to what the user has selected in slicers.
**Result:** Reproduced with pandas (not produced by a DAX engine): HR 123,000 (28.5%), IT 195,000 (45.2%), Sales 113,000 (26.2%); grand total 431,000.
**Pandas check:**
```python
t = emp.groupby("Dept").Salary.sum(); print(t); print((t/t.sum()).round(3))
```
Output: `HR 123000, IT 195000, Sales 113000` and `HR 0.285, IT 0.452, Sales 0.262`.
**Version / licensing note:** DAX syntax from memory, unverified against Microsoft Learn (unreachable here).
**Edge cases:** DIVIDE returns blank on divide-by-zero; `ALL` ignores slicers on that column.
**Likely follow-ups:**
- *Filter context vs row context?* Row context = "this one row" (calculated columns, iterators like SUMX).
- *How would you get better?* More small drills ({{Q17}}).
**Common mistakes:** Saying "DAX is easy"; memorising formulas without understanding context; blaming the tool.

### Q5 ⭐⭐ 🟢 Which Power BI features do you use most often, and which have you not tried yet?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Real hands-on usage plus awareness of what you have not done.
**Say this in the interview:** "Most often: Power Query for cleaning, relationships in Model view, measures, slicers, matrix and card visuals, and publishing. I have not yet used dataflows, row-level security in production, incremental refresh or Copilot in a real project, and I know those need a paid licence or a work setup."
**Explain simply:**
- Everyday: Power Query, Model view, measures, slicers, bookmarks, tooltips.
- Not tried (be honest, pick 3): dataflows (shared Power Query in the Service), **row-level security** (RLS: each viewer sees only their rows), incremental refresh (reload only new data), Copilot.
- Say why not: needs a Pro or higher licence, a gateway or company data.
**Example:** "In my HR dashboard I used slicers for department, a matrix for headcount by grade and a bookmark to switch between monthly and quarterly view."
**Version / licensing note:** From memory, unverified: RLS definition and incremental refresh need Desktop plus Service features; Copilot needs paid capacity ({{Part 11 Q4}}).
**Edge cases:** Do not name features you cannot explain.
**Likely follow-ups:**
- *Which one would you learn first at work?* RLS: HR data is sensitive.
- *What is RLS?* Rules that limit rows per user.
**Common mistakes:** "I have used everything"; naming only visuals; no mention of the data model.

### Q6 ⭐⭐ 🟢 You already know Excel. What carried over to Power BI, and what did you have to unlearn?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Whether you understand the shift from cell-by-cell to table-and-filter thinking.
**Say this in the interview:** "Carried over: filtering logic, SUMIFS thinking, pivot-table thinking and many formula names. I had to unlearn cell references and copying formulas down. In Power BI you write a measure once and the filters decide the answer."
**Explain simply:**
- Carried over: pivot tables = matrix visual; SUMIFS = `CALCULATE ( SUM(...), filter )`; Power Query is the same technology as Excel's Get & Transform (from memory, unverified).
- Unlearn: no A1 cell references; no hand-typed totals; one table per topic, linked by relationships, instead of one giant sheet and VLOOKUPs.
- A **measure** is a formula calculated at display time for whatever filters are active.
**Example:** Excel: `=SUMIFS(C:C, A:A, "Sales", D:D, "")` for payroll of active Sales staff. Power BI: one measure used in every visual.
**Sample data:** use the `Employees` table in {{Q4}}.
**DAX / Steps:** Not run here.
```dax
Active Sales Payroll =
CALCULATE ( SUM ( Employees[Salary] ), Employees[Dept] = "Sales", ISBLANK ( Employees[ExitDate] ) )
```
**Alternative:** `FILTER ( Employees, Employees[Dept] = "Sales" && ISBLANK ( Employees[ExitDate] ) )` as the filter argument; more flexible but slower to read.
**Result:** Reproduced with pandas: all Sales payroll 113,000; active-only Sales payroll 75,000 (E001 40,000 + E008 35,000).
**Pandas check:**
```python
act = emp[emp.ExitDate.isna()]; print(emp[emp.Dept=="Sales"].Salary.sum(), act[act.Dept=="Sales"].Salary.sum())
```
Output: `113000 75000`.
**Version / licensing note:** DAX from memory, unverified (Learn unreachable); the Power Query / Power Pivot overlap with Excel is also from memory, unverified.
**Edge cases:** Blank ExitDate means still employed; a blank in Excel can be "" text, in Power BI it is a true blank.
**Likely follow-ups:**
- *Why not just use Excel?* Bigger data, reusable model, scheduled refresh.
- *Is Power Pivot the same?* Same engine and DAX, inside Excel.
**Common mistakes:** Treating Power BI as "Excel with charts"; building one flat table with merged cells; avoiding measures.

### Q7 ⭐⭐ 🟢 Which Power BI version and licence do you use (Desktop, free service account, Pro, Premium Per User or Fabric), and does it matter for your work?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Whether you know what you can and cannot do without a paid licence.
**Say this in the interview:** "I build on Power BI Desktop, which is free. A free service account lets me view my own work but not share to others. Sharing needs Pro or Premium Per User, or the report must sit in a workspace backed by Premium or Fabric capacity. For my practice that is fine; at work it matters for sharing."
**Explain simply:**
- **Desktop:** build reports; free; Windows only.
- **Free licence** (service): own use only, no sharing or publishing to others' workspaces.
- **Pro:** share with other Pro users. **PPU (Premium Per User):** share with PPU users and use Premium features.
- **Premium capacity / Fabric** (F64 and above, noted from Microsoft's licence page in earlier research): free users can then consume content.
- **Mac:** Desktop has no native Mac version (community-reported; the official page says "Windows application").
**Example:** HR team of 20 viewers: either each viewer gets Pro, or the report sits in a capacity-backed workspace where viewers need only a free licence.
**Steps:** Not run here; menu path from memory, unverified. Check your licence: Service (app.powerbi.com) > profile picture > Account manager.
**Version / licensing note:** Per Microsoft Learn "Power BI service features by license type" (2026-08-24), "Download Power BI Desktop" and "Sign up or purchase Power BI as an individual", as noted in earlier research; not re-read. Prices are not quoted; they change, see Microsoft's pricing page.
**Edge cases:** Sign-up needs a work or school email; Gmail or Hotmail addresses are not accepted directly ({{Q14}}).
**Likely follow-ups:**
- *Who needs Pro?* Publishers and, without capacity, viewers.
- *Can you use a Mac?* Windows VM, Windows 365 or the browser; community-reported.
**Common mistakes:** Saying "everything is free"; confusing Desktop (free) with sharing (paid); quoting prices from memory.

### Q8 ⭐⭐ 🟢 Which free resources would you recommend to a beginner learning Power BI?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Whether you learned from sound, current sources.
**Say this in the interview:** "Start with Microsoft's own pages: 'Get started with Power BI Desktop', the sample datasets, and Microsoft Learn training. Then practise on sample data, and read the monthly Desktop update notes. I check that anything I use is current, because the tool changes monthly."
**Explain simply:**
- Free and verified: Power BI Desktop download; Microsoft Learn "Get started with Power BI Desktop" (free Windows application); Microsoft sample datasets ({{Q9}}); the PL-300 free practice assessment.
- Not verified free here: Microsoft Learn training modules (no page stated free; treat as unverified); YouTube channels and courses (not checked; check yourself).
- Use official docs for syntax, community content for ideas.
**Example:** Week 1: install Desktop, follow the "Get started" tutorial with an Excel file. Week 2: rebuild the Microsoft HR sample report.
**Version / licensing note:** Facts from Microsoft pages noted in earlier research (2026-09 / 2026-10), not re-read; the training hub's contents are unverified.
**Edge cases:** Old tutorials show retired or renamed features.
**Likely follow-ups:**
- *Which is best?* The one you finish and practise with.
- *Paid courses?* Optional; not needed to start.
**Common mistakes:** Saying "YouTube" without names; collecting resources without practising; using out-of-date videos.

### Q9 ⭐⭐ 🟢 Which practice datasets have you worked with in Power BI?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Whether you practised on realistic, varied data.
**Say this in the interview:** "I used Microsoft's sample datasets, including the Human Resources and Employee Hiring and History samples, plus AdventureWorks and Retail Analysis for sales. I also made my own 300-row attendance file in Excel. I avoid real employee data for privacy."
**Explain simply:**
- Microsoft's "What are Power BI samples" page lists downloadable .pbix and .xlsx samples (HR, Employee Hiring and History, AdventureWorks Sales, Retail Analysis, Sales and Marketing).
- Attribution: the page says obviEnce-provided workbooks need attribution "obviEnce (c)"; check licence terms before publishing a public portfolio from them.
- Other public datasets (e.g. the IBM HR Attrition dataset on Kaggle): from memory, unverified; check the licence on the page.
- Make your own: a small messy Excel file teaches Power Query best.
**Example:** Use the HR sample for attrition and headcount visuals; use your own messy attendance export for Power Query practice.
**Version / licensing note:** Per Microsoft Learn "What are Power BI samples" (2026-09-03), noted in earlier research; not re-read.
**Edge cases:** Clean sample data is too easy: add your own errors (duplicates, blank dates).
**Likely follow-ups:**
- *Why not company data?* Privacy and confidentiality.
- *Dataset size?* Say actual rows you used.
**Common mistakes:** Naming datasets you never opened; using real salary data in a public project.

### Q10 ⭐⭐ 🟢 How much time do you spend practising Power BI each day or week?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Consistency and honesty, not heroics.
**Say this in the interview:** "About 1.5 to 2 hours on weekdays and a longer 3-hour block on Saturday, around 10 to 13 hours a week, mostly building rather than watching. I keep a log of what I built each day."
**Explain simply:**
- Say a real number. Interviewers prefer 8 steady hours to a claimed 40.
- Split: roughly one third learning, two thirds doing.
- Keep proof: a practice log, saved .pbix files, a project.
**Example:** Mon-Fri 1.5 hours = 7.5 hours; Saturday 3 hours; Sunday rest; total 10.5 hours a week (2 hours on weekdays would give 13); over 12 weeks about 126 hours.
**Version / licensing note:** Not version-specific.
**Edge cases:** If you work full time, say so and use weekends.
**Likely follow-ups:**
- *What did you do yesterday?* Have a concrete answer.
- *How do you stay consistent?* Fixed time slot, small daily goal.
**Common mistakes:** Inflated hours; "whenever I get time"; all watching, no building.

### Q11 ⭐⭐ 🟡 In what order did you study Power BI topics, and why that order?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Whether you understand how Power BI parts depend on each other.
**Say this in the interview:** "Get data and Power Query first, because bad data ruins everything. Then the data model, because DAX depends on relationships. Then DAX measures, then visuals and design, then publishing, sharing and security. Each step builds on the one before."
**Explain simply:**
- Order: 1) Get Data and Power Query, 2) Model (relationships, star schema), 3) basic DAX (SUM, DIVIDE, CALCULATE), 4) visuals and design, 5) publish, refresh, share, 6) advanced DAX and optimisation.
- Why: a measure on an unlinked or dirty table returns wrong numbers, so cleaning and modelling come before calculations.
- The PL-300 study guide lists four areas (prepare, model, visualize, manage) in about that order ({{Q21}}).
**Example:** Trying DAX before modelling: Employees and Departments not linked, so "headcount by department head" shows the same number everywhere.
**Version / licensing note:** The PL-300 study guide (skills as of 20 April 2026) as shown in web search results (Dec 2026).
**Edge cases:** Peek at visuals early for motivation; just do not stop there.
**Likely follow-ups:**
- *Would you ever change the order?* Yes, jump to visuals first if you need a quick demo.
- *Where does SQL fit?* Before Power Query if you load from databases.
**Common mistakes:** Starting with fancy visuals; skipping modelling; learning advanced DAX before basics.

### Q12 ⭐⭐ 🟡 How do you check that the numbers in your Power BI report are correct when there is no answer key?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Whether you validate rather than trust.
**Say this in the interview:** "I reconcile three ways: against the source file, against an independent calculation in Excel or pandas on a small slice, and against a sanity check, such as department figures adding up to the total. I also check blanks, duplicates and date boundaries."
**Explain simply:**
- Reconcile totals to source row counts and sums.
- Rebuild one number by hand for one department and one month.
- Check that parts add to the whole; percentages do not add, so recompute them from counts.
- Test boundary dates (people leaving on 31 Dec).
**Example:** Attrition 2025 on the {{Q4}} `Employees` table: leavers = 2, opening headcount 7, closing 6, average 6.5, attrition 30.8%. Note E004 left in 2024 and E009 joined in 2025; neither is a 2025 leaver or opening employee.
**Sample data:** `Employees` table in {{Q4}}.
**DAX / Steps:** Not run here.
```dax
Leavers 2025 = CALCULATE ( COUNTROWS ( Employees ), Employees[ExitYear] = 2025 )
Opening HC = CALCULATE ( COUNTROWS ( Employees ), Employees[JoinDate] < DATE ( 2025, 1, 1 ),
    Employees[ExitYear] <> 2024 )  -- simplified: assumes exits are 2024 or later
Closing HC = CALCULATE ( COUNTROWS ( Employees ), Employees[JoinDate] <= DATE ( 2025, 12, 31 ),
    ISBLANK ( Employees[ExitDate] ) )
Attrition % = DIVIDE ( [Leavers 2025], ( [Opening HC] + [Closing HC] ) / 2 )
```
`ExitYear` is a helper column assumed to exist (`YEAR ( Employees[ExitDate] )`). Opening HC is simplified for this sample; a real model would use date-based filters from a Calendar table.
**Alternative:** Put the same data in a Power BI table visual with row details and compare to an Excel pivot.
**Result:** Reproduced with pandas: overall Start 7, End 6, Leavers 2, Attrition 0.308. By department: HR 0 leavers (rate 0.0), IT 1 (0.4), Sales 1 (0.4). Parts check: dept leavers sum 2, starts sum 7, ends sum 6; but the average of department rates is 0.267, not 0.308, so rates must be recomputed, not averaged.
**Pandas check:**
```python
# emp = the 9-row Employees table from the setup at the top of this part
emp["ExitYear"] = emp.ExitDate.dt.year
a, b = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")
def m(d):
    s = ((d.JoinDate < a) & ~(d.ExitYear == 2024)).sum()
    e = ((d.JoinDate <= b) & d.ExitDate.isna()).sum()
    l = (d.ExitYear == 2025).sum(); avg = (s + e) / 2
    return pd.Series({"Start": s, "End": e, "Leavers": l, "AvgHC": avg, "Attr": round(l/avg, 3) if avg else 0})
tot = m(emp); bd = emp.groupby("Dept")[emp.columns.tolist()].apply(m)
print(tot); print(bd); print(round(bd.Attr.mean(), 3), tot.Attr)
```
Output (run with pandas 3.0.5): `Start 7.0, End 6.0, Leavers 2.0, AvgHC 6.5, Attr 0.308`; by department `HR 1/2/0/1.5/0.0, IT 3/2/1/2.5/0.4, Sales 3/2/1/2.5/0.4` (Start/End/Leavers/AvgHC/Attr); then `0.267 0.308`.
**Version / licensing note:** DAX from memory, unverified. In the Service you can also use "Analyze in Excel"; availability and licence from memory, unverified.
**Edge cases:** Blank exit dates, duplicate employee IDs, many-to-many relationships, time zones on timestamps, totals vs sum of rows.
**Likely follow-ups:**
- *Why doesn't the total equal the sum of rows?* Rates and distinct counts are not additive.
- *What if the source is wrong?* Flag it to the data owner.
**Common mistakes:** Trusting the first output; averaging percentages; not checking date boundaries.

### Q13 ⭐⭐ 🟡 How do you learn a DAX function or Power BI feature you have never used before?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** A repeatable learning method and reliance on primary sources.
**Say this in the interview:** "I read the Microsoft Learn page for the function, build it on a tiny table where I can predict the answer, compare with Power BI, then try edge cases such as blanks. Only then do I use it on real data."
**Explain simply:**
- Step 1: official page (syntax, parameters, remarks). Step 2: tiny test table. Step 3: predict, then check. Step 4: break it (blanks, duplicates).
- Write a one-line note of what the function does and when to use it.
- Example function: `DISTINCTCOUNT` counts different values, not rows.
**Example:** Attendance table below: 6 present rows, but only 3 different employees were present.
**Sample data:** Table `Attendance`:

| EmpID | Date | Status |
|---|---|---|
| E001 | 2025-06-02 | Present |
| E001 | 2025-06-03 | Present |
| E003 | 2025-06-02 | Present |
| E003 | 2025-06-03 | Absent |
| E005 | 2025-06-02 | Present |
| E005 | 2025-06-03 | Present |
| E005 | 2025-06-04 | Present |
| E007 | 2025-06-02 | Absent |

**DAX / Steps:** Not run here.
```dax
Present Days = CALCULATE ( COUNTROWS ( Attendance ), Attendance[Status] = "Present" )
Employees Present = CALCULATE ( DISTINCTCOUNT ( Attendance[EmpID] ), Attendance[Status] = "Present" )
```
**Alternative:** Learn by testing in DAX query view or a calculated table; availability and licensing from memory, unverified.
**Result:** Reproduced with pandas: Present Days 6, Employees Present 3.
**Pandas check:**
```python
import pandas as pd
att = pd.DataFrame({"EmpID":["E001","E001","E003","E003","E005","E005","E005","E007"],
    "Date":["2025-06-02","2025-06-03","2025-06-02","2025-06-03","2025-06-02","2025-06-03","2025-06-04","2025-06-02"],
    "Status":["Present","Present","Present","Absent","Present","Present","Present","Absent"]})
p = att[att.Status=="Present"]; print(len(p), p.EmpID.nunique())
```
Output: `6 3`.
**Version / licensing note:** Not verified (Learn unreachable here); from memory, unverified. Always check the page's "applies to" notes.
**Edge cases:** DISTINCTCOUNT counts a blank as one value if blanks exist (from memory, unverified; test it on a small table, and look up DISTINCTCOUNTNOBLANK if you want blanks ignored).
**Likely follow-ups:**
- *Where do you look first?* Microsoft Learn function page.
- *What if the docs are unclear?* Test on a small table.
**Common mistakes:** Copying formulas from forums without testing; using COUNT where you need DISTINCTCOUNT.

### Q14 ⭐⭐ 🟡 You have no company Power BI account. How did you practise publishing and sharing a report?
**Asked at:** commonly asked (no company-specific report found). The Coursera guide (Dec 2025) lists dashboard and project questions in general.
**What the interviewer is checking:** Resourcefulness and honesty about what you could and could not practise.
**Say this in the interview:** "Desktop is free, so I built and saved reports locally and practised everything except sharing. The Service needs a work or school email, so I could not use my Gmail directly. I know the steps: Publish from Desktop to a workspace, set a refresh, share via Pro licences or an app, but I have not done them in production."
**Explain simply:**
- Free Desktop lets you build, model, and save .pbix files; exporting to PDF also exists in Desktop (from memory, unverified).
- A free licence cannot share or publish to others' workspaces (Microsoft Learn, noted in earlier research); the self sign-up needs a work or school email, with a Microsoft 365 trial as a workaround that needs a credit card and lasts up to 30 days.
- Practice substitutes: record a screen walk-through, share the .pbix file, or publish to the web only if you understand the privacy risk (public data only).
- Say clearly what is untested.
**Example:** Portfolio project saved as .pbix plus screenshots and a 2-minute video.
**Steps:** Not run here; menu names from memory, unverified. Publish: Desktop > Home tab > Share group > Publish > choose workspace. Share: Service > workspace > report > Share (needs Pro/PPU or capacity).
**Version / licensing note:** Per Microsoft Learn "Power BI service features by license type" and "Sign up or purchase Power BI as an individual" (noted in earlier research, not re-read). "Publish to web" rules from memory, unverified.
**Edge cases:** Never publish employee data publicly; sample or synthetic data only.
**Likely follow-ups:**
- *What is a workspace?* A shared folder in the Service.
- *Refresh without a gateway?* Cloud sources only; from memory, unverified.
**Common mistakes:** Claiming you have shared reports to colleagues when you have not; publishing real HR data.

### Q15 ⭐⭐⭐ 🟡 How do you use AI assistants such as Copilot or ChatGPT to learn Power BI without depending on them?
**Asked at:** commonly asked (no company-specific report found). Some JDs list AI tools (Copilot/ChatGPT) per research/market_skills_2026.md.
**What the interviewer is checking:** Whether AI speeds you up while you still understand and verify.
**Say this in the interview:** "I use AI to explain error messages, suggest a first draft of a DAX measure and review mine. I never paste it blindly: I predict the answer on a small table first, then test. And I never paste real employee data into a public AI tool."
**Explain simply:**
- Good uses: explain a function, suggest a measure, find why a total is off, draft practice questions.
- Rule: write it yourself first, then compare; verify against Microsoft Learn.
- Copilot inside Power BI needs paid Fabric (F2 or higher) or Premium (P1 or higher) capacity ({{Part 11 Q4}}).
- Privacy: do not paste salaries or names.
**Example:** Ask ChatGPT for an attrition measure, then test it against the 9-row table in {{Q4}} (expected 30.8%, worked in {{Q12}}). If it differs, find out why.
**Version / licensing note:** Copilot capacity rule per {{Part 11 Q4}}; the rest is tool-independent advice.
**Edge cases:** AI can invent DAX functions or use syntax that does not exist.
**Likely follow-ups:**
- *Walk me through a time AI was wrong. How did you catch it?* Tell a real case: what it produced, the hand check or filtered row that exposed it, the fix (practise with {{Part 11 Q28}}).
- *What data would you never paste into it?* Names with salaries, health or performance data, customer details, passwords, company-confidential figures.
- *Would you use it at work?* Only if company policy allows.
**Common mistakes:** Pasting without understanding; sharing confidential data; being unable to explain the formula in the interview.

### Q16 ⭐⭐ 🟡 Power BI Desktop is updated every month. How do you keep your skills current?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Whether you track change without chasing every feature.
**Say this in the interview:** "I update Desktop monthly, read the release notes for 15 minutes, try one new feature that fits my work, and note what changed. Only the latest Desktop version is supported, so I do not stay on old builds."
**Explain simply:**
- Microsoft releases Desktop monthly and supports only the latest version (Microsoft's download page, noted in earlier research).
- Routine: update > skim "what's new" > try one feature > note it.
- Watch for renamed or preview features (preview is not final; check before using at work).
**Example:** One feature per month, 12 per year, each noted in a one-line log.
**Version / licensing note:** Monthly cadence and "only latest supported" per Microsoft Learn "Download Power BI Desktop" (2026-10-09), noted in earlier research, not re-read.
**Edge cases:** Company laptops may lag; features also depend on service licence.
**Likely follow-ups:**
- *A recent feature you liked?* Name a real one you tried.
- *Preview features at work?* Avoid in production.
**Common mistakes:** Not updating; naming features you have not tried; chasing every preview.

### Q17 ⭐⭐ 🟡 How would you prepare for a live Power BI or DAX test in one week?
**Asked at:** commonly asked (no company-specific report found). Deloitte's Sept 2025 Power BI round (RLS, optimisation, SUM vs SUMX, project workflow) is one candidate report; single anecdote.
**What the interviewer is checking:** Prioritisation and calm under time pressure.
**Say this in the interview:** "I would spend one day each on Power Query, modelling, core DAX, visuals and a mock dashboard, then two days on timed practice. I would drill CALCULATE, DIVIDE, time-intelligence basics and the explain-your-numbers habit."
**Explain simply:**
- Day 1 Power Query; Day 2 relationships; Day 3 DAX core; Day 4 time intelligence and ranking; Day 5 visuals and design; Day 6 timed mock (60 minutes); Day 7 review and rest.
- In the test: read the question, say your plan aloud, build step by step, check totals.
- Practise typing measures without autocomplete help.
**Example:** Drill: payroll per active employee on the {{Q4}} table.
**Sample data:** `Employees` table in {{Q4}}.
**DAX / Steps:** Not run here.
```dax
Active Headcount = CALCULATE ( COUNTROWS ( Employees ), ISBLANK ( Employees[ExitDate] ) )
Active Payroll   = CALCULATE ( SUM ( Employees[Salary] ), ISBLANK ( Employees[ExitDate] ) )
Payroll per Head = DIVIDE ( [Active Payroll], [Active Headcount] )
```
**Alternative:** `AVERAGEX ( FILTER ( Employees, ISBLANK ( Employees[ExitDate] ) ), Employees[Salary] )` gives the same figure.
**Result:** Reproduced with pandas: Active Payroll 292,000; Active Headcount 6; Payroll per Head 48,666.7. By dept: HR 87,000/2 = 43,500; IT 130,000/2 = 65,000; Sales 75,000/2 = 37,500.
**Pandas check:**
```python
act = emp[emp.ExitDate.isna()]; print(act.Salary.sum(), len(act), round(act.Salary.sum()/len(act),1))
```
Output: `292000 6 48666.7`.
**Version / licensing note:** DAX from memory, unverified.
**Edge cases:** Blank denominators (DIVIDE handles them); test machines may have older Desktop versions.
**Likely follow-ups:**
- *What if you get stuck?* Say what you tried; move on and return.
- *Test environment?* Ask beforehand, including whether Copilot, other AI, the internet or notes are allowed.
- *What if AI is banned?* Practise typing core measures and Power Query steps from memory.
- *What if AI is allowed?* Expect to explain every line it wrote and show how you checked it.
**Common mistakes:** Cramming new topics; no timed practice; silent building; not checking totals.

### Q18 ⭐⭐ 🟡 Why did you choose Power BI as your first BI tool rather than Tableau, and what would you learn next?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** A reasoned, market-based choice and a learning plan.
**Say this in the interview:** "Power BI is free to start on Desktop, fits my Excel background, and appears in more of the Hyderabad and Bengaluru postings I looked at. The concepts transfer, so I would add SQL next, then Tableau basics if a role needs it."
**Explain simply:**
- Market: in research/market_skills_2026.md's first 40-JD sample, Power BI appeared in 13 of 40 (32.5%) and Tableau in 12.5%; the pooled figures across 186 postings are 40% and 33%. Non-random samples; treat as directional.
- Fit: Power BI shares Power Query and DAX with Excel's Power Pivot.
- Tableau: strong visuals; free Tableau Public exists (from memory, unverified).
- Next: SQL, then Python or Tableau, depending on target roles.
**Example:** Your target employer's JD says Power BI; choosing Tableau first would cost time.
**Version / licensing note:** Tableau facts from memory, unverified (no Tableau Help page fetched).
**Edge cases:** If the target employer uses Tableau, say you will pick it up and name what carries over (data modelling, chart choice).
**Likely follow-ups:**
- *Tableau vs Power BI?* Power BI is cheaper to start and Microsoft-centric; Tableau has an edge in visual flexibility (opinion).
- *Why SQL?* Data lives in databases.
**Common mistakes:** Bashing Tableau; saying "everyone uses it"; no next step.

### Q19 ⭐ 🟢 Do certifications help, and have you done any (for example the Microsoft Power BI Data Analyst PL-300)?
**Asked at:** commonly asked (no company-specific report found). No named analytics certification (PL-300 etc.) appeared in any of the 40 in-scope JDs (market_skills_2026.md), so it is a differentiator, not a requirement.
**What the interviewer is checking:** Whether you value proof of skill and are honest about what you hold.
**Say this in the interview:** "They help as a signal, mostly for freshers with no work history, but a good project helps more. I have not taken PL-300 yet; I am preparing, and I used Microsoft's free practice assessment to see my gaps." (Say only what is true for you.)
**Explain simply:**
- PL-300 = Microsoft Power BI Data Analyst certification: 100-minute proctored exam; price depends on country, not stated on the page; renewal every 12 months, free and online.
- Certificates prove knowledge, projects prove ability; the best combination is both.
- Do not quote prices from blogs; they conflict.
**Example:** Two fresher CVs: one has PL-300 and no project; one has a documented HR dashboard. Many interviewers will ask the second candidate more about real work.
**Version / licensing note:** Per Microsoft Learn PL-300 certification page (updated 2026-04-20) and renewal page, noted in earlier research; not re-read. Fee not stated; do not quote.
**Edge cases:** A lapsed certificate (not renewed) can look worse than none.
**Likely follow-ups:**
- *Would you do it if asked?* Yes ({{Q21}}).
- *Cost?* Depends on country; check Microsoft's page.
**Common mistakes:** Claiming a certificate you do not have; depending on a certificate alone.

### Q20 ⭐ 🟢 Have you shared your Power BI work publicly or kept a portfolio of it?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Evidence of real work and communication.
**Say this in the interview:** "Yes: I keep two projects with screenshots, a short description of the business question, the data source and the measures I wrote, on GitHub and LinkedIn. I use public or synthetic data only." (Say only what is true for you.)
**Explain simply:**
- Portfolio page: problem, data, model diagram, 3 key measures, screenshots, what you learned.
- Where: GitHub, LinkedIn, personal page. The .pbix file can be shared directly.
- Publishing live reports to the open web needs care: public data only (the exact options and licence: from memory, unverified).
- Check dataset licence/attribution (Microsoft's samples ask for an "obviEnce (c)" attribution).
**Example:** README (illustrative wording, not a real project): "HR attrition dashboard, 1,470 employee rows (public dataset), 5 measures, 3 pages, findings: attrition highest in Sales."
**Version / licensing note:** Attribution note from Microsoft Learn "What are Power BI samples" (noted in earlier research); rest from memory, unverified.
**Edge cases:** Never include client or employer data.
**Likely follow-ups:**
- *Walk me through it.* Business question > data > model > measures > insight ({{Q22}}).
- *No portfolio?* Build one now.
**Common mistakes:** Screenshots only with no explanation; real employee data; broken links.

### Q21 ⭐ 🟡 What does the PL-300 exam cover, and how would you prepare for it if an employer asked for it?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** That you know the exam's skill areas and have a plan.
**Say this in the interview:** "It covers four areas, roughly a quarter each (the last one a little less): prepare the data, model the data, visualize and analyze, and manage and secure. I would use Microsoft's study guide, take the free practice assessment first, fill gaps with projects, then book the exam."
**Explain simply:**
- Per the study guide: prepare 25-30%, model 25-30%, visualize and analyze 25-30%, manage and secure 15-20%; pass score 700; the guide names items such as Copilot, visual calculations, DAX query view and row-level security.
- Plan: week 1 baseline practice assessment; weeks 2-5 one area per week with hands-on; week 6 mock and weak spots; book exam; renew free each year.
- Practice assessment and exam sandbox links exist on the certification page.
**Example:** Baseline scores model 55%, visualize 80%: spend two weeks on relationships and DAX.
**Version / licensing note:** The four weightings (skills as of 2026-04-20) match Microsoft Learn's study guide as shown in web search results (Dec 2026); the pass score of 700 too. The exam changes; always read the current guide. Exam fee not stated; do not quote.
**Edge cases:** The skills list changes; study the current outline.
**Likely follow-ups:**
- *How long?* 4-6 weeks if you already build reports (my estimate).
- *Retake?* After 24 hours per the certification page.
**Common mistakes:** Memorising dumps; ignoring "manage and secure"; studying an old outline.

### Q22 ⭐ 🟡 How would you build a Power BI portfolio project from a public HR dataset?
**Asked at:** commonly asked (no company-specific report found). Snippet-only advice (lead with the business problem, avoid generic datasets) is secondary.
**What the interviewer is checking:** End-to-end workflow: question, data, model, measures, insight.
**Say this in the interview:** "I would pick one business question, such as where is attrition highest and why. Load a public HR dataset, clean it in Power Query, build measures like attrition rate, build 2-3 pages, and finish with three findings and recommendations."
**Explain simply:**
- Steps: 1) question, 2) get and check data licence, 3) Power Query cleaning, 4) model (add a Calendar table if dates matter), 5) measures, 6) pages (overview, drill-down, insights), 7) README and screenshots.
- A dataset such as the IBM HR Analytics Attrition set (about 1,470 rows, fictional; from memory, unverified) is common, which is why you should add your own angle.
- Attrition rate = leavers divided by employees; keep the definition written on the page.
**Example:** Finding: "Sales has the highest attrition; overtime staff leave more" (only if the data shows it).
**Sample data:** Table `HR` (10 rows, made up):

| EmpNo | Dept | Attrition |
|---|---|---|
| 1 | Sales | Yes |
| 2 | Sales | No |
| 3 | Sales | No |
| 4 | Sales | Yes |
| 5 | R&D | No |
| 6 | R&D | No |
| 7 | R&D | Yes |
| 8 | R&D | No |
| 9 | HR | No |
| 10 | HR | No |

**DAX / Steps:** Not run here.
```dax
Employees = COUNTROWS ( HR )
Leavers = CALCULATE ( COUNTROWS ( HR ), HR[Attrition] = "Yes" )
Attrition Rate = DIVIDE ( [Leavers], [Employees] )
```
**Alternative:** Convert Attrition to 1/0 in Power Query and use `AVERAGE ( HR[AttritionFlag] )`.
**Result:** Reproduced with pandas: total 10 employees, 3 leavers, 30%; Sales 50%, R&D 25%, HR 0%.
**Pandas check:**
```python
import pandas as pd
hr = pd.DataFrame({"EmpNo":range(1,11), "Dept":["Sales"]*4+["R&D"]*4+["HR"]*2,
    "Attrition":["Yes","No","No","Yes","No","No","Yes","No","No","No"]})
print(len(hr),(hr.Attrition=="Yes").sum(),(hr.Attrition=="Yes").mean())
print(hr.groupby("Dept").Attrition.apply(lambda s: (s=="Yes").mean()))
```
Output: `10 3 0.3`; by department `HR 0.00, R&D 0.25, Sales 0.50`.
**Version / licensing note:** DAX from memory, unverified; dataset licence unverified, check before publishing.
**Edge cases:** Small groups give noisy rates; always show the counts.
**Likely follow-ups:**
- *What insight did you find?* Give one, with the number.
- *What would you do differently?* A Calendar table, more cleaning.
**Common mistakes:** Charts with no business question; no definitions; unlicensed data.

### Q23 ⭐ 🟡 How would you set up a self-check test to measure your own Power BI level?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Whether you measure your progress honestly.
**Say this in the interview:** "I set a timed test with an answer key I make in pandas or Excel. Ten tasks across cleaning, modelling, DAX and visuals, 90 minutes, no notes, then I score each area and repeat every two weeks."
**Explain simply:**
- Make the data yourself (so you know the right answers), compute answers in pandas or Excel, then solve in Power BI without looking.
- Score by area: Power Query, model, DAX, visuals, explain-your-result.
- Level guide (my own scale): under 50% = beginner; 50-70% = ready for junior tasks; over 70% = interview-ready for entry roles.
- Log score and time; retest on weak areas.
**Example:** Using the {{Q4}} `Employees` table: Task 1 total payroll = 431,000; Task 2 active headcount = 6; Task 3 payroll per active head = 48,666.7; Task 4 payroll share by department (HR 28.5%, IT 45.2%, Sales 26.2%); Task 5 2025 attrition = 30.8%.
**Sample data:** `Employees` table in {{Q4}}.
**DAX / Steps:** Not run here; use the measures from {{Q4}}, {{Q12}} and {{Q17}}.
**Alternative:** Use Microsoft's free PL-300 practice assessment as an external check.
**Result:** Reproduced with pandas: the answer key above (431,000; 6; 48,666.7; 0.285/0.452/0.262; 0.308).
**Pandas check:** The scripts shown in {{Q4}}, {{Q12}} and {{Q17}}; same printed outputs.
**Version / licensing note:** Practice assessment described as free on the PL-300 study guide page (noted in earlier research; not re-read).
**Edge cases:** Your key can be wrong too: double-check ambiguous definitions.
**Likely follow-ups:**
- *What did you score?* Give a real number.
- *What did you fix?* Name one weak area and what you did.
**Common mistakes:** Peeking at notes; no answer key; one test only.

### Q24 ⭐ 🟡 What is your plan to improve your Power BI over the next three months?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Direction, realism and ambition.
**Say this in the interview:** "Month 1: strengthen DAX (time intelligence, CALCULATE variants) and model design. Month 2: a second project with row-level security and performance checks, plus SQL basics. Month 3: mock interviews and, if useful, the PL-300 practice assessment. I measure progress with a self-test every two weeks."
**Explain simply:**
- Tie the plan to gaps you named in {{Q2}} and {{Q5}}.
- Month-by-month goals with an output each month (a project, a test score).
- Include a non-Power-BI skill employers ask for: SQL (57.5% of the 40-JD sample per research/market_skills_2026.md; non-random).
**Example:** Month 1 output: Calendar table + year-to-date and prior-year measures; Month 2: published project README; Month 3: score above 70% on a self-test.
**Version / licensing note:** Not version-specific.
**Edge cases:** If you have a job offer in the next month, reshuffle the plan to match the employer's stack.
**Likely follow-ups:**
- *What if you fall behind?* Cut scope, keep the daily habit.
- *Why SQL?* Data usually comes from databases.
**Common mistakes:** A vague "I'll keep learning"; an unrealistic plan; no measurable output.

### Q25 ⭐ 🟡 An HR colleague only reads Power BI reports and never touches filters or slicers. How would you coach them to explore the report themselves?
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Teaching skill, empathy and report-design sense.
**Say this in the interview:** "I would sit with them for 15 minutes with a question they care about, such as 'which department has the most absences?', and show them one slicer, then one cross-filter click. I would also add a short 'how to use this report' note on the page and make slicers obvious."
**Explain simply:**
- Start with their question, not the tool.
- A **slicer** is an on-page filter; **cross-filtering** means clicking one chart filters the others.
- Teach three moves: pick a slicer value, click a bar to filter others, use the Reset or Clear button (a bookmark can do this).
- Fix the report too: put slicers in a consistent place, label them, add a short guide.
**Example:** "Click 'Sales' in the department slicer; the absence card changes from 4.2% to 6.1%." (Illustrative numbers.)
**Steps:** Not run here. Add a clear-filters button: Insert > Elements > Buttons > Blank, then Format > Action > Type: Bookmark, pointing to a bookmark of the unfiltered view. Menu names may change by version, from memory, unverified.
**Version / licensing note:** Not verified; the viewer needs access to the report (licence rules in {{Q7}}).
**Edge cases:** Some viewers use phones or Teams; slicers may be hidden in the mobile layout.
**Likely follow-ups:**
- *What if they still do not use it?* Ask what stops them; maybe simplify.
- *How do you know it worked?* They ask a follow-up question or send you a screenshot of their own filter.
**Common mistakes:** Lecturing on features; teaching a tool before the question; designing a cluttered report.
