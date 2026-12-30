# Learning site retention: the full project explained

Everything about this project from start to end, with the reason for each step. Read it with the code open beside it.

## Contents

1. The question
2. The data, table by table
3. How I planned it
4. Step by step through the SQL
5. Step by step through the Python and Excel
6. The event tool part
7. Results, and how to read each one
8. Mistakes I avoided
9. Interview questions with answers
10. Words to know
11. The main numbers, worked out by hand
12. How one learner moves through the tables
13. Every table and column
14. Every output file
15. The Excel file, formula by formula
16. The five reports in Mixpanel or Amplitude, and what they mean
17. How the numbers were checked
18. More questions people ask

---

## 1. The question

Most products do not die because nobody tries them. They die because people try them and do not come back. So the product team of a learning site asks:

- How many learners come back, week after week?
- Is it getting worse?
- Can we see early who is going to stop, while we can still do something?

## 2. The data, table by table

| File | One row is | Rows | Columns I use |
|---|---|---|---|
| `learners.parquet` | One person on one course run | 32,593 | course, run, person, day joined, day left, final result |
| `page_visits.parquet` | One page, one day, one person | 10,655,280 | person, page, day, clicks |
| `pages.parquet` | One page of a course site | 6,364 | page, kind of page (lesson, forum, quiz ...) |
| `assessments.parquet` | One piece of work handed in | 173,912 | person, day handed in |

**Days are relative.** Day 0 is the first day of the course. Day -10 is ten days before. This is a gift for retention work: everyone is already lined up by their own start.

**Names of course runs.** "2013J" started in October 2013 and "2013B" in February 2013. The letter is the month: B is the second letter, J the tenth.

## 3. How I planned it

1. Decide **who counts** before anything else. In retention, the bottom of the fraction decides the answer.
2. Decide what **active** means: at least one click on the course site in that week.
3. Build the cohort table. A cohort is a group of people who started together.
4. When the curve does something odd, look for a boring reason first (a holiday, a deadline, a tracking fault).
5. When one year looks worse than another, ask whether the groups are the same.
6. When early behaviour "predicts" staying, ask whether keen people explain it.

## 4. Step by step through the SQL

### 03_learners.sql: who counts

- **3,097 people left before day 1.** I leave them out. The course never had a chance with them.
- **3,365 people never opened the site.** I keep them, except those who had left before day 1. If I dropped them, retention would look better than it is. Many analysts make this mistake because these people do not show up in the click table at all. That is why the query starts from the learner list and uses `LEFT JOIN` to the clicks.
- The base is 29,496 learners and **never changes**. A person who leaves in week 5 stays in the bottom of the fraction in week 20.

`weekly` has one row per learner per active week. `FLOOR(day / 7) + 1` turns days 0 to 6 into week 1.

### 04_retention.sql: the cohort table

Retention in week w = active learners in week w / everyone who started. Because it is measured in each week on its own, the curve can go **up** again when people return. (Another way, "came back in week w or later", can only go down.)

**4b and 4c. Is it getting worse?** Week 8 went from 70.3% (October 2013) to 65.0% (October 2014). Before telling anyone, I looked course by course:

| Course | Oct 2013 | Oct 2014 |
|---|---|---|
| AAA | 90.2% | 86.9% |
| BBB | 67.6% | 64.5% |
| CCC | did not run | **55.4%** |
| DDD | 77.6% | 65.5% |
| EEE | 76.4% | 70.8% |
| FFF | 73.9% | 75.8% |
| GGG | 40.4% | 44.2% |

Course CCC is new in October 2014, large, and low. Without it, 2014 is 67.8%. So of the 5.3 points, 2.7 come from the new course and 2.6 from the same six courses.

**4d. The winter hole.** In weeks 11 to 13 the October 2013 group falls to 42% and jumps back to 66% in week 14. A lost customer does not jump back. I tested the holiday idea: of the people active in week 10 and missing in week 12, 91.1% of October 2013 starters were back between weeks 13 and 16. The February groups, whose week 12 falls in spring, have a much smaller dip.

### 05_growth_accounting.sql: who makes up the active users

Every active learner in a week is exactly one of: **new** (first time ever), **kept** (also active last week), **came back** (active before, not last week). And some are **lost** (active last week, not now).

Week 5 of the October 2013 group: 5,858 active = 53 new + 5,145 kept + 660 came back. In the same week 755 were lost. The total looks calm, but underneath hundreds move in and out. A nudge can work on both flows.

