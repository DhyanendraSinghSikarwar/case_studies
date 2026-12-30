# Search experiment: the full project explained

Everything about this project from start to end, with the reason for each step. Read it with the code open beside it.

## Contents

1. The question
2. The data, column by column
3. How an experiment works, in plain words
4. Step by step through the SQL
5. Step by step through the Python
6. Results, and how to read each one
7. Mistakes I avoided
8. Interview questions with answers
9. Words to know
10. The main numbers, worked out by hand
11. Two sessions, followed through the code
12. Every table, column and file
13. The formulas in stats_tools.py, one by one
14. How to run a test from start to end: a checklist
15. How the numbers were checked
16. More questions people ask

---

## 1. The question

A search team ran a test with two groups, a and b. The product manager asks: "Which one wins, and can we launch it?"

Everyone expects an analyst to answer the first half. The value is in the second half: can this test be believed?

## 2. The data, column by column

400,165 rows from Wikipedia search, 1 to 8 March 2016.

| Column | Meaning | Watch out |
|---|---|---|
| `uuid` | Id of the event | No repeats |
| `timestamp` | Time as a long number, 20160301103842 | 4 rows are broken: `2.0160303e+13`. A spreadsheet has probably rounded them |
| `session_id` | One search session | |
| `group` | a or b | The source does not say what differed |
| `action` | `searchResultPage`, `visitPage`, `checkin` | |
| `checkin` | Seconds the page has been open | Only for `checkin` rows |
| `page_id` | Links a page with its check-ins | |
| `n_results` | How many results were found | 0 means an empty page |
| `result_position` | Which result was clicked | 1 is the top |

**An example session:** results page with 7 results, click on result 1, check-ins at 10, 20, 30 and 40 seconds. So this person read for 40 to 50 seconds.

## 3. How an experiment works, in plain words

1. **Split by chance.** Each person or session gets a or b by coin flip. Then the groups are alike in everything except the change.
2. **Choose one main metric before the start.** With ten metrics, one will look good by luck.
3. **Work out the size.** Small changes need many people.
4. **Wait until the end.**
5. **Check the test before the result.** Is the split right? Is the logging the same in both groups?
6. **Read the result with its range**, then decide.

Step 5 is where this test fails.

## 4. Step by step through the SQL

### 01_load.sql

`TRY_STRPTIME` turns the number into a time and gives NULL for the 4 broken rows. If I had forced them, they would have become midnight, and the gaps between their events would be hours or days off. I keep the events (the click still happened) but never use their time.

### 02_checks.sql

Event ids are never repeated, no session is in both groups, and 77 sessions have no search page. Those 77 are cut at the start, so I leave them out of the rates.

### 03_sessions.sql

One row per session: number of events, searches, clicks, empty searches, best position clicked.

**Why per session?** Because sessions were put into groups. **The unit that was split is the unit you analyse.** If I count searches, a session with 20 searches counts 20 times, and those 20 are not independent.

### 04_product_metrics.sql

Before any test talk, how is search doing? 67% of first clicks go to result 1. About 18% of searches find nothing. This is what a product analyst brings to the table besides the test.

## 5. Step by step through the Python

### 01_readout.py: the result, then the checks

The result: 66.96% against 17.37%, p-value almost zero. **A tiny p-value says "this is not luck". It does not say "this is the effect of the change".** Broken logging also gives tiny p-values.

What made me suspicious: 50 points. Teams that run search tests are happy with half a point. There is a rule of thumb for this, Twyman's law: any number that looks interesting or different is usually wrong.

Then I looked at the shape of the groups, not at the metric:

| Events in the session | Group a | Group b |
|---|---|---|
| 1 | **0%** | **72%** |
| 2 | 15% | 12% |
| 3 or more | 85% | 17% |

No group of real people has zero one-event sessions. So sessions were lost, or never sampled, in a. And one-event sessions are exactly the sessions **without a click**. Take them away and the click rate shoots up by itself.

I also tried a repair: use only sessions with two or more events in both groups. The gap falls to 5.8 points. It is tempting to report that. I do not, because choosing sessions by what happened **after** the split breaks the coin flip. The groups are no longer alike.

**The split check** (sample ratio mismatch, SRM): 29,420 against 38,531. If the plan was 50/50, the chance of this is about 1 in 10^267. The usual alarm line is 0.001.

### 02_practice_tests.py: testing the test

I take one group, split it by coin flip, and compare the halves. Nothing differs, so every "winner" is a false alarm. I repeat this 2,000 times.

| Method | False alarms, group a | False alarms, group b |
|---|---|---|
| One look at the end | 5.0% | 4.2% |
| A look every day, stop at the first winner | **17.4%** | **17.4%** |
| Clicks per search, counted per session | 5.0% | 4.0% |
| Clicks per search, each search on its own | **43.4%** | 4.4% |

