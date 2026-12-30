# Payments report writer: the full project explained

This file explains the whole project from the first question to the last test. The README is the short version. This is the long one.

**How to read it:** part 1 gives the idea and part 5 shows one report made by hand. Then open the SQL and Python files beside parts 7 to 12. Parts 15 and 16 are for revision.

## Contents

1. [The project in one minute](#1-the-project-in-one-minute)
2. [What has been run and what has not](#2-what-has-been-run-and-what-has-not)
3. [How the problem was approached](#3-how-the-problem-was-approached)
4. [Words to know](#4-words-to-know)
5. [One report, worked out by hand](#5-one-report-worked-out-by-hand)
6. [The data](#6-the-data)
7. [Step 1: facts from SQL](#7-step-1-facts-from-sql)
8. [Step 2: can the AI do the sums?](#8-step-2-can-the-ai-do-the-sums)
9. [Step 3: the AI writes, the checker reads](#9-step-3-the-ai-writes-the-checker-reads)
10. [Step 4: questions in plain English](#10-step-4-questions-in-plain-english)
11. [Step 5: pages, Excel and email](#11-step-5-pages-excel-and-email)
12. [Running it every quarter by itself](#12-running-it-every-quarter-by-itself)
13. [Mistakes made on the way](#13-mistakes-made-on-the-way)
14. [What the numbers say, and the limits](#14-what-the-numbers-say-and-the-limits)
15. [Questions people ask about this project](#15-questions-people-ask-about-this-project)
16. [Numbers to remember](#16-numbers-to-remember)
17. [Run it with your own model](#17-run-it-with-your-own-model)

---

## 1. The project in one minute

**The question:** A manager wants a short report for each of the 36 states and territories of India, every quarter. Can an AI write them, without a single wrong number?

**Why a business cares:** Writing the same report again and again takes an analyst days. AI writes fast, but it makes up numbers in a confident tone. One wrong number, and nobody trusts the report again.

**The data:** PhonePe Pulse, real payment figures for every state and district of India, up to July to September 2026.

**The idea in one line:** SQL does the sums, the AI writes the words, and a program checks every number.

**The answer:**

- **The AI cannot do the sums.** With raw numbers and the formulas, it got 92 of 180 right. In 11 states it even said "down" where the truth was "up".
- **With ready numbers it writes without a mistake.** All 180 sentences for 36 states were right at the first try.
- **The checker had holes.** I put 814 mistakes in on purpose. The first checker found 75% of them. After the repair it finds all.
- **Questions in English work when the AI only fills in a form.** 32 of 32 test questions were right, and 8 of these had to be refused.
- **For text that always has the same shape, a simple template is enough.** The method is what matters: SQL for facts, AI for words, a check before anyone reads it.

**The flow of the whole project:**

```
2 CSV files (states, districts)
   |  sql/01_checks.sql          5 checks. One problem stops everything
   |  sql/02_state_facts.sql     every number of the report
   v
facts, written as finished words ("up 25.4%")
   |  03_write_reports.py        the AI writes 5 sentences per state
   |  checker.py                 every number, unit and direction is checked
   |       problem? -> back to the AI once -> still a problem? -> fixed sentence
   v
36 web pages + 1 Excel file + 1 email draft

04_ask_the_data.py: a question in English -> the AI fills in a form -> fixed code runs the query
```

## 2. What has been run and what has not

Never claim something that has not been done.

| Part | State |
|---|---|
| SQL and all Python steps | Run. A second run from a clean copy gave the same results |
| The AI texts and answers | Real answers of the model Qwen3 4B, run on a computer with Ollama. Every answer is saved in `saved_answers.jsonl` |
| The 15 tests of the checker, and 814 mistakes put in on purpose | Run. All pass, all found |
| A second calculation of all report numbers with pandas, straight from the CSV files | Done once by hand. Same numbers as in the 180 sentences |
| The web pages | Opened in a browser (Chromium) |
| The Excel file | Made by Python. The formulas were calculated in LibreOffice. **Not opened in Microsoft Excel yet** |
| The email | A draft file only. **Nothing was sent,** and the address in it is an example |
| The schedule in part 12 | Written down, **not set up or tested** |
| Running on Windows | **Not done yet.** The code was run on Linux |

## 3. How the problem was approached

1. **Find out who does the sums.** The AI got raw numbers and had to work out the changes. The result decided the whole design (part 8).
2. **Give the AI finished facts.** Not `4049201005`, but `404.9 crore`. Not two numbers to compare, but `up 25.4%`.
3. **One sentence for each group of facts.** Then each sentence can be checked against its own facts. A right number in the wrong sentence is also a mistake.
4. **Check with fixed rules, not with another AI.** A rule gives the same result every time and can be tested.
5. **Always have a way out.** If the AI fails twice, a fixed sentence takes its place. So the report is never late because of the AI.
6. **Let the reader ask more,** but do not let the AI write SQL. It fills in a form with a few allowed values.

### Main choices, and what was not done

| Choice | Why | What was not done, and why |
|---|---|---|
| DuckDB | Real SQL with window functions, no server to install | PostgreSQL would also work. The data is small |
| Finished text as facts | The AI only has to copy | Letting it round. It would sometimes round wrongly |
| Five sentences | A manager reads them in 20 seconds | A long text. More words, more mistakes |
| A form instead of free SQL | Every possible query is known and safe | Free text-to-SQL can do more, but it can also give a wrong query that runs without an error |
| A small local model | Free, and the data stays on the computer | A paid service was not tried |

## 4. Words to know

| Word | Meaning |
|---|---|
| UPI | The Indian system for paying from bank to bank with a phone |
| Lakh, crore | 100,000 and 10,000,000. One lakh crore is 1,000,000,000,000 |
| Quarter | Three months. Q3 here is July to September (calendar year, not the Indian financial year) |
| Quarter on quarter | Compared with the three months before |
| Year on year | Compared with the same quarter a year before. This removes the effect of the season |
| Percent and percentage points | From 64.4% to 66.2% is a rise of 1.8 **points**, but of 2.8 **percent** |
| Hallucination | The AI says something that is not true, in a confident tone |
| Grounding | Giving the AI the facts it must use |
| Guardrail | A fixed rule around the AI that stops bad output |
| Fallback | What happens when the AI fails |
| Structured output | The answer comes in a fixed form (JSON) |
| Semantic layer | A fixed list of measures with one definition each. Questions can only use these |

## 5. One report, worked out by hand

**Telangana, July to September 2026.** The three rows that are needed:

| Quarter | Payments | Value in rupees | Payments to shops |
|---|---:|---:|---:|
| 2025 Q3 | 3,228,865,085 | 4,188,712,492,031 | 2,078,091,958 |
| 2026 Q2 | 3,878,232,440 | 5,128,045,744,092 | 2,560,637,907 |
| 2026 Q3 | 4,049,201,005 | 5,171,938,172,632 | 2,680,113,148 |

- **Payments:** 4,049,201,005 / 10,000,000 = **404.9 crore**
- **Against the quarter before:** 4,049,201,005 / 3,878,232,440 - 1 = 0.0441 = **up 4.4%**
- **Against a year ago:** 4,049,201,005 / 3,228,865,085 - 1 = 0.2541 = **up 25.4%**
- **Value:** 5,171,938,172,632 / 1,000,000,000,000 = **₹5.17 lakh crore**, up 23.5% in a year
- **Average payment:** 5,171,938,172,632 / 4,049,201,005 = **₹1,277**. A year ago: 4,188,712,492,031 / 3,228,865,085 = **₹1,297**
- **Share to shops:** 2,680,113,148 / 4,049,201,005 = **66.2%**. A year ago: 64.4%
- **Biggest district:** Rangareddy, 908,736,447 / 4,049,201,005 = **22.4%**

**A useful observation:** payments grew faster (25.4%) than value (23.5%). So the average payment fell. People use the phone for smaller and smaller purchases.

**The report that the AI wrote from these facts:**

> - Telangana made 404.9 crore payments in July to September 2026, up 4.4% from the quarter before and up 25.4% from a year ago.
> - The payments were worth ₹5.17 lakh crore, up 23.5% from a year ago.
> - The average payment fell from ₹1,297 a year ago to ₹1,277.
> - Shops received 66.2% of all payments, up from 64.4% a year ago.
> - Rangareddy had the most payments, with 22.4% of the total, and Medak grew fastest, up 33.8% in a year.

## 6. The data

**Source:** PhonePe Pulse, published by PhonePe on GitHub. Licence: Community Data License Agreement, Permissive, version 2.0. The licence text is in `data/raw/PHONEPE_PULSE_LICENSE.txt`.

PhonePe is one of the largest payment apps in India. **The data covers PhonePe only, not all UPI payments.** The report says so on every page.

The original is about 11,500 small JSON files. `python/00_collect.py` turns them into two tables:

**`state_quarter.csv`, 1,260 rows** (36 states and territories × 35 quarters, from 2018 Q1 to 2026 Q3)

| Column | Meaning |
|---|---|
| state, quarter | For example Telangana, 2026-Q3 |
| payments | Number of payments |
| value_rupees | Money paid, in rupees |
| shop_payments | Payments to shops and businesses ("Retail" in the source) |
| person_payments | Payments from person to person ("P2P") |
| bill_payments | Recharges and bills ("Utility") |
| registered_users | People signed up so far, since the start |
| registered_shops | Shops signed up so far |

**`district_quarter.csv`, 27,405 rows.** The same two main figures for each district.

**Things to know:**

- PhonePe changed its definitions in 2026 and published all old quarters again. Older copies of this data on the internet **do not match** and must not be mixed in.
- One cell for bill payments is empty: Lakshadweep in 2018 Q1. SQL uses `COALESCE(bill_payments, 0)`. The number of shops is empty for some small states in 2018. It is not used in the report.
- Names were made readable: "medchal malkajgiri district" becomes "Medchal Malkajgiri".

## 7. Step 1: facts from SQL

**File:** `sql/01_checks.sql` runs five checks. If one fails, the program stops before any text is written.

| Check | Result |
|---|---|
| Every state has every quarter | ok |
| One row per state and quarter | ok |
| Shop + person + bill payments = all payments | ok, exact |
| Districts add up to the state (payments) | ok, exact |
| Districts add up to the state (rupees) | ok, within 0.001% |

**Why first?** An AI writes a beautiful sentence about wrong data. The check has to come before the text.

**File:** `sql/02_state_facts.sql`. The main part uses window functions:

```sql
LAG(payments, 1) OVER w AS payments_last_quarter,
LAG(payments, 4) OVER w AS payments_last_year,
...
WINDOW w AS (PARTITION BY state ORDER BY quarter)
```

- `LAG(payments, 1)` takes the value from one row before, `LAG(payments, 4)` from four rows before. Four quarters are one year.
- `PARTITION BY state` starts again for every state, so that Bihar does not look back into Assam.
- This only works because no quarter is missing. That is what the first check is for.
- `ORDER BY quarter` works as text, because `2025-Q4` comes before `2026-Q1` in the alphabet.

For the districts:

```sql
ARG_MAX(district, payments) AS biggest_district,
ARG_MAX(district, payments / payments_last_year) FILTER (WHERE share_of_state >= 1) AS fastest_district
```

- `ARG_MAX(a, b)` gives the `a` of the row where `b` is largest.
- `FILTER (WHERE share_of_state >= 1)` leaves out tiny districts. A district that goes from 10 to 30 payments grows by 200%, and that is not news.
- `AND NOT districts_changed` leaves the growth empty when the state's list of districts is not the same as a year ago. Part 13 tells how this was found.

The districts of this year and last year are put side by side with a `FULL JOIN`. It also keeps districts that exist in only one of the two years. With `LAG` they would not be noticed.

**File:** `python/facts.py` turns each number into the exact words for the report, for example `count(4049201005)` gives `404.9 crore`. The facts come in five groups. Each group also says what the checker needs: which texts must appear (`must`), which number goes with which direction (`moves`), and which number belongs to which place (`belongs`).

## 8. Step 2: can the AI do the sums?

**File:** `python/02_can_ai_do_the_sums.py`

The AI got the three rows of a state, like the table in part 5, and was asked for five results: the average payment, two changes in payments, the change in value, and the share to shops. An answer counts as right if it is within 0.1 points (with a little room for rounding), or within 1 rupee.

**Results for 36 states, 180 sums:**

| Sum | Right | Wrong direction |
|---|---:|---:|
| Share of payments to shops | 32 of 36 | |
| Payments against the quarter before | 29 of 36 | 0 |
| Payments against a year ago | 21 of 36 | 0 |
| Average payment | 8 of 36 | |
| Value against a year ago | 2 of 36 | **11** |
| **All** | **92 of 180 (51%)** | |

The formulas stand in the prompt. Without them, in the first try, 31 of 180 were right.

**Look at Telangana, the example of part 5:**

| Sum | AI | SQL |
|---|---:|---:|
| Average payment | ₹12,773.8 | ₹1,277.3 |
| Payments against the quarter before | 4.4% | 4.4% |
| Payments against a year ago | 22.4% | 25.4% |
| Share to shops | 66.2% | 66.2% |
| Value against a year ago | 0.8% | 23.5% |

- **Two answers are exactly right,** and that is the danger. A reader who checks those two will trust the other three.
- **The average payment is ten times too high.** The digits are right, the decimal point is not. This kind of mistake was made for 17 of 36 states.
- **In 11 states the AI said that the value fell. In truth it rose** by 12% to 37%.

**Why does an AI fail here?** It does not calculate like a calculator. It writes the most likely next piece of text. "4,049,201,005 divided by 3,228,865,085" is a text for the model, and a likely way to go on is "up 20-something percent". It had to answer at once, without steps in between. A larger model, or one that may write down its steps, would probably do better. SQL does not need to do better.

**This test decided the design:** the AI never works out a number in this project.

## 9. Step 3: the AI writes, the checker reads

**File:** `python/03_write_reports.py`

**The prompt,** in full:

```
You write a short quarterly report on digital payments for a busy manager in India.
You get facts in five groups. Write exactly one plain sentence for each group.
Rules:
- Copy every number exactly as it is written, with its unit. Never round, add, or work out a new number.
- Use every fact of the group. Say clearly whether things went up or down.
- Do not give reasons, opinions, or facts that are not in the group.
- Each sentence has a verb, ends with a full stop, and can be read alone.
The style, shown with invented numbers for another state:
"Kerala made 26.1 crore payments in January to March 2024, up 3.0% from the quarter before and up 41.2% from a year ago."
(and four more example sentences, one per group)
Answer only with JSON with the keys s1_payments, s2_value, s3_average, s4_types, s5_places.
```

"Do not give reasons" is important. An AI likes to add "due to the festival season". The data does not say that.

**The checker** (`python/checker.py`) has no AI. It reads each sentence and asks:

1. **Is every number in the facts, with the same unit?** `226.0 lakh` instead of `226.0 crore` is stopped.
2. **Is anything missing?** Every number and name on the list must be there.
3. **Is the direction right?** For each change the nearest direction word is found (rose, grew, up; fell, down, declined). It must match.
4. **Does the number stand with the right place?** The share of Patna must not be given to another district.
5. **Does the change stand with the right period?** "4.4% from the quarter before" must not become "4.4% from a year ago".
6. **Is the old number told as the old one?** "Fell from ₹1,277 a year ago to ₹1,297" has two right numbers in the wrong places.
7. **Is it a whole sentence?** It needs a verb and a full stop.

How numbers are found:

```python
NUMBER = re.compile(r"₹?\s?(?:\d[\d,]*\d|\d)(?:\.\d+)?\s?(?:lakh crore|crore|lakh|%)?")
```

It takes an optional ₹, digits with commas, an optional decimal part, and an optional unit.

**What happens after a problem:**

1. The sentence goes back to the AI, together with the problem in plain words.
2. The new sentence is checked again.
3. If it still fails, `fixed_sentence()` writes a plain sentence without AI.

At the end every final sentence goes through the checker once more. The line `assert check(entry["final"], group) == []` stops the program if one fails.

### Results for 36 states, 180 sentences

| | Sentences |
|---|---:|
| Passed at the first try | **180** |
| Sent back to the AI | 0 |
| Replaced by a fixed sentence | 0 |

**The same model that got half of the sums wrong copied every number right.** The task was the difference, not the model.

I read all 180 sentences as well. The numbers are right and the English is clean. One sentence sounds odd: "flat 0.0% from the quarter before" (Sikkim).

### Is the checker any good?

A checker that finds nothing may be blind. So `python/06_test_the_checker.py` puts one mistake into each right sentence, in nine ways, and counts what the checker finds.

| Mistake put in | Sentences | Found by the first checker | Found now |
|---|---:|---:|---:|
| One digit changed | 180 | 180 | 180 |
| Wrong unit (crore, lakh) | 72 | 72 | 72 |
| Up and down exchanged | 174 | 144 | 174 |
| A number left out | 180 | 180 | 180 |
| Change in the quarter and in the year exchanged | 36 | **0** | 36 |
| Wrong months | 36 | **0** | 36 |
| This year and last year exchanged | 72 | **0** | 72 |
| Two districts exchanged | 28 | **0** | 28 |
| A district of another state | 36 | 36 | 36 |
| **All** | **814** | **612 (75%)** | **814 (100%)** |

The first checker looked only at the numbers, and not enough at what stands beside them. Rules 5 and 6 were added after this test, and rules 2, 3 and 4 were made stricter. The 180 sentences were then checked again, and all passed.

**100% does not mean perfect.** It means that these nine kinds are found. The rules were repaired with the same mistakes in view, so a tenth kind may still pass.

### Would a template not do the same?

For these five sentences, yes. `fixed_sentence()` writes them without AI, and it is faster and never wrong. This is an honest result of the project: **if the text always has the same shape, use a template.** The AI becomes useful when the shape changes, for example with free questions (part 10), other languages, or a summary of comments. What stays the same is the method: facts from SQL, words from the AI, and a check before anyone reads it.

## 10. Step 4: questions in plain English

**File:** `python/04_ask_the_data.py`

After the report the manager asks: "Which 3 states had the most payments?" The AI does **not** answer. It fills in this form:

```json
{"asked": "3 states with the most payments", "how": "highest", "measure": "payments", "place": "all states", "quarter": "2026-Q3", "top": 3, "unavailable": false}
```

Fixed code turns the form into a query and writes the answer: `payments, highest, 2026-Q3: Maharashtra 521.9 crore; Karnataka 474.4 crore; Telangana 404.9 crore`.

| Field | Allowed values |
|---|---|
| asked | the question in a few plain words. The AI writes this first, to sort its thoughts |
| how | one_number, change_in_a_year, highest, lowest |
| measure | payments, value, average_payment, shop_share, registered_users |
| place | India, all states, or one of the 36 |
| quarter | one of the 35 quarters |
| top | a whole number. The code limits it to 1 to 10 |
| unavailable | true if the data does not hold the answer. Decided last |

**Why this is safe:** the AI cannot write `DROP TABLE`, cannot invent a column, and cannot write a number. The worst it can do is to choose the wrong measure or place. The answer always shows what was looked up, so the reader can notice.

**This list of measures is called a semantic layer.** "Average payment" has one definition, `SUM(value) / SUM(payments)`, and everyone gets the same number.

**The test:** 40 questions with the right form written by hand (`tests/questions.csv`). 8 for practice, 32 for the final test. 8 of the 32 cannot be answered from the data. Two are in Telugu and Hindi with English letters. An answer is right only if it is the same as the answer from the right form.

| | Questions | Right |
|---|---:|---:|
| Practice | 8 | 7 |
| **Final test** | **32** | **32** |
| of these: can be answered | 24 | 24 answered |
| of these: cannot be answered | 8 | 8 refused |

**The one mistake,** in the practice part: "What part of payments in Assam goes to shops now?" The AI chose `how: highest`, so the answer was a list ("Chandigarh 70.9%") and not Assam (58.4%). The answer line shows `shop share, highest`, so the reader can see that something else was looked up.

**32 of 32 is not a promise.** There are three reasons to be careful:

- The questions are short and I wrote them myself. Real people ask in stranger ways.
- With 32 questions and no mistake, the true rate can still be as low as about 91% (rule of three: 3 / 32 = 9% mistakes).
- The same 32 questions had been asked once before with an older form. Part 13 tells the story.

## 11. Step 5: pages, Excel and email

**File:** `python/05_make_pages.py`

- **36 web pages,** one per state, in `outputs/reports/2026-Q3/`. Each is one file with the five sentences, a chart of nine quarters, and a table. The chart is SVG, drawn by a few lines of Python, so the page needs no internet.
- **One Excel file,** `outputs/overview_2026-Q3.xlsx`, with all states side by side and a sheet that shows who wrote each sentence (AI first try, AI second try, or fixed).
- **One email draft,** `outputs/email_draft_telangana.eml`. Double-click opens it in a mail program. The program does not send anything.

**"Look twice" marks.** Four simple rules mark unusual results, for example a district that grew by more than 75% in a year. For this quarter:

| State | Mark |
|---|---|
| Andhra Pradesh, Delhi, Goa, Haryana | The list of districts is not the same as a year ago, so growth per district cannot be compared |
| Meghalaya | West Jaintia Hills grew by 185.4% in a year. This is unusual |
| Meghalaya | The value of payments is lower than a year ago |
| Bihar, Himachal Pradesh, Odisha, Uttarakhand | Fewer payments than in the quarter before |

**What a look at the source shows.** In the four states of the first line, new districts appeared in July to September 2026, for example Old Delhi and Outer North in Delhi. In West Jaintia Hills the payments jumped from 5.7 lakh to 16.0 lakh between two quarters and fell to 10.3 lakh later. The data does not say why. Until somebody knows, this number should not go into a presentation.

Such jumps are often not real growth. District borders change, or payments are counted in another place. A person has to find out before the number goes into a presentation.

## 12. Running it every quarter by itself

PhonePe publishes new data about once every three months. The steps:

```
git clone --depth 1 https://github.com/PhonePe/pulse
python python/00_collect.py pulse
python run_all.py 2026-Q4
```

**On Windows, with Task Scheduler:**

1. Put the three lines into a file `report.bat` in the project folder, with `cd /d` and the full path of the folder as the first line.
2. Open Task Scheduler, choose **Create Basic Task**, then **Monthly**.
3. Action: **Start a program**, and choose `report.bat`.

This has been written down but not set up or tested. On Linux or Mac, `cron` does the same job.

**What must be in place before this runs alone in a company:** somebody gets a message when a check fails, the log is kept, and a person reads the "look twice" list before the report goes out.

## 13. Mistakes made on the way

**1. The checker stopped its own safe sentence.** The fixed sentence says "Payments to shops made **up** 64.2% of the total, **down** from 64.3%". The checker read "up" and "down" and reported a mixed direction. Now "made up" is not counted as a direction, and there is a test for it. **Lesson:** test the checker with right sentences too, not only with wrong ones.

**2. Growth that was not growth.** The first report for Delhi said that the North East district grew fastest, by 80.6% in a year. The "look twice" rule marked it, so I looked at the districts. In July to September 2026 the data has three new districts in Delhi (Old Delhi, Central North and Outer North), and Shahdara is gone. The borders had changed, not the payments. The same happened in Andhra Pradesh, Goa and Haryana. Now SQL compares the two lists of districts and leaves the growth out when they differ. **Lesson:** the AI copied the number perfectly, and the checker was happy. Only a person who asks "can this be true?" finds such a mistake.

**3. Notes instead of sentences.** The first texts had the right numbers but read like notes: "₹1,362, down from ₹1,413". Two things helped: five example sentences in the prompt, and a new rule in the checker (verb and full stop).

**4. The question tool that refused everything.** The first version of the form began with `can_answer`. The AI had to decide that before it had thought about the question, and it said "no" almost every time: 1 of 8 practice questions was right. In the new version it first writes the question in its own words, then fills in the form, and decides last. With three examples in the prompt, 7 of 8 were right. The 32 final questions had already been asked once with the first version (7 right, nearly all of them refusals). No question and no right answer was changed afterwards.

**5. A checker with holes.** All 180 sentences passed at the first try. That looked too good, so I put mistakes in on purpose. The checker found only 612 of 814. It did not notice when two right numbers had changed places. Part 9 has the table. **Lesson:** a test that is always green has to be tested itself.

**6. The year with a comma.** In "July to September 2026, down 1.3%" the first version of the number rule took `2026,` with the comma as a number that was not in the facts. The rule was repaired so that a number must end with a digit.

**7. A chart with mixed quarters.** The first chart showed the quarters in the wrong order, and bars in crore stood beside bars in lakh. DuckDB returns rows in any order when there is no `ORDER BY`. All numbers in the text were right, and no test failed. I saw it only when I opened the page. **Lesson:** look at what the reader will look at.

**8. Order of fields.** Ollama writes the fields in alphabetical order. That is why the sentences are called `s1_` to `s5_`, and why "unavailable" comes last in the form.

## 14. What the numbers say, and the limits

**What the payments data shows for July to September 2026:**

- **All of India:** 4,037 crore payments worth ₹45.13 lakh crore. That is 22.3% more payments and 18.3% more value than a year ago.
- **Smaller payments:** the average fell from ₹1,156 to ₹1,118. It fell in 33 of 36 states and territories.
- **Shops:** 64.2% of all payments went to shops, up from 62.5%.
- **Big three:** Maharashtra, Karnataka and Telangana make 34.7% of all payments.
- **Telangana is third,** ahead of Uttar Pradesh, which has about six times as many people.
- **Growth everywhere:** payments rose in all 36, from 12.3% (Dadra and Nagar Haveli and Daman and Diu) to 32.6% (Arunachal Pradesh).

**Limits**

- **PhonePe only.** Another app may be stronger in some states.
- **The checker checks numbers, directions and places. It does not check style** or every possible wrong claim. A sentence such as "a healthy result" would pass. That is why the prompt forbids opinions, and why a person should read a sample.
- **The question tool knows five measures.** Everything else is refused, or should be.
- **A small model on a slow computer.** Writing one report took about 46 seconds here.
- **Growth is not explained.** The data does not say why.

**What could come next:** a comparison with the official UPI totals of the NPCI, a page for one district, or the same test with a second model.

## 15. Questions people ask about this project

**Why does the AI not do the sums?** I tested it. See part 8. SQL gives the right answer every time, and anyone can read how.

**How do you stop the AI from making up numbers?** It gets finished facts, it may only copy, and a program compares every number in the text with the facts. If a number is not there, the sentence is not used.

**Why not ask a second AI to check the first?** A second AI makes mistakes too, and its mistakes are hard to find. A rule gives the same result every time and can be tested.

**What can the checker not see?** Things without numbers. If the AI adds "a strong result" to a right sentence, it passes. So the prompt forbids opinions, and a person reads a sample.

**What happens if the AI model is not running?** Now the program stops with a clear message. Every sentence already has a fixed version, so for real use I would let the report come out with these.

**What is a hallucination? Give an example.** A confident statement that is not true. Part 8 is full of them.

**Why year on year and not only quarter on quarter?** Because of the season. October to December has the festivals, so the next quarter often looks weak. The same quarter a year before has the same season.

**What is a window function?** It looks at other rows without grouping them away. `LAG(payments, 4) OVER (PARTITION BY state ORDER BY quarter)` puts last year's number next to this year's.

**Average payment: why not the average of the districts' averages?** A small district would count as much as Hyderabad. The right way is total value divided by total number of payments.

**Why not let the AI write SQL?** It can, and for many tables it is useful. The risk is a query that runs without an error and answers another question. With five measures, a form is enough, and every possible query was written by a person.

**How would you add a new measure?** One line in `MEASURES`, one line in the prompt, and new test questions.

**How is this better than a Power BI dashboard?** It is not better, it is different. A dashboard is for looking around. A report is for someone who has 20 seconds. Both should use the same SQL.

**What about Copilot in Power BI?** It does something similar inside Power BI, and it needs a paid Fabric or Premium capacity. I have not used it in this project. The idea is the same: good names, clear definitions, and checking the answer.

**How do you know that the source data is right?** I cannot check PhonePe's own counting. But I check that states, types and districts add up, and that no quarter is missing.

**What was the hardest part?** The checker. A sentence can be wrong in more ways than I first thought.

## 16. Numbers to remember

| Number | Meaning |
|---|---|
| 36 | reports, one for each state and territory |
| 92 of 180 | sums right when the AI calculates, with formulas in the prompt (31 without) |
| 11 | states where the AI said "down" and the truth was "up" |
| 180 of 180 | sentences right at the first try with ready numbers |
| 612, then 814 of 814 | mistakes found by the checker, before and after the repair |
| 32 of 32 | test questions right (7 with the first form) |
| 80.6% | the growth in Delhi that was only a change of the district list |
| 4,037 crore, ₹45.13 lakh crore | payments and value, India, July to September 2026 |

## 17. Run it with your own model

The project runs without a model, because the answers are saved. To ask the model again:

1. Install Ollama from ollama.com (free, no account). A laptop with 8 GB of memory is enough for this model.
2. In a terminal: `ollama pull qwen3:4b-instruct` (about 2.5 GB).
3. Ask your own question: `python python/04_ask_the_data.py "Which 5 states grew most?"`. Try to find questions that break it. (This one does. Growth cannot be ranked with this form, so it answers with the growth of India.)
4. Run everything with fresh answers. In PowerShell: `$env:AI_FRESH="1"; python run_all.py`

**The model file used here** came from the Docker Hub copy of the same model (`ai/qwen3:4b-instruct-2507-q4_K_M`) and was loaded into Ollama under the name `qwen3:4b-instruct`. Small differences on another computer are normal.