How the query does it: `CROSS JOIN` makes a full grid of learners and weeks, so that missing weeks exist as rows. Then `LAG(active)` reads last week and `BOOL_OR(...) OVER (... UNBOUNDED PRECEDING AND 1 PRECEDING)` asks "ever active before?".

### 06_stickiness.sql: how often they come

DAU / WAU = average daily users / weekly users. In week 3 of the October 2013 group it is 0.495, which means 3.5 days a week. For a course site this is fine. A payment app may be lower and still healthy, and a chat app should be far higher. **There is no good number without knowing the product.**

### 07_first_week.sql: the early sign

| Days active in week 1 | Share of learners | Active in week 8 |
|---|---|---|
| 0 | 20.4% | 37.9% |
| 1 | 18.8% | 57.8% |
| 2 | 16.3% | 69.7% |
| 3 | 13.3% | 76.6% |
| 7 | 5.5% | 94.2% |

There is no magic number here where the curve suddenly bends. Each extra day helps a little less than the one before. Many blog posts promise an "aha moment". I looked for one and did not find it, and I say so.

**7c. The alarm.** "Not seen in days 0 to 2" flags 38% of learners. Half of them (49.6%) are gone by week 8, against 22.4% of the others. The flag catches 57% of all who are gone.

## 5. Step by step through the Python and Excel

**first_week_test.py**

The plain gap between learners with 3+ active days and the others is 30.1 points. But keen people do more of everything. So I compared **inside small groups**: same course run, and same answer to "did you look at the site before the start?". Then I averaged the gaps. Groups with plenty of both kinds count more. The gap falls to 22.2 points.

The range (21.1 to 23.1) comes from **bootstrapping**: draw the same number of learners at random, with repeats, 300 times, and look at the middle 95% of the answers.

22 points is still not the effect of a push. Other things that I cannot see, such as free time or money, may drive both. That is why the next step is a test.

**make_excel.py** builds a workbook with two sheets. `Data` holds plain counts. `Cohort table` calculates every percentage with `SUMIFS`, so it updates when the data changes. The small "Compare two groups" tool uses `INDEX` and `MATCH`. These are the Excel functions that interviewers ask about.

## 6. The event tool part

Product teams rarely write SQL for every question. They open Mixpanel or Amplitude. These tools need **events**: who, what, when, and details.

`make_events.py` turns course BBB 2013J into 88,115 events. Three design choices matter:

- **Clear names.** The source calls lesson pages `oucontent`, `resource` and `subpage`. All three become `Opened Lesson`, because a product manager thinks in lessons.
- **A fixed id for each event** (`insert_id`). If the sending stops half way and I send again, the tool drops the repeats.
- **Honest about what is made up:** the calendar dates, the hour, and the start event.

`send_events.py` sends 2,000 events at a time, the most both tools allow, waits when the tool is busy, and reads the key from the computer's environment, never from a file.

## 7. Results, and how to read each one

| Result | Say it like this | Do not say |
|---|---|---|
| Hole in weeks 11 to 13 | "A break. 9 in 10 came back" | "We lose 25 points of users in December" |
| 70.3% to 65.0% | "Half of the fall is a course that did not run before" | "Retention is down 5 points" and stop there |
| 38% to 94% | "Early use and staying go together" | "Make people come 7 days and they will stay" |
| The alarm catches 57% of the lost | "A cheap first filter. Half of the people it flags stay anyway" | "We can predict who leaves" |

## 8. Mistakes I avoided

1. **Survivor bias.** Counting only people who appear in the click table.
2. **A moving bottom.** Dividing by "people still enrolled" makes every curve look good.
3. **Comparing a holiday week with a normal week.**
4. **Quoting a total when the groups changed.**
5. **Calling a link a cause.**
6. **Using private details without need.** The source has age, disability and income band. I left them out.

## 9. Interview questions with answers

**Walk me through the project in one minute.**
"I looked at retention on a real learning site: 10.7 million rows, 29,000 enrolments. Week 8 retention is around 65 to 72%. There is a scary drop around week 12 in the October groups, but it is Christmas, and 91% of those people came back. Year on year, retention fell 5 points, and half of that is one new course. The best early sign is the first three days: people not seen by then are 38% of learners but 57% of those lost by week 8. I designed a test for a day 3 message and put one course into Mixpanel so the team can explore it without SQL."