- **Looking every day** gives eight chances to be fooled instead of one.
- **Each search on its own** is a disaster in group a, where sessions have 3.1 searches, and harmless in group b, where they have 1.1. The size of the problem depends on how many rows each session has.

The right way for "clicks per search" is the **delta method**: keep one pair (clicks, searches) per session, and measure how much sessions differ from each other. `ratio_and_variance` in `stats_tools.py` does it in four lines.

### 03_next_test.py: how long next time

From 17.2%, a rise of 1 point needs 22,889 sessions per group. With about 4,800 a day in each group, that is 5 days. I still recommend 14 days, because people search differently on weekends, and a new design is often clicked just because it is new.

### tests/test_stats_tools.py

Six tests. Four compare my formulas with `scipy` and `statsmodels`. One checks the delta method against resampling. One checks that the split check stays quiet for an even split.

## 6. Results, and how to read each one

| Result | Say it like this | Do not say |
|---|---|---|
| 67% against 17% | "The groups were not recorded in the same way" | "Version a wins by 50 points" |
| 5.8 points after the repair | "Even like this the groups differ, so I do not use it" | "The true effect is about 6 points" |
| 17.4% false alarms | "Eight looks more than triple the false alarms" | "Never look at a running test". Looking for harm is fine |

## 7. Mistakes I avoided

1. **Reporting the result first and checking later.** Once people hear "50 points", they do not want to hear "but".
2. **Repairing the data to save the test.**
3. **Guessing the reason.** I say what is missing. I do not claim to know why.
4. **Counting clicks when sessions were split.**

## 8. Interview questions with answers

**Walk me through the project in one minute.**
"I read out a real search test where one version seemed to win by 50 points. Before I believed it, I checked the groups. One of them had no sessions with a single event at all, while 72% of the other group's sessions were like that. So the click rates could not be compared, and I recommended no launch. Then I tested the method itself with 2,000 fake tests. Looking every day pushed false alarms from 5% to 17%. I ended with a plan for a clean repeat."

**What is a p-value?**
"If nothing had changed, how often would I see a gap at least this big? It is not the chance that the change works."

**What is statistical power?**
"The chance to notice a real effect of the size I care about. 80% is common."

**How do you choose the sample size?**
"From four numbers: today's rate, the smallest rise worth having, the false alarm rate and the power. The smallest rise is a business choice, so I ask the product manager."

**What is SRM and what do you do about it?**
"The groups do not have the sizes that were planned. I stop reading the result and look for the reason: a redirect that loses people, logging that differs, bots. Then we run the test again."

**The main metric is up, but a guardrail is down. Do you launch?**
"Not at once. I check whether the guardrail drop is real and how big it could be. If page load got slower and orders rose, I ask if we can keep the gain without the slowness. The limits should be agreed before the test."

**The test is flat. What now?**
"I look at the range. If it still includes a rise that we would want, the test was too small. If the range is narrow around zero, the idea does not work, and that is useful to know."

**When would you not run an A/B test?**
"When there are too few users, when the change cannot be shown to only half of them, when it is a legal or safety fix, or when the answer would come too late. Then I compare over time with a similar group. Case study 4 shows how."

## 9. Words to know

| Word | Meaning |
|---|---|
| Control, treatment | The group without and with the change |
| A/A test | A test where both groups get the same thing, to check the setup |
| SRM | Sample ratio mismatch: the group sizes are not as planned |
| MDE | Minimum detectable effect: the smallest change the test can notice |
| Peeking | Reading the result again and again and stopping when it looks good |
| Novelty effect | People click because it is new. It fades |
| Delta method | A way to get the right range for a metric that is one total divided by another |

---

## 10. The main numbers, worked out by hand

**The split check.** 29,420 + 38,531 = 67,951 sessions. With 50/50, each group should have 33,975.5.

1. Group a is 4,555.5 below. 4,555.5^2 / 33,975.5 = 610.8
2. Group b is the same distance above: 610.8
3. Sum: 1,221.6. This is the chi-square value. For a fair split it is below 3.84 in 95% of cases, and below 10.8 in 99.9%.

1,221 is not a near miss. If 50/50 was the plan, something is broken.

**Why missing sessions raise the click rate.** Group b has 38,531 sessions. 27,588 of them have a single event, and almost none of those has a click.

- With all sessions: 17.4% have a click.
- Only sessions with two or more events: 6,691 / 10,943 = **61.1%**.

Nothing about the search changed between these two lines. Only the bottom of the fraction did. Group a has only the second kind of session, so it starts with this "gift". That explains almost all of the 50 points.

