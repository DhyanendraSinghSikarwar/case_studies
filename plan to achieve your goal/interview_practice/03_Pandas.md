# Pandas questions

62 questions: 39 easy, 20 medium, 3 hard. 22 are marked **Must do**, so start with those.

Ordered easy, medium, hard inside each topic.

**How to use this file**

1. If the warm-up feels easy, do its two must-do questions and move on.
2. After each step, print the number of rows and look at a few of them.
3. For the reported questions at the end, copy the small table from the answer into a notebook and work there.
4. Tick it in the [tracker](tracker.html).

**About the answers:** each was run on a small table with pandas 3. All of them assume `import pandas as pd` and `import numpy as np`. On LeetCode, choose Pandas as the language and keep the function line that the page gives you. If a page doesn't offer Pandas, solve it in a notebook.

**Reported** means a candidate report or a question site says the company asked it, with the source linked. 19 questions have that. The other 43 are ones I added to cover the topic. Reports are not confirmed by the companies.

## Topics

| Topic | Questions | Must do | Levels |
| --- | --- | --- | --- |
| [Warm-up: the 15 basic moves](#warm-up-the-15-basic-moves) | 15 | 2 | 15 easy |
| [Filtering and text columns](#filtering-and-text-columns) | 8 | 0 | 8 easy |
| [Ranking, duplicates and reshaping](#ranking-duplicates-and-reshaping) | 6 | 4 | 2 easy, 4 medium |
| [Groupby and merge](#groupby-and-merge) | 16 | 5 | 12 easy, 4 medium |
| [Time series, shift and rolling](#time-series-shift-and-rolling) | 3 | 2 | 1 easy, 2 medium |
| [Questions reported from real interviews](#questions-reported-from-real-interviews) | 14 | 9 | 1 easy, 10 medium, 3 hard |

## Warm-up: the 15 basic moves

LeetCode's Introduction to Pandas plan. One short sitting is enough. Skip it if these feel easy.

Learn it first in [the pandas book, Part 4](../../Interview_DA/Book03_Python_Pandas/Book03_Part04.md).

<a id="create-a-dataframe-from-list"></a>

### 1. [Create a DataFrame from List](https://leetcode.com/problems/create-a-dataframe-from-list/)

Easy · All companies · LeetCode

Turn a list of rows into a table.

<details><summary>Hint</summary>

Pass the column names.

</details>

<details><summary>Answer</summary>

```python
def createDataframe(student_data):
    return pd.DataFrame(student_data, columns=["student_id", "age"])
```

</details>

<a id="get-the-size-of-a-dataframe"></a>

### 2. [Get the Size of a DataFrame](https://leetcode.com/problems/get-the-size-of-a-dataframe/)

Easy · All companies · LeetCode

Return the number of rows and columns.

<details><summary>Hint</summary>

shape holds both.

</details>

<details><summary>Answer</summary>

```python
def getDataframeSize(players):
    return list(players.shape)
```

</details>

<a id="display-the-first-three-rows"></a>

### 3. [Display the First Three Rows](https://leetcode.com/problems/display-the-first-three-rows/)

Easy · All companies · LeetCode

Show the first three rows.

<details><summary>Hint</summary>

head(3).

</details>

<details><summary>Answer</summary>

```python
def selectFirstRows(employees):
    return employees.head(3)
```

</details>

<a id="select-data"></a>

### 4. [Select Data](https://leetcode.com/problems/select-data/)

Easy · All companies · LeetCode

Name and age of one student.

<details><summary>Hint</summary>

loc takes a row condition and a column list.

</details>

<details><summary>Answer</summary>

```python
def selectData(students):
    return students.loc[students["student_id"] == 101, ["name", "age"]]
```

</details>

<a id="create-a-new-column"></a>

### 5. [Create a New Column](https://leetcode.com/problems/create-a-new-column/)

Easy · All companies · LeetCode

Add a bonus of twice the salary.

<details><summary>Hint</summary>

Assign to a new column name.

</details>

<details><summary>Answer</summary>

```python
def createBonusColumn(employees):
    employees["bonus"] = employees["salary"] * 2
    return employees
```

</details>

<a id="drop-duplicate-rows"></a>

### 6. [Drop Duplicate Rows](https://leetcode.com/problems/drop-duplicate-rows/)

Easy · All companies · LeetCode

Keep the first row for each email.

<details><summary>Hint</summary>

drop_duplicates with subset.

</details>

<details><summary>Answer</summary>

```python
def dropDuplicateEmails(customers):
    return customers.drop_duplicates(subset="email", keep="first")
```

</details>

<a id="drop-missing-data"></a>

### 7. [Drop Missing Data](https://leetcode.com/problems/drop-missing-data/)

Easy · All companies · LeetCode

Remove rows without a name.

<details><summary>Hint</summary>

dropna with subset.

</details>

<details><summary>Answer</summary>

```python
def dropMissingData(students):
    return students.dropna(subset=["name"])
```

</details>

<a id="modify-columns"></a>

### 8. [Modify Columns](https://leetcode.com/problems/modify-columns/)

Easy · All companies · LeetCode

Double every salary.

<details><summary>Hint</summary>

Overwrite the column.

</details>

<details><summary>Answer</summary>

```python
def modifySalaryColumn(employees):
    employees["salary"] = employees["salary"] * 2
    return employees
```

</details>

<a id="rename-columns"></a>

### 9. [Rename Columns](https://leetcode.com/problems/rename-columns/)

Easy · All companies · LeetCode

Give columns new names.

<details><summary>Hint</summary>

rename with a dictionary.

</details>

<details><summary>Answer</summary>

```python
def renameColumns(students):
    return students.rename(columns={"id": "student_id", "first": "first_name",
                                    "last": "last_name", "age": "age_in_years"})
```

</details>

<a id="change-data-type"></a>

### 10. [Change Data Type](https://leetcode.com/problems/change-data-type/)

Easy · All companies · LeetCode

Turn decimal grades into whole numbers.

<details><summary>Hint</summary>

astype.

</details>

<details><summary>Answer</summary>

```python
def changeDatatype(students):
    return students.astype({"grade": int})
```

</details>

<a id="fill-missing-data"></a>

### 11. [Fill Missing Data](https://leetcode.com/problems/fill-missing-data/)

Easy · All companies · LeetCode

Replace missing quantities with 0.

<details><summary>Hint</summary>

fillna on that one column.

</details>

<details><summary>Answer</summary>

```python
def fillMissingValues(products):
    products["quantity"] = products["quantity"].fillna(0)
    return products
```

</details>

<a id="reshape-data-concatenate"></a>

### 12. [Reshape Data: Concatenate](https://leetcode.com/problems/reshape-data-concatenate/)

Easy · All companies · LeetCode

Stack two tables.

<details><summary>Hint</summary>

concat puts rows under each other.

</details>

<details><summary>Answer</summary>

```python
def concatenateTables(df1, df2):
    return pd.concat([df1, df2], ignore_index=True)
```

</details>

<a id="reshape-data-pivot"></a>

### 13. [Reshape Data: Pivot](https://leetcode.com/problems/reshape-data-pivot/)

Easy · **Must do** · All companies · LeetCode

Turn long data into one column per city.

<details><summary>Hint</summary>

pivot needs an index, columns and values.

</details>

<details><summary>Answer</summary>

```python
def pivotTable(weather):
    return weather.pivot(index="month", columns="city", values="temperature")
```

</details>

<a id="reshape-data-melt"></a>

### 14. [Reshape Data: Melt](https://leetcode.com/problems/reshape-data-melt/)

Easy · **Must do** · All companies · LeetCode

Turn one column per quarter into rows.

<details><summary>Hint</summary>

melt is the reverse of pivot.

</details>

<details><summary>Answer</summary>

```python
def meltTable(report):
    return report.melt(id_vars="product", var_name="quarter", value_name="sales")
```

</details>

<a id="method-chaining"></a>

### 15. [Method Chaining](https://leetcode.com/problems/method-chaining/)

Easy · All companies · LeetCode

Heavy animals, heaviest first, names only.

<details><summary>Hint</summary>

Filter, sort and select in one chain.

</details>

<details><summary>Answer</summary>

```python
def findHeavyAnimals(animals):
    heavy = animals[animals["weight"] > 100]
    return heavy.sort_values("weight", ascending=False)[["name"]]
```

</details>

## Filtering and text columns

Boolean masks and the .str tools. Put each condition in its own brackets.

Learn it first in [the pandas book, Part 4](../../Interview_DA/Book03_Python_Pandas/Book03_Part04.md).

<a id="big-countries"></a>

### 16. [Big Countries](https://leetcode.com/problems/big-countries/)

Easy · All companies · LeetCode

Countries that are large by area or by population.

<details><summary>Hint</summary>

Use | for or, with brackets around each condition.

</details>

<details><summary>Answer</summary>

```python
def big_countries(world):
    big = (world["area"] >= 3000000) | (world["population"] >= 25000000)
    return world.loc[big, ["name", "population", "area"]]
```

</details>

<a id="recyclable-and-low-fat-products"></a>

### 17. [Recyclable and Low Fat Products](https://leetcode.com/problems/recyclable-and-low-fat-products/)

Easy · All companies · LeetCode

Products that pass two checks.

<details><summary>Hint</summary>

Use & for and.

</details>

<details><summary>Answer</summary>

```python
def find_products(products):
    good = (products["low_fats"] == "Y") & (products["recyclable"] == "Y")
    return products.loc[good, ["product_id"]]
```

</details>

<a id="article-views-i"></a>

### 18. [Article Views I](https://leetcode.com/problems/article-views-i/)

Easy · All companies · LeetCode

Authors who viewed their own article.

<details><summary>Hint</summary>

Filter, drop repeats, sort, rename.

</details>

<details><summary>Answer</summary>

```python
def article_views(views):
    own = views[views["author_id"] == views["viewer_id"]]
    return (own[["author_id"]].drop_duplicates()
            .rename(columns={"author_id": "id"}).sort_values("id"))
```

</details>

<a id="invalid-tweets"></a>

### 19. [Invalid Tweets](https://leetcode.com/problems/invalid-tweets/)

Easy · All companies · LeetCode

Tweets longer than 15 characters.

<details><summary>Hint</summary>

.str.len() gives the length of every text.

</details>

<details><summary>Answer</summary>

```python
def invalid_tweets(tweets):
    return tweets.loc[tweets["content"].str.len() > 15, ["tweet_id"]]
```

</details>

<a id="calculate-special-bonus"></a>

### 20. [Calculate Special Bonus](https://leetcode.com/problems/calculate-special-bonus/)

Easy · All companies · LeetCode

Full salary as bonus for some rows, 0 for the rest.

<details><summary>Hint</summary>

where keeps the value if the condition holds, otherwise uses the second argument.

</details>

<details><summary>Answer</summary>

```python
def calculate_special_bonus(employees):
    gets_it = (employees["employee_id"] % 2 == 1) & ~employees["name"].str.startswith("M")
    employees["bonus"] = employees["salary"].where(gets_it, 0)
    return employees[["employee_id", "bonus"]].sort_values("employee_id")
```

</details>

<a id="fix-names-in-a-table"></a>

### 21. [Fix Names in a Table](https://leetcode.com/problems/fix-names-in-a-table/)

Easy · All companies · LeetCode

First letter capital, the rest small.

<details><summary>Hint</summary>

.str.capitalize() does exactly this.

</details>

<details><summary>Answer</summary>

```python
def fix_names(users):
    users["name"] = users["name"].str.capitalize()
    return users.sort_values("user_id")
```

</details>

<a id="find-users-with-valid-e-mails"></a>

### 22. [Find Users With Valid E-Mails](https://leetcode.com/problems/find-users-with-valid-e-mails/)

Easy · All companies · LeetCode

Keep rows whose email follows a rule.

<details><summary>Hint</summary>

A pattern with fullmatch, so nothing extra is allowed. Escape the dot.

</details>

<details><summary>Answer</summary>

```python
def valid_emails(users):
    rule = r"[A-Za-z][A-Za-z0-9_.-]*@leetcode\.com"
    return users[users["mail"].str.fullmatch(rule)]
```

</details>

<a id="patients-with-a-condition"></a>

### 23. [Patients With a Condition](https://leetcode.com/problems/patients-with-a-condition/)

Easy · All companies · LeetCode

Find a code at the start of any word.

<details><summary>Hint</summary>

Match the start of the text or a space before the code, so SADIAB100 does not count.

</details>

<details><summary>Answer</summary>

```python
def find_patients(patients):
    has_code = patients["conditions"].str.contains(r"(?:^| )DIAB1")
    return patients[has_code]
```

</details>

## Ranking, duplicates and reshaping

rank(method='dense') is the DENSE_RANK of pandas.

Learn it first in [the pandas book, Part 5](../../Interview_DA/Book03_Python_Pandas/Book03_Part05.md).

<a id="delete-duplicate-emails"></a>

### 24. [Delete Duplicate Emails](https://leetcode.com/problems/delete-duplicate-emails/)

Easy · **Must do** · All companies · LeetCode

Remove repeats in place, keeping the smallest id.

Reported: [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions) (deduplication); [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (duplicate data).

<details><summary>Hint</summary>

Sort by id first so 'first' means smallest.

</details>

<details><summary>Answer</summary>

```python
def delete_duplicate_emails(person):
    person.sort_values("id", inplace=True)
    person.drop_duplicates(subset="email", keep="first", inplace=True)
```

</details>

<a id="rearrange-products-table"></a>

### 25. [Rearrange Products Table](https://leetcode.com/problems/rearrange-products-table/)

Easy · All companies · LeetCode

One column per store becomes one row per store.

<details><summary>Hint</summary>

melt, then drop the empty prices.

</details>

<details><summary>Answer</summary>

```python
def rearrange_products_table(products):
    return products.melt(id_vars="product_id", var_name="store",
                         value_name="price").dropna(subset=["price"])
```

</details>

<a id="second-highest-salary"></a>

### 26. [Second Highest Salary](https://leetcode.com/problems/second-highest-salary/)

Medium · **Must do** · All companies · LeetCode

Second highest value, or empty when there is none.

Reported: [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions).

<details><summary>Hint</summary>

Drop repeats, take the two largest, and check that there really are two.

</details>

<details><summary>Answer</summary>

```python
def second_highest_salary(employee):
    top = employee["salary"].drop_duplicates().nlargest(2)
    value = top.iloc[1] if len(top) == 2 else None
    return pd.DataFrame({"SecondHighestSalary": [value]})
```

</details>

<a id="nth-highest-salary"></a>

### 27. [Nth Highest Salary](https://leetcode.com/problems/nth-highest-salary/)

Medium · **Must do** · All companies · LeetCode

The same for any N.

Reported: [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions).

<details><summary>Hint</summary>

Watch for N being larger than the number of values, or below 1.

</details>

<details><summary>Answer</summary>

```python
def nth_highest_salary(employee, N):
    values = employee["salary"].drop_duplicates().sort_values(ascending=False)
    value = values.iloc[N - 1] if 1 <= N <= len(values) else None
    return pd.DataFrame({f"getNthHighestSalary({N})": [value]})
```

</details>

<a id="department-highest-salary"></a>

### 28. [Department Highest Salary](https://leetcode.com/problems/department-highest-salary/)

Medium · **Must do** · All companies · LeetCode

Best paid people per department, with ties.

<details><summary>Hint</summary>

transform('max') puts the group maximum on every row, ready to compare.

</details>

<details><summary>Answer</summary>

```python
def department_highest_salary(employee, department):
    best = employee.groupby("departmentId")["salary"].transform("max")
    top = employee[employee["salary"] == best]
    out = top.merge(department, left_on="departmentId", right_on="id",
                    suffixes=("_e", "_d"))
    return out[["name_d", "name_e", "salary"]].set_axis(
        ["Department", "Employee", "Salary"], axis=1)
```

</details>

<a id="rank-scores"></a>

### 29. [Rank Scores](https://leetcode.com/problems/rank-scores/)

Medium · All companies · LeetCode

Rank with ties and no gaps.

<details><summary>Hint</summary>

method='dense'.

</details>

<details><summary>Answer</summary>

```python
def order_scores(scores):
    scores["rank"] = scores["score"].rank(method="dense", ascending=False).astype(int)
    return scores[["score", "rank"]].sort_values("score", ascending=False)
```

</details>

## Groupby and merge

The heart of every pandas round. After each merge, check that the number of rows is what you expect.

Learn it first in [the pandas book, Part 5](../../Interview_DA/Book03_Python_Pandas/Book03_Part05.md).

<a id="customers-who-never-order"></a>

### 30. [Customers Who Never Order](https://leetcode.com/problems/customers-who-never-order/)

Easy · **Must do** · All companies · LeetCode

Customers with no match in another table.

Reported: [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions) (customers who did not buy).

<details><summary>Hint</summary>

~ with isin means 'not in'.

</details>

<details><summary>Answer</summary>

```python
def find_customers(customers, orders):
    none = ~customers["id"].isin(orders["customerId"])
    return customers.loc[none, ["name"]].rename(columns={"name": "Customers"})
```

</details>

<a id="game-play-analysis-i"></a>

### 31. [Game Play Analysis I](https://leetcode.com/problems/game-play-analysis-i/)

Easy · All companies · LeetCode

First login date of each player.

<details><summary>Hint</summary>

groupby and min.

</details>

<details><summary>Answer</summary>

```python
def game_analysis(activity):
    return (activity.groupby("player_id", as_index=False)["event_date"].min()
            .rename(columns={"event_date": "first_login"}))
```

</details>

<a id="number-of-unique-subjects-taught-by-each-teacher"></a>

### 32. [Number of Unique Subjects Taught by Each Teacher](https://leetcode.com/problems/number-of-unique-subjects-taught-by-each-teacher/)

Easy · All companies · LeetCode

Count different values per group.

<details><summary>Hint</summary>

nunique.

</details>

<details><summary>Answer</summary>

```python
def count_unique_subjects(teacher):
    return (teacher.groupby("teacher_id")["subject_id"].nunique()
            .reset_index(name="cnt"))
```

</details>

<a id="classes-with-at-least-5-students"></a>

### 33. [Classes With at Least 5 Students](https://leetcode.com/problems/classes-with-at-least-5-students/)

Easy · All companies · LeetCode

Groups with five or more rows.

<details><summary>Hint</summary>

size, then filter. This is HAVING in pandas.

</details>

<details><summary>Answer</summary>

```python
def find_classes(courses):
    size = courses.groupby("class").size().reset_index(name="n")
    return size.loc[size["n"] >= 5, ["class"]]
```

</details>

<a id="customer-placing-the-largest-number-of-orders"></a>

### 34. [Customer Placing the Largest Number of Orders](https://leetcode.com/problems/customer-placing-the-largest-number-of-orders/)

Easy · All companies · LeetCode

Who ordered most often?

<details><summary>Hint</summary>

mode gives the most frequent value.

</details>

<details><summary>Answer</summary>

```python
def largest_orders(orders):
    return orders["customer_number"].mode().to_frame("customer_number")
```

</details>

<a id="find-total-time-spent-by-each-employee"></a>

### 35. [Find Total Time Spent by Each Employee](https://leetcode.com/problems/find-total-time-spent-by-each-employee/)

Easy · All companies · LeetCode

Total minutes per person and day.

<details><summary>Hint</summary>

Compute the row value first, then group.

</details>

<details><summary>Answer</summary>

```python
def total_time(employees):
    employees["total_time"] = employees["out_time"] - employees["in_time"]
    out = employees.groupby(["event_day", "emp_id"], as_index=False)["total_time"].sum()
    return out.rename(columns={"event_day": "day"})
```

</details>

<a id="group-sold-products-by-the-date"></a>

### 36. [Group Sold Products By The Date](https://leetcode.com/problems/group-sold-products-by-the-date/)

Easy · **Must do** · All companies · LeetCode

Per day, how many products and which ones, as text.

<details><summary>Hint</summary>

Named aggregation: new_name=(column, function).

</details>

<details><summary>Answer</summary>

```python
def categorize_products(activities):
    return activities.groupby("sell_date", as_index=False).agg(
        num_sold=("product", "nunique"),
        products=("product", lambda p: ",".join(sorted(p.unique()))))
```

</details>

<a id="daily-leads-and-partners"></a>

### 37. [Daily Leads and Partners](https://leetcode.com/problems/daily-leads-and-partners/)

Easy · All companies · LeetCode

Unique counts of two columns per group.

<details><summary>Hint</summary>

Two named aggregations in one agg.

</details>

<details><summary>Answer</summary>

```python
def daily_leads_and_partners(daily_sales):
    return daily_sales.groupby(["date_id", "make_name"], as_index=False).agg(
        unique_leads=("lead_id", "nunique"),
        unique_partners=("partner_id", "nunique"))
```

</details>

<a id="actors-and-directors-who-cooperated-at-least-three-times"></a>

### 38. [Actors and Directors Who Cooperated At Least Three Times](https://leetcode.com/problems/actors-and-directors-who-cooperated-at-least-three-times/)

Easy · All companies · LeetCode

Pairs that appear at least three times.

<details><summary>Hint</summary>

Group by both columns.

</details>

<details><summary>Answer</summary>

```python
def actors_and_directors(actor_director):
    size = actor_director.groupby(["actor_id", "director_id"]).size().reset_index(name="n")
    return size.loc[size["n"] >= 3, ["actor_id", "director_id"]]
```

</details>

<a id="replace-employee-id-with-the-unique-identifier"></a>

### 39. [Replace Employee ID With The Unique Identifier](https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/)

Easy · All companies · LeetCode

Add an id from another table, keep people without one.

<details><summary>Hint</summary>

A left merge.

</details>

<details><summary>Answer</summary>

```python
def replace_employee_id(employees, employee_uni):
    return employees.merge(employee_uni, on="id", how="left")[["unique_id", "name"]]
```

</details>

<a id="students-and-examinations"></a>

### 40. [Students and Examinations](https://leetcode.com/problems/students-and-examinations/)

Easy · All companies · LeetCode

Every student with every subject and an exam count.

<details><summary>Hint</summary>

merge(how='cross') builds all pairs. Then a left merge with the counts.

</details>

<details><summary>Answer</summary>

```python
def students_and_examinations(students, subjects, examinations):
    counts = (examinations.groupby(["student_id", "subject_name"]).size()
              .reset_index(name="attended_exams"))
    out = students.merge(subjects, how="cross").merge(
        counts, on=["student_id", "subject_name"], how="left")
    out["attended_exams"] = out["attended_exams"].fillna(0).astype(int)
    return out.sort_values(["student_id", "subject_name"])
```

</details>

<a id="sales-person"></a>

### 41. [Sales Person](https://leetcode.com/problems/sales-person/)

Easy · All companies · LeetCode

People with no order for one company.

Reported: [Tiger Analytics](https://usegreenroom.app/blog/tiger-analytics-interview-questions) (bought A but not B).

<details><summary>Hint</summary>

Collect the ids to exclude, then use ~isin.

</details>

<details><summary>Answer</summary>

```python
def sales_person(sales_person, company, orders):
    red = company.loc[company["name"] == "RED", "com_id"]
    sold_to_red = orders.loc[orders["com_id"].isin(red), "sales_id"]
    return sales_person.loc[~sales_person["sales_id"].isin(sold_to_red), ["name"]]
```

</details>

<a id="managers-with-at-least-5-direct-reports"></a>

### 42. [Managers with at Least 5 Direct Reports](https://leetcode.com/problems/managers-with-at-least-5-direct-reports/)

Medium · **Must do** · All companies · LeetCode

Managers with five or more reports.

<details><summary>Hint</summary>

value_counts on managerId, then isin.

</details>

<details><summary>Answer</summary>

```python
def find_managers(employee):
    reports = employee["managerId"].value_counts()
    big = reports[reports >= 5].index
    return employee.loc[employee["id"].isin(big), ["name"]]
```

</details>

<a id="count-salary-categories"></a>

### 43. [Count Salary Categories](https://leetcode.com/problems/count-salary-categories/)

Medium · All companies · LeetCode

Count rows in bands, showing empty bands as 0.

<details><summary>Hint</summary>

Add up True values per band and build the table by hand.

</details>

<details><summary>Answer</summary>

```python
def count_salary_categories(accounts):
    income = accounts["income"]
    return pd.DataFrame({
        "category": ["Low Salary", "Average Salary", "High Salary"],
        "accounts_count": [(income < 20000).sum(),
                           income.between(20000, 50000).sum(),
                           (income > 50000).sum()]})
```

</details>

<a id="confirmation-rate"></a>

### 44. [Confirmation Rate](https://leetcode.com/problems/confirmation-rate/)

Medium · **Must do** · Product companies and startups · LeetCode

Share of confirmed messages per user, 0 for none.

<details><summary>Hint</summary>

The mean of a True/False column is a rate.

</details>

<details><summary>Answer</summary>

```python
def confirmation_rate(signups, confirmations):
    ok = confirmations["action"].eq("confirmed").groupby(confirmations["user_id"]).mean()
    out = signups[["user_id"]].copy()
    out["confirmation_rate"] = out["user_id"].map(ok).fillna(0).round(2)
    return out
```

</details>

<a id="monthly-transactions-i"></a>

### 45. [Monthly Transactions I](https://leetcode.com/problems/monthly-transactions-i/)

Medium · **Must do** · All companies · LeetCode

Counts and totals per month and country, all and approved.

<details><summary>Hint</summary>

Make helper columns for 'approved' first. Then every output is a plain sum or count.

</details>

<details><summary>Answer</summary>

```python
def monthly_transactions(transactions):
    t = transactions.assign(
        month=pd.to_datetime(transactions["trans_date"]).dt.strftime("%Y-%m"),
        ok=transactions["state"].eq("approved").astype(int))
    t["ok_amount"] = t["amount"] * t["ok"]
    return t.groupby(["month", "country"], as_index=False, dropna=False).agg(
        trans_count=("id", "count"), approved_count=("ok", "sum"),
        trans_total_amount=("amount", "sum"), approved_total_amount=("ok_amount", "sum"))
```

</details>

## Time series, shift and rolling

shift is LAG, rolling is the window frame. Always sort before you use them.

Learn it first in [the pandas book, Part 7](../../Interview_DA/Book03_Python_Pandas/Book03_Part07.md).

<a id="rising-temperature"></a>

### 46. [Rising Temperature](https://leetcode.com/problems/rising-temperature/)

Easy · All companies · LeetCode

Days warmer than the day before.

<details><summary>Hint</summary>

diff compares with the row before. Check that the gap is exactly one day.

</details>

<details><summary>Answer</summary>

```python
def rising_temperature(weather):
    w = weather.sort_values("recordDate")
    next_day = w["recordDate"].diff() == pd.Timedelta(days=1)
    return w.loc[next_day & (w["temperature"].diff() > 0), ["id"]]
```

</details>

<a id="consecutive-numbers"></a>

### 47. [Consecutive Numbers](https://leetcode.com/problems/consecutive-numbers/)

Medium · **Must do** · All companies · LeetCode

Values that appear three times in a row.

<details><summary>Hint</summary>

Compare with shift(1) and shift(2).

</details>

<details><summary>Answer</summary>

```python
def consecutive_numbers(logs):
    n = logs.sort_values("id")["num"]
    same = (n == n.shift(1)) & (n == n.shift(2))
    return n[same].drop_duplicates().to_frame("ConsecutiveNums")
```

</details>

<a id="restaurant-growth"></a>

### 48. [Restaurant Growth](https://leetcode.com/problems/restaurant-growth/)

Medium · **Must do** · Product companies and startups · LeetCode

7-day moving total and average.

<details><summary>Hint</summary>

Sum per day, then rolling(7), then drop the incomplete start.

</details>

<details><summary>Answer</summary>

```python
def restaurant_growth(customer):
    daily = customer.groupby("visited_on")["amount"].sum().sort_index()
    total = daily.rolling(7).sum().dropna()
    return pd.DataFrame({"visited_on": total.index, "amount": total.values,
                         "average_amount": (total.values / 7).round(2)})
```

</details>

## Questions reported from real interviews

These came up in data science interviews. The pages describe the task but give no data file, so a small table to practise on is included here. Work in a notebook.

Learn it first in [the pandas book, Part 9](../../Interview_DA/Book03_Python_Pandas/Book03_Part09.md).

<a id="create-country-level-spend-report-using-pandas"></a>

### 49. [Country-level spend report](https://prachub.com/interview-questions/create-country-level-spend-report-using-pandas)

Easy · **Must do** · All companies · PracHub

Total and average spend per country, biggest first.

Reported: [Amazon, data scientist, technical screen](https://prachub.com/interview-questions/create-country-level-spend-report-using-pandas).

<details><summary>Hint</summary>

Inner merge, then named aggregation.

</details>

<details><summary>Answer</summary>

Practice table:

```python
users = pd.DataFrame({"user_id": [1, 2, 3], "country": ["IN", "US", "IN"]})
transactions = pd.DataFrame({"user_id": [1, 2, 3], "amount": [60, 50, 30]})
```

```python
def country_report(users, transactions):
    both = transactions.merge(users, on="user_id", how="inner", validate="many_to_one")
    return (both.groupby("country", as_index=False)
            .agg(total_amount=("amount", "sum"), average_amount=("amount", "mean"))
            .sort_values("total_amount", ascending=False, ignore_index=True))
```

</details>

<a id="uber-senior-data-scientist-interview-a7f982"></a>

### 50. [Top 3 drivers per city per month](https://www.aced.io/experiences/uber-senior-data-scientist-interview-a7f982)

Medium · **Must do** · All companies · Aced

Rank drivers inside each city and month, and keep three.

Reported: [Uber India, senior data scientist](https://www.aced.io/experiences/uber-senior-data-scientist-interview-a7f982).

<details><summary>Hint</summary>

Sum first, then rank inside the group. Say how you treat ties.

</details>

<details><summary>Answer</summary>

Practice table:

```python
trips = pd.DataFrame({
    "city": ["Hyd", "Hyd", "Hyd", "Hyd", "Hyd"],
    "driver_id": [1, 2, 3, 1, 1],
    "ts": pd.to_datetime(["2026-01-03", "2026-01-04", "2026-01-05", "2026-01-09", "2026-02-01"]),
    "fare": [100, 90, 300, 50, 80]})
```

```python
def top_drivers(trips, k=3):
    trips = trips.assign(month=trips["ts"].dt.to_period("M").astype(str))
    total = trips.groupby(["city", "month", "driver_id"], as_index=False)["fare"].sum()
    total["place"] = (total.groupby(["city", "month"])["fare"]
                      .rank(method="dense", ascending=False).astype(int))
    return (total[total["place"] <= k]
            .sort_values(["city", "month", "place"], ignore_index=True))
```

</details>

<a id="clean-split-merge-and-aggregate-with-pandas"></a>

### 51. [Clean, split, merge and aggregate trips](https://prachub.com/interview-questions/clean-split-merge-and-aggregate-with-pandas)

Medium · **Must do** · All companies · PracHub

Drop bad rows, split a route into two columns, and summarise per driver with the average of the last three trips.

Reported: [Uber, data scientist, technical screen](https://prachub.com/interview-questions/clean-split-merge-and-aggregate-with-pandas).

<details><summary>Hint</summary>

Clean before you merge. For 'last three', sort by time and use tail(3) per driver.

</details>

<details><summary>Answer</summary>

Practice table:

```python
drivers = pd.DataFrame({"driver_id": [1, 2], "name": ["Asha", "Ravi"]})
trips = pd.DataFrame({
    "trip_id": [1, 2, 3, 4, 5, 6, 7], "driver_id": [1, 1, 1, 1, 2, 2, 2],
    "ts_utc": pd.date_range("2026-01-01", periods=7, freq="h"),
    "route": ["A|B", "B|C", "C|A", "A|B", "X|Y", None, "bad"],
    "fare_usd": [10, 20, 30, 40, 50, 60, 70]})
```

```python
def driver_summary(drivers, trips):
    t = trips.dropna(subset=["fare_usd", "route"])
    t = t[t["route"].str.contains("|", regex=False)].sort_values("ts_utc").copy()
    t[["origin", "destination"]] = t["route"].str.split("|", n=1, expand=True)
    out = t.groupby("driver_id").agg(trips_count=("trip_id", "count"),
                                     avg_fare_usd=("fare_usd", "mean"))
    out["last_3_trips_avg"] = (t.groupby("driver_id").tail(3)
                               .groupby("driver_id")["fare_usd"].mean())
    out = drivers.merge(out.round(2).reset_index(), on="driver_id")
    return out.sort_values(["avg_fare_usd", "trips_count", "name"],
                           ascending=[False, False, True], ignore_index=True)
```

</details>

<a id="add-a-conditional-column-in-python"></a>

### 52. [Add a column from ordered rules](https://prachub.com/coding-questions/add-a-conditional-column-in-python)

Medium · **Must do** · All companies · PracHub

Label each row high, medium, new or low. The first matching rule wins.

Reported: [Google, data scientist, technical screen](https://prachub.com/coding-questions/add-a-conditional-column-in-python).

<details><summary>Hint</summary>

np.select takes the rules in order. A missing rating compares as False, which is what you want.

</details>

<details><summary>Answer</summary>

Practice table:

```python
orders = pd.DataFrame({
    "returns": [3, 0, 0, 0, 0], "last_review_rating": [5, np.nan, 4, np.nan, 1.5],
    "amount": [10, 250, 20, 250, 5], "country": ["IN", "US", "IN", "IN", "US"],
    "signup_date": pd.to_datetime(["2024-01-01", "2024-01-01", "2025-08-20", "2024-01-01", "2025-08-20"])})
```

```python
def add_risk_tier(df, today="2025-09-01"):
    today = pd.Timestamp(today)
    rules = [
        (df["returns"] >= 2) | (df["last_review_rating"] <= 2.0),
        (df["amount"] >= 200) & df["country"].isin(["US", "CA"]),
        df["signup_date"].between(today - pd.Timedelta(days=30), today, inclusive="left"),
    ]
    return df.assign(risk_tier=np.select(rules, ["high", "medium", "new"], default="low"))
```

</details>

<a id="use-pandas-to-aggregate-pivot-and-label"></a>

### 53. [Aggregate, pivot and label](https://prachub.com/interview-questions/use-pandas-to-aggregate-pivot-and-label)

Medium · All companies · PracHub

A revenue pivot by member and channel, then a flag per user.

Reported: [CVS Health, data scientist, technical screen](https://prachub.com/interview-questions/use-pandas-to-aggregate-pivot-and-label).

<details><summary>Hint</summary>

pivot_table with fill_value and reindex gives a full grid even when a cell has no rows.

</details>

<details><summary>Answer</summary>

Practice table:

```python
users = pd.DataFrame({"user_id": [1, 2, 3], "is_member": [True, False, True]})
orders = pd.DataFrame({
    "user_id": [1, 2, 3, 3, 2], "channel": ["Email", "Email", "SMS", "SMS", "SMS"],
    "status": ["delivered", "delivered", "delivered", "delivered", "cancelled"],
    "amount": [20, 3, 5, 7, 99]})
```

```python
def revenue_pivot(users, orders):
    done = orders[orders["status"] == "delivered"].merge(users, on="user_id")
    pivot = done.pivot_table(index="is_member", columns="channel", values="amount",
                             aggfunc="sum", fill_value=0)
    return pivot.reindex(index=[True, False], columns=["SMS", "Email"], fill_value=0)


def high_value_flag(users, orders):
    done = orders[orders["status"] == "delivered"]
    spend = done.groupby("user_id")["amount"].sum()
    sms = done[done["channel"] == "SMS"].groupby("user_id").size()
    out = users.copy()
    out["high_value_flag"] = np.where(
        (out["user_id"].map(spend).fillna(0) >= 15)
        | (out["user_id"].map(sms).fillna(0) >= 2), 1, 0)
    return out
```

</details>

<a id="diagnose-nonnumeric-impression-counts-in-pandas"></a>

### 54. [Clean a number column that holds text](https://prachub.com/interview-questions/diagnose-nonnumeric-impression-counts-in-pandas)

Medium · **Must do** · All companies · PracHub

Find what stops a column from being numeric, then compute a click rate safely.

Reported: [Kikoff, data scientist, technical screen, December 2026](https://prachub.com/interview-questions/diagnose-nonnumeric-impression-counts-in-pandas).

<details><summary>Hint</summary>

Look at the bad values before you change them. Turning every failure into 0 would hide lost data. Compute the rate from the totals.

</details>

<details><summary>Answer</summary>

Practice table:

```python
ads = pd.DataFrame({"impressions": ["100", "1,000", " 100 ", "n/a"], "clicks": [10, 30, 20, 5]})
```

```python
def bad_values(col):
    as_number = pd.to_numeric(col, errors="coerce")
    return col[as_number.isna() & col.notna()].value_counts()


def overall_ctr(df):
    text = df["impressions"].astype("string").str.strip().str.replace(",", "", regex=False)
    shown = pd.to_numeric(text, errors="coerce")
    usable = shown.notna() & (shown > 0)
    return df.loc[usable, "clicks"].sum() / shown[usable].sum(), int((~usable).sum())
```

</details>

<a id="merge-csvs-and-build-revenue-pivot-with-pandas"></a>

### 55. [Monthly net revenue against target](https://prachub.com/interview-questions/merge-csvs-and-build-revenue-pivot-with-pandas)

Medium · All companies · PracHub

Net revenue per month and channel after refunds, and the gap to a target.

Reported: [Capital One, analyst, online assessment](https://prachub.com/interview-questions/merge-csvs-and-build-revenue-pivot-with-pandas).

<details><summary>Hint</summary>

One refund table row per order first, otherwise the merge repeats orders.

</details>

<details><summary>Answer</summary>

Practice table:

```python
customers = pd.DataFrame({"customer_id": [1, 2], "channel": ["ads", "organic"]})
orders = pd.DataFrame({"order_id": [1, 2], "customer_id": [1, 2],
                       "order_date": pd.to_datetime(["2025-06-05", "2025-07-09"]),
                       "total_amount": [100, 40]})
refunds = pd.DataFrame({"order_id": [1, 1], "refund_amount": [10, 20]})
targets = pd.DataFrame({"month": ["2025-06"], "channel": ["ads"], "revenue_target": [50]})
```

```python
def revenue_gap(customers, orders, refunds, targets):
    back = refunds.groupby("order_id")["refund_amount"].sum()
    o = orders.merge(customers[["customer_id", "channel"]], on="customer_id")
    o["net"] = o["total_amount"] - o["order_id"].map(back).fillna(0)
    o["month"] = o["order_date"].dt.strftime("%Y-%m")
    net = o.groupby(["month", "channel"], as_index=False)["net"].sum()
    net = net.merge(targets, on=["month", "channel"], how="left")
    net["target_gap"] = net["net"] - net["revenue_target"].fillna(0)
    return net.pivot(index="month", columns="channel", values=["net", "target_gap"]).fillna(0)
```

</details>

<a id="fractal-analytics-interview-questions"></a>

### 56. [Customers whose spend dropped](https://usegreenroom.app/blog/fractal-analytics-interview-questions)

Medium · **Must do** · All companies · Greenroom

Compare each customer's last three months with the three months before, and flag a fall.

Reported: [Fractal](https://usegreenroom.app/blog/fractal-analytics-interview-questions).

<details><summary>Hint</summary>

Build a full month grid first, so a month with no spend counts as 0 and is not skipped.

</details>

<details><summary>Answer</summary>

Practice table:

```python
orders = pd.DataFrame({
    "customer_id": [1, 1, 1, 1, 2, 2],
    "date": pd.to_datetime(["2026-01-05", "2026-02-05", "2026-03-05", "2026-06-05", "2026-02-01", "2026-05-01"]),
    "amount": [100, 100, 100, 50, 100, 120]})
```

```python
def spend_drop(orders, limit=0.7):
    months = orders["date"].dt.to_period("M")
    grid = orders.pivot_table(index="customer_id", columns=months, values="amount",
                              aggfunc="sum", fill_value=0)
    grid = grid.reindex(columns=pd.period_range(months.min(), months.max(), freq="M"),
                        fill_value=0)
    recent, before = grid.iloc[:, -3:].sum(axis=1), grid.iloc[:, -6:-3].sum(axis=1)
    out = pd.DataFrame({"before": before, "recent": recent})
    out["dropped"] = (before > 0) & (recent < limit * before)
    return out
```

</details>

<a id="compute-3-day-rolling-revenue-averages-with-pandas"></a>

### 57. [Rolling revenue average, one column per product](https://prachub.com/interview-questions/compute-3-day-rolling-revenue-averages-with-pandas)

Medium · **Must do** · All companies · PracHub

Average of the current and two earlier rows per product, then a wide table.

Reported: [Amazon, data scientist, onsite](https://prachub.com/interview-questions/compute-3-day-rolling-revenue-averages-with-pandas).

<details><summary>Hint</summary>

groupby + rolling adds an extra index level. transform avoids that problem.

</details>

<details><summary>Answer</summary>

Practice table:

```python
sales = pd.DataFrame({
    "date": pd.to_datetime(["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-02"]),
    "product_id": [1, 1, 1, 1, 2], "revenue": [10, 20, 30, 40, 5]})
```

```python
def rolling_pivot(sales):
    s = sales.sort_values(["product_id", "date"]).copy()
    s["avg3"] = (s.groupby("product_id")["revenue"]
                 .transform(lambda r: r.rolling(3, min_periods=1).mean()).round(2))
    return s.pivot(index="date", columns="product_id", values="avg3")
```

</details>

<a id="manipulate-time-series-with-pandas-groupby"></a>

### 58. [Daily active users, moving average and weekly retention](https://prachub.com/interview-questions/manipulate-time-series-with-pandas-groupby)

Medium · **Must do** · Product companies and startups · PracHub

Daily users with missing days filled, a 7-day average, and the share who return next week.

Reported: [Amazon, software engineer, technical screen](https://prachub.com/interview-questions/manipulate-time-series-with-pandas-groupby).

<details><summary>Hint</summary>

asfreq fills missing days. For retention, keep one row per user and week, then shift the week by one and merge.

</details>

<details><summary>Answer</summary>

Practice table:

```python
events = pd.DataFrame({
    "user_id": [1, 2, 3, 1],
    "ts": pd.to_datetime(["2026-01-05 09:00", "2026-01-05 10:00", "2026-01-07 09:00", "2026-01-12 09:00"])})
```

```python
def daily_active(events):
    day = events["ts"].dt.floor("D")
    dau = events.groupby(day)["user_id"].nunique().asfreq("D", fill_value=0)
    return pd.DataFrame({"dau": dau, "avg7": dau.rolling(7, min_periods=1).mean()})


def weekly_retention(events):
    seen = events.assign(week=events["ts"].dt.to_period("W").dt.start_time)
    seen = seen[["user_id", "week"]].drop_duplicates()
    came_back = seen.assign(week=seen["week"] - pd.Timedelta(weeks=1), back=1)
    both = seen.merge(came_back, on=["user_id", "week"], how="left")
    return both.groupby("week").agg(users=("user_id", "size"), retained=("back", "sum"),
                                    rate=("back", lambda b: b.fillna(0).mean()))
```

</details>

<a id="transform-clickstream-with-pandas-sessionization"></a>

### 59. [Split clicks into sessions](https://prachub.com/interview-questions/transform-clickstream-with-pandas-sessionization)

Medium · **Must do** · Product companies and startups · PracHub

A pause of more than 30 minutes starts a new session. Return counts and lengths per user.

Reported: [OneMain Financial, data scientist, technical screen](https://prachub.com/interview-questions/transform-clickstream-with-pandas-sessionization); [Snapchat](https://prachub.com/interview-questions/compute-ctr-and-metrics-with-pandas) (Snapchat asks sessions too).

<details><summary>Hint</summary>

Sort, take the time gap per user, mark the big gaps, and use cumsum as the session number.

</details>

<details><summary>Answer</summary>

Practice table:

```python
events = pd.DataFrame({
    "user_id": [1, 1, 1, 2],
    "ts": pd.to_datetime(["2026-01-01 10:00", None, "2026-01-01 11:01", "2026-01-01 09:00"]),
    "server_log_ts": pd.to_datetime(["2026-01-01 10:00", "2026-01-01 10:30", "2026-01-01 11:01", "2026-01-01 09:00"])})
```

```python
def session_stats(events):
    e = events.copy()
    e["ts"] = e["ts"].fillna(e["server_log_ts"])
    e = e.sort_values(["user_id", "ts"])
    gap = e.groupby("user_id")["ts"].diff()
    e["session"] = (gap > pd.Timedelta(minutes=30)).groupby(e["user_id"]).cumsum()
    s = e.groupby(["user_id", "session"])["ts"].agg(["min", "max", "size"])
    s["seconds"] = (s["max"] - s["min"]).dt.total_seconds()
    return s.groupby("user_id").agg(
        session_count=("size", "count"),
        median_session_duration_seconds=("seconds", "median"),
        p95_pages_per_session=("size", lambda x: x.quantile(0.95)))
```

</details>

<a id="transform-retail-data-with-pandas-groupby-merge-concat"></a>

### 60. [First order, top categories and 2-day active users](https://prachub.com/interview-questions/transform-retail-data-with-pandas-groupby-merge-concat)

Hard · Product companies and startups · PracHub

Three tasks on the same tables: days from signup to first order, top two categories per user, and users active in a 2-day window counted once.

Reported: [Amazon, data scientist, technical screen](https://prachub.com/interview-questions/transform-retail-data-with-pandas-groupby-merge-concat).

<details><summary>Hint</summary>

For the 2-day distinct count, copy each active day one day forward, drop repeats, then count. Rolling cannot count distinct users.

</details>

<details><summary>Answer</summary>

Practice table:

```python
users = pd.DataFrame({"user_id": [1, 2], "signup_ts": pd.to_datetime(["2026-01-01", "2026-01-01"])})
orders = pd.DataFrame({
    "user_id": [1, 1, 1], "category": ["food", "books", "toys"], "amount": [20, 20, 5],
    "order_ts": pd.to_datetime(["2026-01-02 12:00", "2026-01-03 09:00", "2026-01-04 09:00"])})
events = pd.DataFrame({"device": ["ios"] * 3, "user_id": [1, 1, 2],
                       "ts": pd.to_datetime(["2026-01-01 08:00", "2026-01-02 08:00", "2026-01-02 09:00"])})
```

```python
def first_order(users, orders):
    first = orders.groupby("user_id")["order_ts"].min()
    out = users.copy()
    out["first_order_ts"] = out["user_id"].map(first)
    out["days_to_order"] = (out["first_order_ts"] - out["signup_ts"]) / pd.Timedelta(days=1)
    return out


def top_two_categories(orders):
    spend = orders.groupby(["user_id", "category"], as_index=False)["amount"].sum()
    spend = spend.sort_values(["user_id", "amount", "category"], ascending=[True, False, True])
    spend["n"] = spend.groupby("user_id").cumcount() + 1
    top = spend[spend["n"] <= 2].pivot(index="user_id", columns="n", values="category")
    return top.reindex(columns=[1, 2]).set_axis(["top_cat_1", "top_cat_2"], axis=1)


def active_2day(events):
    seen = events.assign(day=events["ts"].dt.floor("D"))[["device", "user_id", "day"]]
    last_day = seen["day"].max()
    both = pd.concat([seen, seen.assign(day=seen["day"] + pd.Timedelta(days=1))])
    both = both[both["day"] <= last_day].drop_duplicates()
    return both.groupby(["device", "day"])["user_id"].nunique().reset_index(name="users_2d")
```

</details>

<a id="compute-ctr-and-metrics-with-pandas"></a>

### 61. [Click rate without accidental clicks](https://prachub.com/interview-questions/compute-ctr-and-metrics-with-pandas)

Hard · Senior rounds · PracHub

Daily click rate per banner. Drop clicks with a very short stay, and clicks followed by 'back' within two seconds.

Reported: [Snapchat, data scientist, onsite](https://prachub.com/interview-questions/compute-ctr-and-metrics-with-pandas).

<details><summary>Hint</summary>

merge_asof finds the next 'back' event for each click. Both sides must be sorted by time.

</details>

<details><summary>Answer</summary>

Practice table:

```python
users = pd.DataFrame({"user_id": [1, 2, 9], "is_bot": [False, False, True]})
rows = [(1, "10:00:00", "impression", 0), (1, "10:00:05", "click", 900),
        (1, "10:00:06", "back_navigation", 0), (1, "10:05:00", "impression", 0),
        (1, "10:05:05", "click", 100), (2, "11:00:00", "impression", 0),
        (2, "11:00:05", "click", 900), (2, "11:01:00", "back_navigation", 0),
        (2, "11:30:00", "impression", 0), (9, "11:30:00", "impression", 0)]
events = pd.DataFrame(rows, columns=["user_id", "ts", "event_type", "dwell_ms"])
events["ts"] = pd.to_datetime("2026-01-01 " + events["ts"])
events["banner_id"] = 7
```

```python
def banner_ctr(users, events):
    real = users.loc[~users["is_bot"], "user_id"]
    e = events[events["user_id"].isin(real)].sort_values("ts")
    clicks = e[e["event_type"] == "click"]
    back = e.loc[e["event_type"] == "back_navigation", ["user_id", "ts"]]
    back = back.assign(back_ts=back["ts"])
    clicks = pd.merge_asof(clicks, back, on="ts", by="user_id", direction="forward",
                           tolerance=pd.Timedelta(seconds=2))
    clicks = clicks[(clicks["dwell_ms"] >= 500) & clicks["back_ts"].isna()]
    keys = lambda d: [d["ts"].dt.date.rename("date"), d["banner_id"]]
    shown = e[e["event_type"] == "impression"]
    out = pd.DataFrame({"impressions": shown.groupby(keys(shown)).size(),
                        "valid_clicks": clicks.groupby(keys(clicks)).size()}).fillna(0)
    out["ctr"] = out["valid_clicks"] / out["impressions"].where(out["impressions"] > 0)
    return out.reset_index()
```

</details>

<a id="transform-event-logs-with-subscription-windows-in-pandas"></a>

### 62. [Purchases inside subscription periods](https://prachub.com/interview-questions/transform-event-logs-with-subscription-windows-in-pandas)

Hard · Senior rounds · PracHub

Merge overlapping subscriptions, then split purchases into inside and outside a period.

Reported: [Amazon, data scientist, onsite](https://prachub.com/interview-questions/transform-event-logs-with-subscription-windows-in-pandas).

<details><summary>Hint</summary>

Overlaps: compare each start with the largest end so far. Then merge_asof finds the latest period that began before the purchase.

</details>

<details><summary>Answer</summary>

Practice table:

```python
subs = pd.DataFrame({
    "user_id": [1, 1, 1],
    "start_ts": pd.to_datetime(["2025-09-01", "2025-09-05", "2025-09-20"]),
    "end_ts": pd.to_datetime(["2025-09-10", "2025-09-08", None])})
events = pd.DataFrame({
    "user_id": [1, 1, 1, 2], "event": ["purchase"] * 4,
    "ts": pd.to_datetime(["2025-09-09", "2025-09-15", "2025-09-25", "2025-09-01"]),
    "price_usd": [10, 99, 20, 5]})
```

```python
def merge_periods(subs):
    s = subs.assign(end_ts=subs["end_ts"].fillna(pd.Timestamp("2100-01-01")))
    s = s.sort_values(["user_id", "start_ts"])
    end_so_far = s.groupby("user_id")["end_ts"].cummax()
    before = end_so_far.groupby(s["user_id"]).shift()
    s["block"] = (before.isna() | (s["start_ts"] > before)).groupby(s["user_id"]).cumsum()
    return s.groupby(["user_id", "block"], as_index=False).agg(
        start_ts=("start_ts", "min"), end_ts=("end_ts", "max"))


def purchases_by_period(events, subs):
    buys = events[events["event"] == "purchase"].sort_values("ts")
    periods = merge_periods(subs).sort_values("start_ts")
    m = pd.merge_asof(buys, periods, left_on="ts", right_on="start_ts", by="user_id")
    m["inside"] = m["end_ts"].notna() & (m["ts"] < m["end_ts"])
    m["inside_usd"] = m["price_usd"].where(m["inside"], 0)
    m["outside"] = (~m["inside"]).astype(int)
    return m.groupby("user_id", as_index=False).agg(
        subscribed_purchase_revenue=("inside_usd", "sum"),
        out_of_window_purchases=("outside", "sum"))
```

</details>