(Say the last part only after you have done it.)

**How do you define retention?**
"First I fix who counts and what active means. Here: everyone enrolled on day 1, and at least one click in the week. Then I choose the type. I used 'active in that exact week', which shows people coming back. 'In that week or later' is smoother but hides breaks."

**What is a good retention rate?**
"It depends on how often the product is needed. I compare with the same product's earlier groups before I look at other companies."

**DAU/MAU is 20%. Good or bad?**
"It means that an average user comes about 6 days a month. For a chat app that is poor. For a course or a bank app it can be fine."

**How would you find the 'aha moment'?**
"List early actions, compare later retention for those who did and did not do each one, then control for how keen people were. After that, run a test that pushes the action, because only a test shows whether the action causes people to stay."

**Retention went up last month. What do you check?**
"Whether the mix of users changed, whether tracking changed, and whether the period had a holiday or a campaign. Then I look at it by cohort."

**Why is your number different from the dashboard?**
"Usually another definition of active, another time zone, or another starting group. I write mine at the top of every report."

## 10. Words to know

| Word | Meaning |
|---|---|
| Cohort | People who started in the same period |
| Retention | Share of a cohort that is active later |
| Churn | Share that stopped. One minus retention only if "stopped" is final |
| DAU, WAU, MAU | People active in a day, a week, a month |
| Stickiness | DAU divided by WAU or MAU |
| Resurrected | Came back after a gap |
| Activation | The first moment when a user gets real value |
| Holdout | People who do not get the change, so we can compare |

---

## 11. The main numbers, worked out by hand

**Splitting the yearly fall.**

1. Week 8 in October 2013: 70.3%. In October 2014: 65.0%. Change: -5.3 points.
2. Leave out course CCC, which did not run in October 2013: 2014 becomes 67.8%.
3. From the new course: 65.0 - 67.8 = **-2.7** (with unrounded numbers).
4. From the six courses that ran both times: 67.8 - 70.3 = **-2.6**.
5. Check: -2.7 - 2.6 = -5.3.

The second part can still hold a small mix effect, because the six courses did not keep exactly the same sizes. To go further, compare course by course, as in the table in section 4.

**Like for like.** Take one course run, DDD 2013J:

| Looked before the start? | 3+ days in week 1 | Learners | Active in week 8 |
|---|---|---|---|
| No | No | 154 | 48.1% |
| No | Yes | 29 | 89.7% |
| Yes | No | 683 | 71.9% |
| Yes | Yes | 841 | 87.2% |

1. Gap for people who did not look: 89.7 - 48.1 = 41.6 points. Weight: 29 x 154 / 183 = 24.4
2. Gap for people who looked: 87.2 - 71.9 = 15.3 points. Weight: 841 x 683 / 1,524 = 376.9
3. The code does this for all groups in all 22 course runs, and takes the weighted average: **22.2 points**.

Why this weight? A group with 29 people on one side tells us little, even if the other side is large. The weight is small when either side is small.

**The early alarm.**

- 11,138 of 29,496 learners were not seen in days 0 to 2: 37.8%.
- 49.6% of them are gone by week 8. This is the **precision** of the alarm: of those it flags, how many are really lost.
- They are 57.3% of everyone who is gone by week 8. This is the **recall**: of all lost learners, how many does it catch.
- Flagging everybody would catch 100% with a precision of 33%. Flagging nobody would annoy no one. A rule is always a trade between the two.

## 12. How one learner moves through the tables

Say a learner is active on days -3, 0, 1, 8 and 51, and never leaves.

| Table or column | Value | Why |
|---|---|---|
| `daily` | 5 rows | One per active day |
| `looked_before_start` | true | Day -3 |
| `days_active_first_3` | 2 | Days 0 and 1 |
| `days_active_week_1` | 2 | Days 0 to 6 |
| `active_week_8` | true | Day 51 is between 49 and 55 |
| `weekly` | weeks 1, 2 and 8 | FLOOR(0/7)+1 = 1, FLOOR(8/7)+1 = 2, FLOOR(51/7)+1 = 8 |
| Growth accounting | new in week 1, kept in week 2, lost in week 3, came back in week 8 | |

## 13. Every table and column

