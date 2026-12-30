# Headline A/B tests: the full project explained

This file explains the whole project from the first question to the last test. The README is the short version. This is the long one.

**How to read it:** part 5 explains the statistics with one small example. Read it slowly, because everything else builds on it. Then open the SQL and Python files beside parts 8 to 10. Parts 15 and 16 are for revision.

## Contents

1. [The project in one minute](#1-the-project-in-one-minute)
2. [What has been run and what has not](#2-what-has-been-run-and-what-has-not)
3. [How the problem was approached](#3-how-the-problem-was-approached)
4. [Words to know](#4-words-to-know)
5. [The statistics, worked out by hand](#5-the-statistics-worked-out-by-hand)
6. [The data](#6-the-data)
7. [Every file in the folder](#7-every-file-in-the-folder)
8. [Steps 1 and 2: load, and choose fair tests](#8-steps-1-and-2-load-and-choose-fair-tests)
9. [Step 3: click rates and ranks](#9-step-3-click-rates-and-ranks)
10. [Step 4: the analysis in Python](#10-step-4-the-analysis-in-python)
11. [Results](#11-results)
12. [The Power BI model, measures and page](#12-the-power-bi-model-measures-and-page)
13. [How the numbers were checked](#13-how-the-numbers-were-checked)
14. [What the editors should do, and the limits](#14-what-the-editors-should-do-and-the-limits)
15. [Questions people ask about this project](#15-questions-people-ask-about-this-project)
16. [Numbers to remember](#16-numbers-to-remember)

---

## 1. The project in one minute

**The question:** A news site tested several headlines for each story, and the editors chose one. Did they choose real winners, or did they often choose luck?

**Why a business cares:** Every company that tests web pages, emails or prices has this problem. Choosing a "winner" that was only lucky wastes money and teaches the wrong lesson.

**The data:** The Upworthy Research Archive, real tests from 2013 to 2015. The project uses 128,217 headline versions in 27,616 tests.

**The answer,** from 8,227 fair tests:

- Headlines matter. In 45.9% of the tests they really differ in clicks.
- Editors chose the headline with the most clicks 74.9% of the time. Guessing blindly would give 25.6%.
- But only 35.6% of the picks were clearly better than the others. For 64.1%, nobody can tell.
- The reason is size. Each headline was shown to about 3,100 people. That is enough to see only very large differences.

**The flow of the whole project:**

```
2 CSV files (small one for the rules, large one for the answer)
   |  sql/01                    load
   |  sql/02                    keep fair tests, click rates, ranks
   v
outputs/03_headline_click_rates.csv
   |  python/01_analyse.py      chi-square, z-test, 95% range, correction
   v
summary + 4 files for Power BI
   v
Power BI page
```

## 2. What has been run and what has not

This matters. Never claim something that has not been done.

| Part | State |
|---|---|
| Both SQL files | Run on PostgreSQL 16, and again from a clean copy with the same results |
| `python/01_analyse.py` | Run, twice, same results |
| Three tests in `tests/` | Run. All pass. Two of them compare the formulas with a well-known library |
| Power BI model (tables, relationships, measures) | Written as text files. Microsoft's own model library reads it without errors |
| Power BI report page | Written as text files. The format matches Microsoft's published rules |
| **Opening the report in Power BI Desktop** | **Not done yet.** The measures have never been calculated by Power BI |
| `powerbi/dashboard_preview.png` | A picture drawn in Python from the same data. It is not a Power BI screenshot |

To finish it, follow `powerbi/OPEN_IN_POWER_BI.md` and compare the page with `powerbi/expected_values.csv`.

## 3. How the problem was approached

1. **Say what a "real winner" is.** A headline whose lead is too big to be explained by luck.
2. **Compare like with like.** If the picture changed together with the headline, nobody knows which one brought the clicks. So only tests where **only the headline** changed are used.
3. **Check that the tests were fair.** People must be split evenly between the headlines. In one period they were not, and those tests are removed.
4. **Set the rules on a small file, then use the large file once.** Otherwise it is easy to change the rules, without noticing, until a nice result appears.
5. **Protect against false alarms.** With thousands of tests, hundreds look "significant" by luck alone. A correction takes care of that.
6. **Give a fair measure to compare with.** "75% correct" means little without knowing that guessing gives 26%.
7. **Explain why so many tests end without a winner.** The answer is their size, and that leads to useful advice.

### Main choices, and what was not done

| Choice | Why | What was not done, and why |
|---|---|---|
| Two-proportion z-test | The result is yes or no (clicked or not), and the groups are large | A t-test is made for averages of measured values |
| Chi-square test for a whole test | It handles two, four or ten headlines at once | Comparing every pair. With 4 headlines that is 6 comparisons, and more false alarms |
| Benjamini-Hochberg correction | It limits the share of false alarms among the results called real | Bonferroni is stricter and would throw away many real differences |
| SQL for loading and filtering | Clear rules, easy to read | pandas alone would also work |
| No judging of headline style | It is a different question | It is a good next project |

## 4. Words to know

| Word | Meaning |
|---|---|
| A/B test | Show different versions to different people at random, and compare |
| Package / version | One headline with one picture |
| Impression | One person was shown the version |
| Click rate | Clicks divided by impressions |
| Statistically significant | Too large to be explained well by luck |
| p-value | If there were no real difference, how often would luck give a gap this large or larger? |
| 95% range (confidence interval) | The true gaps that fit the data |
| False alarm (false positive) | A result that looks real but is luck |
| Multiple testing | Doing many tests, which brings many false alarms |
| Sample ratio mismatch | People were not split as planned. A sign that the test is broken |
| Power | The chance that a test notices a difference that really exists |
| Lift | The rise in clicks in percent. From 1.0% to 1.5% is a lift of 50% |
| Winner's curse | The version in front looks better than it is, because it was also lucky |

## 5. The statistics, worked out by hand

### An example from the data where nobody can tell

Test 43 in the Power BI file. It had four headlines about a teenager who walked 10 miles to a job interview.

| Headline | People | Clicks | Click rate |
|---|---:|---:|---:|
| An Unemployed Teen Walks 10 Miles To A Job Interview, But Gets Hired Before He Gets There (**editors' pick**) | 3,182 | 61 | 1.92% |
| A Teen's 10-Mile Walk To A Job Interview Turns Into A Miracle | 2,954 | 49 | 1.66% |
| A 10-Mile Walk To Interview For A Minimum Wage Job Ends In An Incredible Way | 2,990 | 47 | 1.57% |
| A Determined Teen Walks 10 Miles In The Snow To A job Interview. The Result Is Incredible. | 2,992 | 43 | 1.44% |

The pick has the most clicks. Is it really better? Compare it with the other three added together: 139 clicks from 8,936 people.

**1. The two rates and the gap**

- Pick: 61 / 3,182 = 1.917%
- Others: 139 / 8,936 = 1.556%
- Gap: 0.361 percentage points

**2. How much would luck move this gap?**

If there were no difference, both groups would have the same rate: (61 + 139) / (3,182 + 8,936) = 200 / 12,118 = 1.650%.

The standard error is the usual size of the luck:

```
SE = sqrt( 0.0165 × (1 - 0.0165) × (1/3182 + 1/8936) ) = 0.00263 = 0.263 points
```

**3. The z value**

```
z = gap / SE = 0.361 / 0.263 = 1.37
```

The gap is 1.37 times the usual size of luck. The limit for the 5% level is 1.96. So this is **not enough**. The p-value is about 0.17: with equal headlines, luck alone would give a gap like this in about 17 of 100 tests.

**4. The 95% range**

The gap plus or minus 1.96 standard errors: from **-0.18 to +0.90 points**. Zero is inside. The pick may be better, or it may even be a little worse. **Cannot tell.**

(For the range, the script uses a slightly different standard error, with each group's own rate. That is the normal way to do it.)

### An example with a clear winner

Test 39: "Mark Zuckerberg Wants To Hire You. You Just Have To Learn This One Thing." had 133 clicks from 2,817 people, which is 4.72%. The other three headlines had 143 clicks from 8,260 people, which is 1.73%. The gap is 2.99 points, and the 95% range goes from 2.16 to 3.82. Zero is far away. **Clearly better.**

### Why many tests need a correction

At the 5% level, 1 of 20 tests of equal headlines looks real by luck. With 8,227 tests, that would be up to 411 false alarms.

**Benjamini-Hochberg,** step by step, with five p-values and a 5% level:

| Place k | p-value | Limit = k / 5 × 0.05 | Below the limit? |
|---:|---:|---:|---|
| 1 | 0.001 | 0.01 | yes |
| 2 | 0.012 | 0.02 | yes |
| 3 | 0.028 | 0.03 | yes |
| 4 | 0.045 | 0.04 | no |
| 5 | 0.300 | 0.05 | no |

Sort the p-values. Find the **last** one that is below its limit, here the third. Everything up to there counts as real. The fourth one has p = 0.045, which would pass without a correction, but not here.

**The promise:** of all results called real, only about 5% should be false alarms.

## 6. The data

**Source:** The Upworthy Research Archive, by J. Nathan Matias, Kevin Munger, Marianne Aubin Le Quere and Charles Ebersole. Paper: Nature Scientific Data, 2021, doi.org/10.1038/s41597-021-00934-7. Licence: CC BY 4.0, which allows use with credit.

**The site:** Upworthy was famous for its headlines. For each story it tested several, showed them to visitors at random, and counted the clicks.

**The files** were read from a copy on GitHub held by `am12523` (`headlineiq`). Only the columns that are needed were kept.

| File | Rows | Tests | Used for |
|---|---:|---:|---|
| upworthy_exploratory.csv | 22,666 | 4,873 | Trying things and setting the rules |
| upworthy_confirmatory.csv | 105,551 | 22,743 | The final answer, once |

The archive also has a third file (holdout). It is not used here.

**One row is one version in one test.**

| Column | Meaning |
|---|---|
| part | exploratory or confirmatory. Added for this project |
| clickability_test_id | The test. All versions of a test share it |
| created_at | When the version was made |
| headline | The headline |
| eyecatcher_id | The number of the picture. The picture itself is not available |
| impressions | People who were shown this version |
| clicks | People who clicked |
| first_place | Marked first by the site's own tool. Not used in the analysis |
| winner | Chosen by the editors after the test |

**Things to know before using it:**

- Readers saw the headline and the picture. Other texts in the archive, such as the excerpt, were not shown in the test. The archive's own notes say so. That is why only headline and picture decide whether a test is fair.
- The original file has a column called `significance`. The authors warn that it is **not** a real significance and that nobody remembers how it was made. It is not used.
- One version can have as few as 1 or as many as 36,908 impressions.

## 7. Every file in the folder

| File | What it is |
|---|---|
| `README.md` | Short summary |
| `FULL_PROJECT_EXPLAINED.md` | This file |
| `run_all.py` | Unpacks the data and runs all steps |
| `data/raw/upworthy_files.zip` | Both data files |
| `sql/01_load.sql` | One table for both files |
| `sql/02_choose_fair_tests.sql` | Rules for fair tests, click rates, ranks |
| `python/stats_tools.py` | The formulas, each in its own function |
| `python/01_analyse.py` | Uses them on both files |
| `tests/test_stats_tools.py` | Three tests of the formulas |
| `outputs/02_tests_kept.csv` | How many tests each rule removes |
| `outputs/02_all_tests_split.csv` | How even the split of people was in each test |
| `outputs/03_headline_click_rates.csv` | Every headline in the tests that are left |
| `outputs/04_split_check.csv` | Uneven tests inside and outside the faulty period |
| `outputs/05_summary.csv` | All results, both files side by side |
| `docs/findings_note.md` | Five lines for the editor in chief |
| `powerbi/Headline Tests.pbip` | The file to open in Power BI Desktop |
| `powerbi/data/*.csv` | Four files that the model reads |
| `powerbi/expected_values.csv` | What the measures should show |
| `powerbi/OPEN_IN_POWER_BI.md` | Steps to open and check it |

## 8. Steps 1 and 2: load, and choose fair tests

**File:** `sql/01_load.sql` makes one table, `packages`, and loads both files into it. The column `part` keeps them apart. The names are made simpler: `clickability_test_id` becomes `test_id`, and `eyecatcher_id` becomes `picture_id`.

**File:** `sql/02_choose_fair_tests.sql` first makes a table with one row per test:

```sql
CREATE TABLE tests AS
SELECT  part, test_id, MIN(created_at)::DATE AS test_date, COUNT(*) AS versions,
        SUM(impressions) AS impressions, SUM(clicks) AS clicks,
        COUNT(DISTINCT headline)                 AS different_headlines,
        COUNT(DISTINCT COALESCE(picture_id,''))  AS different_pictures,
        COUNT(*) FILTER (WHERE winner)           AS winners_chosen,
        -- The archive's authors warn that people were not split at random in tests made in this period.
        MIN(created_at) >= '2013-06-25' AND MIN(created_at) < '2014-01-11' AS faulty_period,
        -- Chi-square distance from an equal split of people between versions. Turned into a p-value in Python.
        SUM(impressions * impressions::NUMERIC) * COUNT(*) / SUM(impressions) - SUM(impressions) AS split_chi_square
FROM packages GROUP BY part, test_id;
```

- `COUNT(DISTINCT headline)` compared with `COUNT(*)` shows whether a headline was used twice.
- `COALESCE(picture_id,'')` is needed because `COUNT(DISTINCT ...)` skips empty values. A test with one real picture and one empty value would wrongly count as "one picture".
- `faulty_period` is true for tests made from 25 June 2013 to 10 January 2014.
- `split_chi_square` measures how far the split of people is from an equal split.

**How the split measure works.** With three versions and 3,000 people, 1,000 each are expected. The usual formula is the sum of (actual - expected)² / expected. The query uses a shorter form with the same result:

```
sum of (impressions²) × number of versions / total  -  total
```

`impressions::NUMERIC` avoids an overflow: squares of numbers in the thousands, added up, soon leave the range of a normal whole number.

### The rules

| part | all_tests | not_headline_only | faulty_period | headline_tests_left |
|---|---:|---:|---:|---:|
| exploratory | 4873 | 2731 | 448 | 1694 |
| confirmatory | 22743 | 12388 | 2083 | 8272 |

For the large file:

1. **22,743** tests at the start.
2. **12,388** are not pure headline tests: the picture changed too, a headline appeared twice, or there was only one version. 10,355 are left.
3. **2,083** were made in the faulty period. 8,272 are left.
4. **45** more have a very uneven split (this is done in Python, see the next part). **8,227** are left.

**Is it a problem to lose so many?** No. A smaller number of fair tests is worth more than a large number of mixed ones. 8,227 is still a lot.

### The faulty period

The authors of the archive published a warning in 2024: from 25 June 2013 to 10 January 2014, people were probably not split at random. Their best guess is a mistake in the system that stores copies of pages for heavy traffic. This project did not just copy the dates. It **checked them**:

| part | faulty_period | tests | uneven_pct |
|---|---|---:|---:|
| confirmatory | f | 17836 | 0.5 |
| confirmatory | t | 4905 | 70.1 |
| exploratory | f | 3823 | 0.5 |
| exploratory | t | 1050 | 70.0 |

"Uneven" means that a split like this would happen by luck in fewer than 1 of 1,000 fair tests. Inside the period, about 70% of the tests are uneven. Outside it, 0.5%.

**Why does an uneven split matter?** If one version got many more people, it may have been shown at another time of day or to another kind of visitor. Then the click rates cannot be compared.

## 9. Step 3: click rates and ranks

The last query in `sql/02` writes one row per headline:

```sql
SELECT  p.part, p.test_id, t.test_date, p.headline, p.impressions, p.clicks,
        ROUND(100.0 * p.clicks / p.impressions, 3) AS click_rate_pct,
        RANK() OVER (PARTITION BY p.part, p.test_id ORDER BY p.clicks::NUMERIC / p.impressions DESC) AS rank_in_test,
        p.winner::INT AS editors_pick, t.versions, t.winners_chosen, ROUND(t.split_chi_square, 4) AS split_chi_square
```

- `100.0 * clicks / impressions`: the `.0` matters. `100 * clicks / impressions` with whole numbers would cut off everything after the point.
- `RANK() OVER (PARTITION BY part, test_id ORDER BY rate DESC)` gives 1 to the best headline of each test. Two equal rates both get 1.
- `winner::INT` turns true and false into 1 and 0, so that they can be added up.

The result has 46,995 rows, for both files together.

## 10. Step 4: the analysis in Python

### The formulas: `python/stats_tools.py`

**1. Compare two headlines**

```python
def compare_two(clicks_a, shown_a, clicks_b, shown_b):
    """Two-proportion z-test. Is A's click rate different from B's? Works on single numbers or whole columns."""
    rate_a, rate_b = clicks_a / shown_a, clicks_b / shown_b
    pooled = (clicks_a + clicks_b) / (shown_a + shown_b)                 # the rate if there were no difference
    se_test = np.sqrt(pooled * (1 - pooled) * (1 / shown_a + 1 / shown_b))
    p_value = 2 * stats.norm.sf(np.abs(rate_a - rate_b) / se_test)
    se_range = np.sqrt(rate_a * (1 - rate_a) / shown_a + rate_b * (1 - rate_b) / shown_b)
    diff = rate_a - rate_b
    return pd.DataFrame({"diff": diff, "low": diff - 1.96 * se_range, "high": diff + 1.96 * se_range, "p_value": p_value})
```

This is the calculation from part 5. It works on whole columns at once, so 1,215 picks need one call.

`stats.norm.sf` gives the area to the right of z under the bell curve. It is doubled, because the pick could be better **or** worse.

**2. Do the headlines of a test differ at all?**

```python
def any_difference(clicks, shown):
    """Chi-square test on one whole test: do its headlines differ at all?"""
    if clicks.sum() == 0:
        return 1.0
    return stats.chi2_contingency(np.array([clicks, shown - clicks]), correction=False)[1]
```

The chi-square test builds a table with two rows (clicked, did not click) and one column per headline. It compares the table with the one that would be expected if all headlines were equal. The larger the distance, the smaller the p-value.

**3. The correction for many tests**

```python
def correct_for_many(p_values, level=0.05):
    """Benjamini-Hochberg. Of the results we call real, only about 5% should be false alarms.
    Sort the p-values, compare the k-th smallest with k / n * 5%, and keep everything up to the last one that passes."""
    p = np.asarray(p_values)
    order = np.argsort(p)
    passes = p[order] <= level * np.arange(1, len(p) + 1) / len(p)
    real = np.zeros(len(p), dtype=bool)
    if passes.any():
        real[order[: np.flatnonzero(passes).max() + 1]] = True
    return real
```

The same steps as in the small table in part 5.

**4. The smallest rise that a test can see**

```python
def smallest_visible_lift(rate, shown):
    """The relative rise in clicks that a two-headline comparison can detect 80% of the time."""
    return (1.96 + 0.84) * np.sqrt(2 * rate * (1 - rate) / shown) / rate
```

1.96 belongs to the 5% level, and 0.84 to a power of 80%. In words: a test of this size notices a rise of this size in 8 of 10 cases.

### The order of work: `python/01_analyse.py`

1. **Check the split** in all tests and write the table above.
2. **Remove** the tests that are left with a very uneven split (p below 0.001): 8 in the small file, 45 in the large one.
3. **For each test:** chi-square p-value, then the correction over all tests. The result is `real_difference`, true or false.
4. **For each test with exactly one pick:** compare the pick with all other headlines of the same test added together. Then correct again, over all picks.
5. **Give a verdict:** clearly better, cannot tell, clearly worse.
6. **Compare the pick with the runner-up** as well. That is a much harder test.
7. **Repeat everything for both files** with the same function, so that no rule can differ.
8. **Write four files** for Power BI, from the large file only.

**Why "exactly one pick"?** Most tests have no pick in the archive, and in a few tests two versions are marked. Only a single pick can be judged.

## 11. Results

| result | exploratory | confirmatory |
|---|---:|---:|
| Fair headline tests | 1686.0 | 8227.0 |
| Click rate, all headlines, % | 1.09 | 1.13 |
| Usual number of people per headline | 3135.0 | 3126.0 |
| Tests that look different at 5%, no correction | 918.0 | 4415.0 |
| Tests expected to look different by luck alone | 84.0 | 411.0 |
| Tests with a real difference after correction | 779.0 | 3777.0 |
| Tests with a real difference after correction, % | 46.2 | 45.9 |
| Tests where editors chose one headline | 253.0 | 1215.0 |
| Pick had the highest click rate, % | 76.7 | 74.9 |
| Same, if editors had picked blindly, % | 25.9 | 25.6 |
| Pick had the highest click rate, tests with a real difference, % | 85.8 | 82.9 |
| Pick had the highest click rate, other tests, % | 70.1 | 69.4 |
| Pick clearly better than the other headlines, % | 38.7 | 35.6 |
| Cannot tell, % | 61.3 | 64.1 |
| Pick clearly worse than the other headlines, % | 0.0 | 0.3 |
| Pick clearly better than the runner-up, % | 1.2 | 3.8 |
| Smallest rise in clicks a test this size can see, % | 67.0 | 66.0 |
| Uneven tests removed outside the faulty period | 8.0 | 45.0 |

### Reading the table

**The two files agree.** 46.2% and 45.9%, 76.7% and 74.9%, 38.7% and 35.6%. The rules were not made to fit one file.

**Headlines matter.** 4,415 tests look different without a correction. At most about 411 of them could be luck. After the correction 3,777 are left, which is 45.9%.

**The editors have a good eye for the numbers.** 74.9% of the picks had the most clicks. A blind guess gives 25.6%, because a test has about four headlines. In tests with a real difference they were right 82.9% of the time, in the others 69.4%.

**But most picks were not proven.** Only 35.6% were clearly better than the other headlines together. Against the runner-up alone, it was only 3.8%. The best and the second best are usually close.

**They almost never chose badly.** 0.3% of the picks were clearly worse. That is 4 of 1,215.

**The tests were small.** With 3,126 people per headline and a click rate of 1.13%, only a rise of about 66% is seen reliably. Such a rise is rare.

### How many people would be needed?

```
people per headline = (1.96 + 0.84)² × 2 × rate × (1 - rate) / (rate × lift)²
```

For a rate of 1.13% and a lift of 30%, the result is about 15,000 people per headline, almost five times more than Upworthy used.

**Why so many?** Clicks are rare. Of 3,126 people, only about 35 click. With 35 clicks, 6 more or less is normal luck.

## 12. The Power BI model, measures and page

> Reminder: this part has been written and checked as files. It has not been opened in Power BI Desktop yet.

### Tables and relationships

```
dim_date 1 ---- * dim_test 1 ---- * fact_headline
                     1 ---- * fact_pick
```

| Table | One row is | Rows |
|---|---|---:|
| dim_date | one day, 2013 to 2015 | 1,095 |
| dim_test | one fair test, with its p-value and result | 8,227 |
| fact_headline | one headline | 38,800 |
| fact_pick | one test with a single pick | 1,215 |

`dim_test` lies between the date table and the facts. This shape is called a **snowflake**. A year chosen on the page first filters the tests, and the tests then filter the headlines and the picks.

### Every measure

```dax
Tests = COUNTROWS(dim_test)
```
```dax
Tests with a real difference = CALCULATE([Tests], dim_test[result] = "Real difference")
```
```dax
Real difference % = DIVIDE([Tests with a real difference], [Tests])
```
Expected: 8,227, then 3,777, then 45.9%.

```dax
Different before correction = CALCULATE([Tests], dim_test[p_value] < 0.05)
```
Expected: 4,415. Put next to the 3,777, it shows what the correction removes.

```dax
People shown = SUM(fact_headline[impressions])
```
```dax
Headline clicks = SUM(fact_headline[clicks])
```
```dax
Click rate = DIVIDE([Headline clicks], [People shown])
```
Total clicks divided by total people. Averaging the single click rates would be wrong, because a headline with 500 people would count as much as one with 10,000. Expected: 1.13%.

```dax
Picks = COUNTROWS(fact_pick)
```
```dax
Pick was the top headline % = DIVIDE(SUM(fact_pick[was_top]), [Picks])
```
`was_top` is 1 or 0, so the sum counts the picks in first place. Expected: 74.9%.

```dax
Blind guess % = AVERAGEX(fact_pick, DIVIDE(1, RELATED(dim_test[versions])))
```
`AVERAGEX` goes through the picks. `RELATED` fetches the number of versions from `dim_test`. With four headlines, a blind guess is right 1 time in 4. The measure averages this over all tests. Expected: 25.6%.

```dax
Share of picks % = DIVIDE([Picks], CALCULATE([Picks], ALLSELECTED(fact_pick[verdict])))
```
`ALLSELECTED` gives the total over all three verdicts, so the bars add up to 100%.

```dax
Clearly better % = DIVIDE(CALCULATE([Picks], fact_pick[verdict] = "1. Clearly better"), [Picks])
```
Expected: 35.6%.

**The p-values and verdicts are made in Python, not in DAX.** DAX has no good tools for the chi-square test or the correction. A report should show results, and the statistics should be done where they can be tested.

### The page

| Part | What it shows |
|---|---|
| Year list | Filters everything |
| Five cards | Fair tests, real difference, tests with a pick, pick had most clicks, pick clearly better |
| Columns | The three verdicts |
| Pairs of bars | Editors against a blind guess, for tests with and without a real difference |
| Columns | Share with a real difference by number of headlines, 2 to 6 |
| Table | Every pick with both click rates, the gap and the 95% range |

The third chart shows 16% for tests with two headlines and 52% for six. More headlines give more chances that at least one is different.

If a year is chosen, the counts follow. The verdicts do not change, because the correction was made once over all years.

## 13. How the numbers were checked

1. **Against a library:** the z-test, the 95% range and the correction give the same results as `statsmodels`.
2. **Against pretend data:** 2,000 pretend tests with two **equal** headlines were made. About 5% look real without a correction. With it, at most 2 are left. So the method does not invent winners.
3. **Two files:** rules from the small one, answer from the large one, and both agree.
4. **The faulty period** was checked with a separate calculation, not only taken from the authors.
5. **Rerun from zero** gave the same output files.
6. **Expected values:** 12 values for Power BI were worked out in Python.

## 14. What the editors should do, and the limits

**What to do**

1. **Test fewer headlines on more people.** Two headlines with 6,000 people each say more than four with 3,000.
2. **Decide before the test** how large a rise matters, and work out how many people are needed.
3. **Look at the range, not only at the leader.** If zero is inside, choose by taste, and do not learn a "rule" from it.
4. **Check the split first.** If it is uneven, throw the test away.

**Limits**

- **The editors saw the clicks before they chose.** A leader was often also lucky, so the measured gaps are too large on average (winner's curse). Only a new test of the pick would show the true gap.
- **Picks are known for only 15% of the tests** (1,215 of 8,227). The archive does not say why. The picks that are known may not be typical.
- **"Cannot tell" does not mean "equal".** It means that the test was too small to say.
- **Clicks are not everything.** A headline can bring clicks and disappoint the reader.
- **One site, 2013 to 2015.** Readers have changed since then.

**What could come next:** check whether questions, numbers or long headlines win more often. Use the small file to look for ideas and the large file once to test them.

## 15. Questions people ask about this project

**What was the hardest part?** Deciding which tests are fair. More than half of the tests were removed, and each rule needs a reason.

**Explain a p-value to someone without statistics.** "If the two headlines were equally good, how often would luck give a gap at least this big?" It is **not** the chance that the headlines are equal.

**What does "95% confident" mean?** The method gives a range that holds the true value in about 95 of 100 studies.

**Why is a z-test allowed here?** Each group has thousands of people and usually dozens of clicks. The rule of thumb is at least about 10 clicks and 10 non-clicks in each group. About 7% of the headlines have fewer than 10 clicks. For those an exact test would be better.

**Why not compare the pick only with the runner-up?** Both are shown. Against the runner-up only 3.8% are clear. It is a hard comparison, because the runner-up is chosen after the test as the best of the rest.

**What is the difference between Bonferroni and Benjamini-Hochberg?** Bonferroni tries to avoid even one false alarm, so it is very strict. Benjamini-Hochberg accepts that about 5% of the finds are false and keeps many more real ones.

**What is a Type I and a Type II error?** Type I: calling a difference real when it is luck. Type II: missing a real one. Small tests make many Type II errors.

**Can you stop a test as soon as it is significant?** No. If you look every hour, luck gets many chances. Decide the size before, or use a method made for repeated looks.

**Why were two files used?** To avoid fooling oneself. Rules that are tuned on the same data that gives the answer always look good.

**Why is 45.9% so high?** The site wrote very different headlines on purpose, often four or more per story. It is enough that one of them stands out.

**How would this help a shop or a bank?** The same steps work for emails, buttons or prices: check the split, compare the rates, show the range, correct when there are many tests, and work out the size before starting.

**How would you test the pick again?** Show it with one other headline to new visitors, with a size worked out before, and look only at the end.

## 16. Numbers to remember

| Number | What it is |
|---:|---|
| 128,217 / 27,616 | headline versions / tests in both files |
| 8,227 | fair headline tests in the large file |
| 70% against 0.5% | uneven tests inside / outside the faulty period |
| 1.13% | average click rate |
| 3,126 | usual number of people per headline |
| 4,415 to 3,777 | tests with a difference, before / after the correction |
| 45.9% | tests with a real difference |
| 74.9% against 25.6% | editors / blind guess |
| 35.6% / 64.1% / 0.3% | clearly better / cannot tell / clearly worse |
| 3.8% | clearly better than the runner-up |
| 66% | smallest rise that these tests can see |
| about 15,000 | people per headline needed to see a rise of 30% |
