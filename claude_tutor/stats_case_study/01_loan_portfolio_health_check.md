# A health check of a personal loan book
Source: stats_case_study/case_studies/01_loan_portfolio_health_check/notebooks/01_analysis.ipynb, stats_case_study/case_studies/01_loan_portfolio_health_check/README.md, data in stats_case_study/case_studies/01_loan_portfolio_health_check/data/

## In 30 seconds
A lender wants to report on its personal loans to the Board. We checked a random audit sample of 2,500 loans out of about 60,000. The share of loans that went badly overdue is about 5.4 percent, above the 4 percent limit the Board accepts. The average loan is also bigger than the plan assumed. Policy exceptions are within their limit.

## The business problem
The bank moved to a new loan system, so some fields could not be trusted. The Chief Risk Officer asked: what does a typical loan look like, is the average loan in line with the planned 3 lakh rupees, is serious delinquency within 4 percent, and how sure are we? Serious delinquency means a payment more than 90 days overdue in the first twelve months. A lakh is one hundred thousand rupees.

## The data
The data is simulated for training. It is not real customer data. It is a random sample of 2,500 audited loans, with a few deliberate errors. There is also a full file of all 60,000 loans, used only to check our answers.

## How we solved it
1. We cleaned the data, because every number inherits its errors. We removed 6 duplicate rows, fixed 5 interest rates typed as decimals, fixed 4 annual incomes typed as monthly, and treated a credit score of minus one as "no credit history".
2. We kept the very large loans, because they are genuine and they carry much of the money.
3. We described the loans with the median and percentiles as well as the average, because loan amounts are very lopsided.
4. We put a likely range, called a confidence interval, around each number, because we only looked at a sample.
5. We tested the average loan against the plan, and the delinquency rate against the 4 percent limit.
6. We used simulation to show that these methods work even when the data is lopsided.

## What we found
The median loan is 2.5 lakh rupees. The average is about 3.25 lakh, with a likely range of 3.14 to 3.35 lakh. The plan assumed 3 lakh, so across the book that is roughly 150 crore rupees of extra lending.
The serious delinquency rate is 5.4 percent, with a likely range of 4.5 to 6.3 percent. All of that range is above 4 percent.
Loans of 5 lakh and above are about 16 percent of loans but about 40 percent of the money.
Only 0.44 percent of loans break the debt-to-income policy, within the 1 percent limit.
Loans sold by outside sales agents show about 8 percent delinquency, against under 5 percent for other channels.

## What the business should do
Tell the Board the book is very likely above its risk appetite. Study the drivers before changing anything. Plan capital using an average loan of about 3.25 lakh. Report medians and likely ranges, not only averages. Fix the data problems in the system.

## Limits
This is a sample, so segment numbers are less precise than book numbers. It covers only approved loans. It pools eighteen months, so it cannot show a trend. The gap for sales agents is a link, not a proven cause.

## Likely questions
Q: What is the difference between the mean and the median here?
A: The mean is the total divided by the count, and it is pulled up by a few big loans. The median is the middle loan. Use the mean for total exposure and the median for the typical customer.

Q: The data is skewed. Why can we still use a t test?
A: The test is about the average of many loans, not single loans. With 2,500 loans the average behaves like a bell curve. This is the central limit theorem.

Q: Why not use a non-parametric test such as the Wilcoxon test?
A: It would answer a different question, about the typical loan. The plan is about total money lent, which depends on the average.

Q: What does the 95 percent confidence interval mean?
A: The method captures the true value about 95 times in 100 repeated samples. It does not mean 95 percent of loans fall in the range.

Q: Why use the Wilson interval for rates?
A: The simple textbook interval is unreliable for rare events. The Wilson interval keeps its promise much better when counts are small.

Q: Why was the delinquency test one sided?
A: The Board only asks whether the limit has been breached. That direction was fixed before looking at the data.

Q: Does a p value of 0.0005 mean there is a tiny chance the book is safe?
A: No. It means that if the true rate were 4 percent, a sample this high would be very rare. It is not the probability that the book is within limits.

Q: Why not delete the outliers?
A: They are real loans within the product limit, from high income customers. Removing them would understate both size and risk.

Q: Do sales agents cause more defaults?
A: We cannot say. Their customers may differ in credit score or debt level. That needs further analysis.

## Words explained
Median: the middle value when everything is sorted.
Skewed: lopsided, with a long tail on one side.
Confidence interval: a likely range for the true value.
Standard error: how much an estimate would wobble from sample to sample.
Risk appetite: the most risk the Board is willing to accept.
Crore: ten million rupees.