**The size of the next test.** From 17.2% to 18.2%.

1. 0.1722 x 0.8278 = 0.1426 and 0.1822 x 0.8178 = 0.1490. Together 0.2916.
2. 7.849 x 0.2916 / 0.01^2 = about **22,889** sessions per group.
3. At 4,839 a day per group: 4.7 days. Rounded up to two full weeks.

## 11. Two sessions, followed through the code

| Session | Events | `searches` | `clicks` | Counts in "with a click"? |
|---|---|---|---|---|
| Search, 7 results, click on result 1, four check-ins | 6 | 1 | 1 | Yes |
| Search, look, leave | 1 | 1 | 0 | No. **This kind does not exist in group a** |

## 12. Every table, column and file

**`events`:** uuid, event_time, session_id, test_group, action, seconds_open, page_id, n_results, result_position.

**`sessions`:** session_id, test_group, day, events, searches, clicks, empty_searches, best_position_clicked, session_seconds.

Searches are counted as **different** results pages, because reloading the same page logs it twice.

| Output | What it answers |
|---|---|
| `02_quality_checks.csv` | Is the log itself healthy? |
| `04a_daily.csv` | Both groups, day by day. The gap is there every day, so it is not one bad day |
| `04b_first_click.csv` | Which result people click first |
| `05_test_result.csv` | The exciting result, and the tempting repair |
| `06_trust_checks.csv` | The reasons not to believe it |
| `07_false_alarms.csv` | How often each method cries "winner" when nothing changed |
| `08_next_test.csv` | How long to run the repeat |

## 13. The formulas in stats_tools.py, one by one

**`split_check`**: compares the group sizes with the plan. It uses a chi-square test. A small p-value means that the split is not what you planned.

**`compare_rates`**: the difference between two shares.

- For the p-value it uses a **pooled** rate, because the question is: "If both groups were the same, how surprising is this gap?"
- For the range it uses **each group's own** rate, because now we describe the real gap.

**`ratio_and_variance`**: for a metric such as clicks per search.

```python
ratio = top.sum() / bottom.sum()
leftover = top - ratio * bottom
variance = leftover.var(ddof=1) / (n * bottom.mean() ** 2)
```

For each session, `leftover` is how many clicks it has above or below what its number of searches would suggest. If sessions differ a lot, the leftovers are large, and the result is less certain. Counting each search alone never sees this.

**`sessions_per_group`**: the size of a test. Three things make a test longer: a smaller rise to find, a rate closer to 50%, and a wish to be more certain.

## 14. How to run a test from start to end: a checklist

**Before**

1. Write the hypothesis: "If we do X, then Y goes up, because Z."
2. Choose one main metric and two or three guardrails.
3. Agree on the smallest rise worth having. Ask the product manager.
4. Work out the size and the length. Whole weeks only.
5. Decide what to split: people, sessions or devices. Usually people.
6. Run an A/A test for a day or two: same thing in both groups.

**During**

7. Check the split and the logging on day 1. Do not look at the winner.
8. Stop early only if something is harmed.

**After**

9. Split check, shape check, every day complete.
10. Main metric with its range. Then guardrails.
11. Groups such as phone and desktop: look, but do not hunt. With 20 groups, one will "win" by luck.
12. Decide with the rule from step 3. Write one page. Keep it where others can find it.

## 15. How the numbers were checked

1. The project was run again in an empty folder, with a fresh download and an older version of DuckDB. All output files were identical.
2. Six automatic tests compare the formulas with `scipy`, `statsmodels` and resampling. All pass.
3. The false alarm study is a check on the method itself: a sound method gave 4.0% to 5.0%, close to the 5% it should give.

## 16. More questions people ask

**What is the difference between a false positive and a false negative?**
"False positive: we call a winner and nothing changed. False negative: the change works and we miss it. The 5% line limits the first, power limits the second."

**Why is 5% the usual line?**
"It is a habit, not a law. For a risky change I would use 1%. For a harmless text change, 10% can be fine. What matters is to choose it before the test."

**How do you test many metrics at once?**
"One main metric decides. For the others I use a correction such as Benjamini-Hochberg, or I treat them only as hints."

**Users see version a on the phone and version b on the laptop. What happens?**
"The groups get mixed, and the measured gap becomes smaller than the true one. Split by account and not by device if people log in."

**What is CUPED?**
"A way to make a test more sensitive. You use what each person did **before** the test to remove differences that were there anyway. I did not use it here, because the data has nothing from before the test."

**The product manager wants to stop on day 3, because the result looks great. What do you say?**
"I show the chart with 17% false alarms. If we need the option to stop early, we can plan for it with a sequential method before the start. We cannot decide it now because the number looks nice."
