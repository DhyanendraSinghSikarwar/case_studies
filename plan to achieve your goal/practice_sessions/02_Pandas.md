# Pandas sessions

From basic to advanced. Your books are the [Python and pandas book](../../Interview_DA/Book03_Python_Pandas) and [Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md). On LeetCode choose Pandas, and on StrataScratch choose Python (Pandas) in the language list.

[How to use these sessions, and the order to follow](README.md)

| Session | Topic | Length | When |
| --- | --- | --- | --- |
| [1](#pandas-session-1-load-look-and-select) | Load, look and select | 60 min | Must do before you apply |
| [2](#pandas-session-2-new-columns-without-loops) | New columns without loops | 60 min | Must do before you apply |
| [3](#pandas-session-3-cleaning-types-blanks-text-and-repeats) | Cleaning: types, blanks, text and repeats | 75 min | Must do before you apply |
| [4](#pandas-session-4-groupby) | Groupby | 60 min | Must do before you apply |
| [5](#pandas-session-5-merge) | Merge | 75 min | Must do before you apply |
| [6](#pandas-session-6-ranking-and-top-n-per-group) | Ranking and top N per group | 60 min | Must do before you apply |
| [7](#pandas-session-7-reshape-pivot-melt-and-crosstab) | Reshape: pivot, melt and crosstab | 60 min | Must do before you apply |
| [8](#pandas-session-8-dates-and-rolling-windows) | Dates and rolling windows | 75 min | Must do before you apply |
| [9](#pandas-session-9-shift-streaks-and-visits) | Shift, streaks and visits | 60 min | Must do before you apply |
| [10](#pandas-session-10-business-reports-from-several-tables) | Business reports from several tables | 60 min | Must do before you apply |
| [11](#pandas-session-11-an-unseen-file-on-the-clock) | An unseen file, on the clock | 60 min | Must do before you apply |
| [12](#pandas-session-12-harder-tables-and-large-files) | Harder tables and large files | 60 min | For the long-term plan |

## Pandas session 1: Load, look and select

**Length:** 60 min · **When:** must do before you apply

**Topics:** loc and iloc; filters with several conditions; info and dtypes; the copy warning.

**1. Your book first**

- **[Python and pandas book, Part 4](../../Interview_DA/Book03_Python_Pandas/Book03_Part04.md), questions 10, 1, 3, 7, 17**
  - Q10: How do you quickly see column names, data types and non-null counts of a …
  - Q1: What is the difference between loc and iloc in pandas
  - Q3: Write code to filter employees with salary above 50,000 who are also in the …
  - Q7: What is the difference between using 'and' and '&' when filtering a DataFrame
  - Q17: What does SettingWithCopyWarning mean

**2. Then on the sites**

1. **Pandas puzzles, 4 to 13:** [100 pandas puzzles](https://github.com/ajcr/100-pandas-puzzles/blob/master/100-pandas-puzzles.ipynb)
2. **StrataScratch 9845:** [April Admin Employees](https://platform.stratascratch.com/coding/9845-find-the-number-of-employees-working-in-the-admin-department) · easy · filter by team and month · Company: Microsoft and others (StrataScratch's label)

**If time is left**

- **LeetCode 2891:** [Method Chaining](https://leetcode.com/problems/method-chaining/) · easy · heavy animals, heaviest first, names only · [answer 15](../interview_practice/03_Pandas.md#method-chaining)

## Pandas session 2: New columns without loops

**Length:** 60 min · **When:** must do before you apply

**Topics:** where, select and map; why apply by row is slow; ordered rules.

**1. Your book first**

- **[Python and pandas book, Part 4](../../Interview_DA/Book03_Python_Pandas/Book03_Part04.md), questions 20, 30**
  - Q20: How do you create a new column using a condition, for example 'High' if salary …
  - Q30: How do you update the values of selected rows, for example give a 10% raise to …
- **[Python and pandas book, Part 5](../../Interview_DA/Book03_Python_Pandas/Book03_Part05.md), questions 21, 40**
  - Q21: Why is apply
  - Q40: Write code to assign a grade
- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), question 8**
  - Q8: This iterrows/apply

**2. Then on the sites**

1. **PracHub:** [Add a column from ordered rules](https://prachub.com/coding-questions/add-a-conditional-column-in-python) · medium · label each row high, medium, new or low. The first matching rule wins · Reported: [Google, data scientist, technical screen](https://prachub.com/coding-questions/add-a-conditional-column-in-python) · [answer 52](../interview_practice/03_Pandas.md#add-a-conditional-column-in-python)
2. **LeetCode 1873:** [Calculate Special Bonus](https://leetcode.com/problems/calculate-special-bonus/) · easy · full salary as bonus for some rows, 0 for the rest · [answer 20](../interview_practice/03_Pandas.md#calculate-special-bonus)
3. **StrataScratch 2101:** [Maximum of Two Numbers](https://platform.stratascratch.com/coding/2101-maximum-of-two-numbers) · medium · the larger of every pair of numbers · Company: Deloitte (StrataScratch's label)

**If time is left**

- **Pandas puzzles, 19, 20 and 23:** [100 pandas puzzles](https://github.com/ajcr/100-pandas-puzzles/blob/master/100-pandas-puzzles.ipynb)

## Pandas session 3: Cleaning: types, blanks, text and repeats

**Length:** 75 min · **When:** must do before you apply

**Topics:** Numbers stored as text; missing values by group; duplicates; outliers; splitting text.

**1. Your book first**

- **[Python and pandas book, Part 6](../../Interview_DA/Book03_Python_Pandas/Book03_Part06.md), questions 11, 8, 9, 13**
  - Q11: A column holding numbers is stored as text because of values like 'N/A' or '12,500
  - Q8: How do you fill missing values within each group, for example filling a missing …
  - Q9: How does drop_duplicates
  - Q13: How do you detect outliers in a salary column using the IQR method in pandas
- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), question 18**
  - Q18: Clean a messy CSV

**2. Then on the sites**

1. **PracHub:** [Clean a number column that holds text](https://prachub.com/interview-questions/diagnose-nonnumeric-impression-counts-in-pandas) · medium · find what stops a column from being numeric, then compute a click rate safely · Reported: [Kikoff, data scientist, technical screen, December 2026](https://prachub.com/interview-questions/diagnose-nonnumeric-impression-counts-in-pandas) · [answer 54](../interview_practice/03_Pandas.md#diagnose-nonnumeric-impression-counts-in-pandas)
2. **LeetCode 1517:** [Find Users With Valid E-Mails](https://leetcode.com/problems/find-users-with-valid-e-mails/) · easy · keep rows whose email follows a rule · [answer 22](../interview_practice/03_Pandas.md#find-users-with-valid-e-mails)
3. **Pandas puzzles, 38 to 43:** [100 pandas puzzles](https://github.com/ajcr/100-pandas-puzzles/blob/master/100-pandas-puzzles.ipynb)

**One from SQL, again in pandas:** [Delete Duplicate Emails](https://leetcode.com/problems/delete-duplicate-emails/), with [the pandas answer](../interview_practice/03_Pandas.md#delete-duplicate-emails). Interviewers do ask for the same task in both.

**If time is left**

- **StrataScratch 2169:** [Contact Information Completeness](https://platform.stratascratch.com/coding/2169-contact-information-completeness) · easy · share with a blank phone number · Company: Salesforce and others (StrataScratch's label)

## Pandas session 4: Groupby

**Length:** 60 min · **When:** must do before you apply

**Topics:** agg, transform and apply; size against count; share of a group; named results.

**1. Your book first**

- **[Python and pandas book, Part 5](../../Interview_DA/Book03_Python_Pandas/Book03_Part05.md), questions 4, 5, 6, 28**
  - Q4: What is the difference between size
  - Q5: Write code to group by department and compute headcount, average salary and …
  - Q6: What is the difference between agg
  - Q28: Write code to show each employee's salary as a percentage of their department's …
- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), question 14**
  - Q14: Use groupby transform vs agg vs apply

**2. Then on the sites**

1. **StrataScratch 9917:** [Average Salaries](https://platform.stratascratch.com/coding/9917-average-salaries) · easy · group average beside each row · Company: Glassdoor and others (StrataScratch's label)
2. **StrataScratch 2024:** [Unique Users Per Client Per Month](https://platform.stratascratch.com/coding/2024-unique-users-per-client-per-month) · easy · distinct users by two keys · Company: Apple and others (StrataScratch's label)
3. **LeetCode 1693:** [Daily Leads and Partners](https://leetcode.com/problems/daily-leads-and-partners/) · easy · unique counts of two columns per group · [answer 37](../interview_practice/03_Pandas.md#daily-leads-and-partners)

**One from SQL, again in pandas:** [Group Sold Products By The Date](https://leetcode.com/problems/group-sold-products-by-the-date/), with [the pandas answer](../interview_practice/03_Pandas.md#group-sold-products-by-the-date). Interviewers do ask for the same task in both.

**If time is left**

- **Pandas puzzles, 27 and 28:** [100 pandas puzzles](https://github.com/ajcr/100-pandas-puzzles/blob/master/100-pandas-puzzles.ipynb)

## Pandas session 5: Merge

**Length:** 75 min · **When:** must do before you apply

**Topics:** Join types; rows with no match; row count goes up; keys that don't match; comparing two lists.

**1. Your book first**

- **[Python and pandas book, Part 5](../../Interview_DA/Book03_Python_Pandas/Book03_Part05.md), questions 10, 12, 13, 48**
  - Q10: What join types does pd
  - Q12: After a merge, your row count increased unexpectedly
  - Q13: How do you find the rows in one DataFrame that have no match in another
  - Q48: How would you reconcile two employee lists
- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), question 9**
  - Q9: Merge a 1M-row orders table with a customers table and the row count …

**2. Then on the sites**

1. **LeetCode 607:** [Sales Person](https://leetcode.com/problems/sales-person/) · easy · people with no order for one company · Reported: [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (bought A but not B) · [answer 41](../interview_practice/03_Pandas.md#sales-person)
2. **StrataScratch 10077:** [Income By Title and Gender](https://platform.stratascratch.com/coding/10077-income-by-title-and-gender) · medium · adding bonuses before the join, so nothing counts twice · Company: LinkedIn (StrataScratch's label)
3. **StrataScratch 10078:** [Matching Similar Hosts and Guests](https://platform.stratascratch.com/coding/10078-find-matching-hosts-and-guests-in-a-way-that-they-are-both-of-the-same-gender-and-nationality) · medium · matching on two columns, without repeats · Company: Airbnb (StrataScratch's label)

**One from SQL, again in pandas:** [Customers Who Never Order](https://leetcode.com/problems/customers-who-never-order/), with [the pandas answer](../interview_practice/03_Pandas.md#customers-who-never-order). Interviewers do ask for the same task in both.

**If time is left**

- **StrataScratch 9905:** [Highest Target Under Manager](https://platform.stratascratch.com/coding/9905-highest-target-under-manager) · medium · best result in one manager's team · Company: Salesforce (StrataScratch's label)

## Pandas session 6: Ranking and top N per group

**Length:** 60 min · **When:** must do before you apply

**Topics:** rank, nlargest and head by group; ties; latest record per person.

**1. Your book first**

- **[Python and pandas book, Part 5](../../Interview_DA/Book03_Python_Pandas/Book03_Part05.md), questions 8, 25, 26, 27**
  - Q8: Write code to find the top 3 highest-paid employees in each department
  - Q25: Write code to rank employees by salary within each department
  - Q26: Write code to find the second-highest salary in each department
  - Q27: How do you get the latest record per employee using groupby when an employee …

**2. Then on the sites**

1. **Aced:** [Top 3 drivers per city per month](https://www.aced.io/experiences/uber-senior-data-scientist-interview-a7f982) · medium · rank drivers inside each city and month, and keep three · Reported: [Uber India, senior data scientist](https://www.aced.io/experiences/uber-senior-data-scientist-interview-a7f982) · [answer 50](../interview_practice/03_Pandas.md#uber-senior-data-scientist-interview-a7f982)
2. **StrataScratch 10048:** [Top Businesses With Most Reviews](https://platform.stratascratch.com/coding/10048-top-businesses-with-most-reviews) · medium · top five with ties · Company: Yelp (StrataScratch's label)

**One from SQL, again in pandas:** [Department Highest Salary](https://leetcode.com/problems/department-highest-salary/), with [the pandas answer](../interview_practice/03_Pandas.md#department-highest-salary). Interviewers do ask for the same task in both.

**If time is left**

- **LeetCode 586:** [Customer Placing the Largest Number of Orders](https://leetcode.com/problems/customer-placing-the-largest-number-of-orders/) · easy · who ordered most often? · [answer 34](../interview_practice/03_Pandas.md#customer-placing-the-largest-number-of-orders)

## Pandas session 7: Reshape: pivot, melt and crosstab

**Length:** 60 min · **When:** must do before you apply

**Topics:** Long to wide and back; pivot_table options; two-way tables; cohort table.

**1. Your book first**

- **[Python and pandas book, Part 5](../../Interview_DA/Book03_Python_Pandas/Book03_Part05.md), questions 18, 38, 51**
  - Q18: What is the difference between pivot
  - Q38: What does melt
  - Q51: What is pd.crosstab
- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), question 24**
  - Q24: Reshape data

**2. Then on the sites**

1. **LeetCode 2889:** [Reshape Data: Pivot](https://leetcode.com/problems/reshape-data-pivot/) · easy · turn long data into one column per city · [answer 13](../interview_practice/03_Pandas.md#reshape-data-pivot)
2. **LeetCode 2890:** [Reshape Data: Melt](https://leetcode.com/problems/reshape-data-melt/) · easy · turn one column per quarter into rows · [answer 14](../interview_practice/03_Pandas.md#reshape-data-melt)
3. **StrataScratch 9881:** [Titanic Survivors and Non-Survivors](https://platform.stratascratch.com/coding/9881-make-a-report-showing-the-number-of-survivors-and-non-survivors-by-passenger-class) · medium · a two-way count table · Company: Google (StrataScratch's label)
4. **PracHub:** [Aggregate, pivot and label](https://prachub.com/interview-questions/use-pandas-to-aggregate-pivot-and-label) · medium · A revenue pivot by member and channel, then a flag per user · Company: [CVS Health, data scientist, technical screen](https://prachub.com/interview-questions/use-pandas-to-aggregate-pivot-and-label) · [answer 53](../interview_practice/03_Pandas.md#use-pandas-to-aggregate-pivot-and-label)

**If time is left**

- **LeetCode 1795:** [Rearrange Products Table](https://leetcode.com/problems/rearrange-products-table/) · easy · one column per store becomes one row per store · [answer 25](../interview_practice/03_Pandas.md#rearrange-products-table)

## Pandas session 8: Dates and rolling windows

**Length:** 75 min · **When:** must do before you apply

**Topics:** Parsing dates; resample against groupby; missing days; rolling averages.

**1. Your book first**

- **[Python and pandas book, Part 7](../../Interview_DA/Book03_Python_Pandas/Book03_Part07.md), questions 4, 2, 7, 8, 15**
  - Q4: What does errors="coerce" do in pd
  - Q2: Write code to calculate month-over-month percentage growth in sales
  - Q7: How do you calculate a 7-day rolling average of daily orders in pandas
  - Q8: What is the difference between resample and groupby in pandas for time-based …
  - Q15: How do you find missing dates in a daily series and fill them in with zero

**2. Then on the sites**

1. **PracHub:** [Rolling revenue average, one column per product](https://prachub.com/interview-questions/compute-3-day-rolling-revenue-averages-with-pandas) · medium · average of the current and two earlier rows per product, then a wide table · Reported: [Amazon, data scientist, onsite](https://prachub.com/interview-questions/compute-3-day-rolling-revenue-averages-with-pandas) · [answer 57](../interview_practice/03_Pandas.md#compute-3-day-rolling-revenue-averages-with-pandas)
2. **Pandas puzzles, 33 to 36:** [100 pandas puzzles](https://github.com/ajcr/100-pandas-puzzles/blob/master/100-pandas-puzzles.ipynb)
3. **StrataScratch 10322:** [Finding User Purchases](https://platform.stratascratch.com/coding/10322-finding-user-purchases) · medium · a second purchase within days · Company: Amazon (StrataScratch's label)

**One from SQL, again in pandas:** [Restaurant Growth](https://leetcode.com/problems/restaurant-growth/), with [the pandas answer](../interview_practice/03_Pandas.md#restaurant-growth). Interviewers do ask for the same task in both.

## Pandas session 9: Shift, streaks and visits

**Length:** 60 min · **When:** must do before you apply

**Topics:** Previous row by group; time between events; splitting clicks into visits; daily active users.

**1. Your book first**

- **[Python and pandas book, Part 7](../../Interview_DA/Book03_Python_Pandas/Book03_Part07.md), questions 12, 13**
  - Q12: Write code to find employees who were absent 3 or more working days in a row
  - Q13: What is the shift function in pandas
- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), questions 23, 27**
  - Q23: Use pandas window-style operations per group
  - Q27: Sessionize a clickstream

**2. Then on the sites**

1. **PracHub:** [Split clicks into sessions](https://prachub.com/interview-questions/transform-clickstream-with-pandas-sessionization) · medium · A pause of more than 30 minutes starts a new session. Return counts and lengths per user · Reported: [OneMain Financial, data scientist, technical screen](https://prachub.com/interview-questions/transform-clickstream-with-pandas-sessionization); [Snapchat](https://prachub.com/interview-questions/compute-ctr-and-metrics-with-pandas) (Snapchat asks sessions too) · [answer 59](../interview_practice/03_Pandas.md#transform-clickstream-with-pandas-sessionization)
2. **PracHub:** [Daily active users, moving average and weekly retention](https://prachub.com/interview-questions/manipulate-time-series-with-pandas-groupby) · medium · daily users with missing days filled, a 7-day average, and the share who return next week · Reported: [Amazon, software engineer, technical screen](https://prachub.com/interview-questions/manipulate-time-series-with-pandas-groupby) · [answer 58](../interview_practice/03_Pandas.md#manipulate-time-series-with-pandas-groupby)

**One from SQL, again in pandas:** [Consecutive Numbers](https://leetcode.com/problems/consecutive-numbers/), with [the pandas answer](../interview_practice/03_Pandas.md#consecutive-numbers). Interviewers do ask for the same task in both.

**If time is left**

- **Pandas puzzles, 22 and 29:** [100 pandas puzzles](https://github.com/ajcr/100-pandas-puzzles/blob/master/100-pandas-puzzles.ipynb)

## Pandas session 10: Business reports from several tables

**Length:** 60 min · **When:** must do before you apply

**Topics:** Clean, merge, group and present in one go; click rates; spend that dropped.

**1. Your book first**

- **[Python and pandas book, Part 9](../../Interview_DA/Book03_Python_Pandas/Book03_Part09.md), questions 6, 13, 20**
  - Q6: Write code to merge an employee table with a department table and then check …
  - Q13: A sales DataFrame has order_date, region and revenue
  - Q20: Write code to compare the average salary, age and tenure of employees who left …

**2. Then on the sites**

1. **Greenroom:** [Customers whose spend dropped](https://usegreenroom.app/blog/fractal-analytics-interview-questions) · medium · compare each customer's last three months with the three months before, and flag a fall · Reported: [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions) · [answer 56](../interview_practice/03_Pandas.md#fractal-analytics-interview-questions)
2. **PracHub:** [Clean, split, merge and aggregate trips](https://prachub.com/interview-questions/clean-split-merge-and-aggregate-with-pandas) · medium · drop bad rows, split a route into two columns, and summarise per driver with the average of the last three trips · Reported: [Uber, data scientist, technical screen](https://prachub.com/interview-questions/clean-split-merge-and-aggregate-with-pandas) · [answer 51](../interview_practice/03_Pandas.md#clean-split-merge-and-aggregate-with-pandas)
3. **PracHub:** [Country-level spend report](https://prachub.com/interview-questions/create-country-level-spend-report-using-pandas) · easy · total and average spend per country, biggest first · Reported: [Amazon, data scientist, technical screen](https://prachub.com/interview-questions/create-country-level-spend-report-using-pandas) · [answer 49](../interview_practice/03_Pandas.md#create-country-level-spend-report-using-pandas)

**If time is left**

- **PracHub:** [Click rate without accidental clicks](https://prachub.com/interview-questions/compute-ctr-and-metrics-with-pandas) · hard · daily click rate per banner. Drop clicks with a very short stay, and clicks followed by 'back' within two seconds · Reported: [Snapchat, data scientist, onsite](https://prachub.com/interview-questions/compute-ctr-and-metrics-with-pandas) · [answer 61](../interview_practice/03_Pandas.md#compute-ctr-and-metrics-with-pandas)

## Pandas session 11: An unseen file, on the clock

**Length:** 60 min · **When:** must do before you apply

**Topics:** First five steps; what to plot; finding where a number fell; telling it in plain words.

**1. Your book first**

- **[Python and pandas book, Part 9](../../Interview_DA/Book03_Python_Pandas/Book03_Part09.md), questions 1, 4, 10**
  - Q1: You are given a CSV file you have never seen
  - Q4: Revenue fell compared with last month
  - Q10: After you finish an EDA in an interview, how do you present your findings in …

**2. Then on the sites**

1. **StrataScratch data project:** [Insights from Failed Orders](https://platform.stratascratch.com/data-projects/insights-failed-orders) · 45 minutes on the clock: load, clean, group, three findings. A free login gives you the data

**If time is left**

- **PracHub:** [Monthly net revenue against target](https://prachub.com/interview-questions/merge-csvs-and-build-revenue-pivot-with-pandas) · medium · net revenue per month and channel after refunds, and the gap to a target · Reported: [Capital One, analyst, online assessment](https://prachub.com/interview-questions/merge-csvs-and-build-revenue-pivot-with-pandas) · [answer 55](../interview_practice/03_Pandas.md#merge-csvs-and-build-revenue-pivot-with-pandas)

## Pandas session 12: Harder tables and large files

**Length:** 60 min · **When:** for the long-term plan

**Topics:** Joining on the nearest earlier time; features without future data; files bigger than memory; several index levels.

**1. Your book first**

- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), questions 11, 30, 35**
  - Q11: Create 7-day and 30-day rolling mean/count features per customer from an event …
  - Q30: Join an events table to the most recent price/feature snapshot at or before …
  - Q35: Load a 5 GB CSV on an 8 GB laptop
- **[Python and pandas book, Part 5](../../Interview_DA/Book03_Python_Pandas/Book03_Part05.md), question 81**
  - Q81: What is merge_asof

**2. Then on the sites**

1. **PracHub:** [Purchases inside subscription periods](https://prachub.com/interview-questions/transform-event-logs-with-subscription-windows-in-pandas) · hard · merge overlapping subscriptions, then split purchases into inside and outside a period · Reported: [Amazon, data scientist, onsite](https://prachub.com/interview-questions/transform-event-logs-with-subscription-windows-in-pandas) · [answer 62](../interview_practice/03_Pandas.md#transform-event-logs-with-subscription-windows-in-pandas)
2. **PracHub:** [First order, top categories and 2-day active users](https://prachub.com/interview-questions/transform-retail-data-with-pandas-groupby-merge-concat) · hard · three tasks on the same tables: days from signup to first order, top two categories per user, and users active in a 2-day window counted once · Reported: [Amazon, data scientist, technical screen](https://prachub.com/interview-questions/transform-retail-data-with-pandas-groupby-merge-concat) · [answer 60](../interview_practice/03_Pandas.md#transform-retail-data-with-pandas-groupby-merge-concat)

**If time is left**

- **Pandas puzzles, 32 and 44 to 50:** [100 pandas puzzles](https://github.com/ajcr/100-pandas-puzzles/blob/master/100-pandas-puzzles.ipynb)