| Table | One row is | Columns |
|---|---|---|
| `raw_learners` | Learner on a course run | course_run, course, start_group, id_student, joined_day, left_day, final_result |
| `raw_visits` | Page, day, learner | course_run, id_student, day, activity_type, clicks |
| `daily` | Learner and active day | course_run, id_student, day, clicks |
| `learners` | Learner who was enrolled on day 1 | all of `raw_learners`, plus started, looked_before_start, days_active_first_3, days_active_week_1, active_week_8 |
| `weekly` | Learner and active week | course_run, id_student, week_no |

## 14. Every output file

| File | What it answers |
|---|---|
| `quality_checks.csv` | Is the data complete? |
| `q04a_cohorts.csv` | Retention by start group and week |
| `q04b_october_by_course.csv` | Year against year, course by course |
| `q04c_fall_split.csv` | New course or same courses? |
| `q04d_winter_break.csv` | Did the missing people come back? |
| `q05_growth_accounting.csv` | New, kept, came back, lost |
| `q06_stickiness.csv` | Days per week for active learners |
| `q07a_days_in_week_1.csv` | First week against week 8 |
| `q07b_split_by_early_look.csv` | The same for keen and less keen people |
| `q07c_early_alarm.csv` | How good is "not seen in 3 days"? |
| `q08a_like_for_like.csv` | The fair gap with its range |
| `q08b_nudge_test_size.csv` | How many learners a test needs |

## 15. The Excel file, formula by formula

- **Retention cell**, for example C5: `=SUMIFS(Data!$C$2:$C$81, Data!$A$2:$A$81, $A5, Data!$B$2:$B$81, C$4) / $B5`. It adds the active learners where the start group equals the row name and the week equals the column number, then divides by the size of the group. The `$` signs keep the row name in column A and the week in row 4 when the formula is copied.
- **Compare tool:** `=INDEX(grid, MATCH(group, names, 0), MATCH(week, heads, 0))`. MATCH finds the row and the column. INDEX reads the cell where they meet.
- **Lists:** the yellow cells use data validation, so nobody can type a group that does not exist.
- **Colours:** a two-colour scale. Darker blue means more people came back.

Practise: add a row "All groups together". You cannot average the four percentages, because the groups have different sizes. Use `SUMIFS` without the group condition, divided by the sum of the sizes.

## 16. The five reports in Mixpanel or Amplitude, and what they mean

| Report | What to look for | A sentence for the team |
|---|---|---|
| Trend | Steps and holes, not small wiggles | "Weekly users are stable until week 7, then fall by a fifth in week 8" is the kind of sentence that helps, once you have checked it in your own report |
| Funnel | The step with the largest loss **that we can change** | "73% have not opened a quiz in the first 30 days. First check when the quiz opens" |
| Retention | The height where the curve flattens | "Two in three still open the home page in week 7" |
| Cohort | A gap between two groups, and who is in them | "People who open a lesson in week 1 stay more often. They may also be the keen ones" |
| Flows | Paths nobody planned | "Many go from the home page to the forum" |

## 17. How the numbers were checked

1. The project was run again in an empty folder with an older version of DuckDB. All output files were identical.
2. In the growth table, new + kept + came back equals active in every week.
3. All 83 Excel formulas were recalculated in LibreOffice and compared with Python. **The file was not opened in Excel itself.**
4. The sender was run against a stand-in server that checks the limits on the tools' help pages and once answers "busy" on purpose. 88,115 events were sent, 88,115 different ids arrived. **It was not tried on a real project.**

## 18. More questions people ask

**Why does the curve go up in week 3?**
"Many courses have their first piece of work due around then. Retention per week follows deadlines. That is why I never compare one week with the next without a calendar." (The deadline idea is likely, but I did not test it. You can, with `assessments.parquet`.)

**What is the difference between N-day retention and rolling retention?**
"N-day: active exactly in that period. Rolling: active in that period or later. Rolling is higher, and its last points are not finished, because people still have time to return."

**How would you define churn here?**
"There are two kinds. Someone who formally leaves the course is certain. Someone who stops visiting may return, as December showed. I would call a learner lost after three weeks with no visit outside holidays, and then check how many come back after that, before I trust the number."

**Does the nudge need a holdout group even if everyone likes the idea?**
"Yes. Without one, we would compare with last year, and I showed that the mix of courses alone moved the number by almost 3 points."

**Which metric would you put on the wall?**
"Weekly active learners who opened a lesson, not only the home page. It counts people who get value, and it moves early enough to act."
