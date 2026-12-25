# Which savings customers are about to leave?
Source: stats_case_study/case_studies/11_churn_logistic_regression/notebooks/01_analysis.ipynb, stats_case_study/case_studies/11_churn_logistic_regression/README.md

## In 30 seconds
A bank wants to know which customers are likely to close or abandon their savings account, so it can call them. We built a logistic regression that gives each customer a chance of leaving. Then we used money, not a fifty percent cut-off, to decide whom to call. Calling the top thousand is worth about eight point eight lakh rupees, on the bank's assumed costs.

## The business problem
The bank can make only about a thousand retention calls. It wants to spend them on the right people. Calling the wrong people wastes money.

## The data
The data is simulated. It is not real customer data. There are twelve thousand customers, and about ten and a half percent of them left. A small group of fifty eight non resident customers never left at all, so the model cannot learn anything about them. We set them aside under a business rule.

## How we solved it
1. We compared churn rates across groups, to see what stands out.
2. We used logistic regression, because the answer is yes or no and we want a probability.
3. We let tenure have a curved effect, because a straight line did not fit.
4. We tested whether some factors matter together. That combination was not clearly important, so we dropped it.
5. We checked the model on three thousand customers it had not seen.
6. We turned probabilities into money, using an assumed customer value of twelve thousand rupees, an offer cost of six hundred, and a success rate of thirty five percent.

## What we found
Customers with no complaint left about nine percent of the time. With one complaint, about seventeen percent. With two or more, about twenty nine percent. In the model, two or more complaints add about twenty points to the chance of leaving.
Having a salary account lowers the chance by about eight points. Holding one more product lowers it by about three points. Logging in more often also goes with lower churn.
Region did not matter, and customer segment added little once other factors were included.
The model ranks customers fairly well. Its score, called A U C, is about zero point seven five. Its probabilities match reality well.
A call pays for itself if the chance of leaving is above about fourteen percent. Calling the top thousand reaches three hundred and fifty three customers who would leave. That is worth about eight point eight lakh. Using a fifty percent cut-off would call only eighty six people and earn about one point seven lakh. Calling a random thousand would lose about one lakh.

## What the business should do
Score customers every month and call the top thousand. Fix complaints quickly. Run a test where some high risk customers are randomly not offered anything, to measure whether the offer really works.

## Limits
The data is simulated. The customer value, offer cost and success rate are assumptions. The effects are associations, not proof of cause. High risk does not mean the customer can be persuaded.

## Likely questions
Q: Why not ordinary linear regression?
A: It can predict chances below zero or above one. Logistic regression keeps every prediction between zero and one.

Q: Why not use a cut-off of fifty percent?
A: Very few customers have a chance that high, so most real leavers would be missed. The right cut-off depends on cost and value, and here it is about fourteen percent.

Q: Why not a random forest or boosting?
A: They might rank slightly differently, but the bank wants to explain why a customer is at risk. Logistic regression does that clearly.

Q: What is the difference between an odds ratio and a risk ratio?
A: A risk ratio compares chances. An odds ratio compares odds. For any complaint, the risk ratio is about two point three and the odds ratio about two point six.

Q: Why did you remove the non resident customers?
A: None of them left, so the model would produce a meaningless extreme number. A simple business rule is better for them.

Q: Do complaints cause churn?
A: We cannot say that from this data. Complaints are a strong warning sign, and fixing them is sensible, but a test is needed to prove the effect.

Q: How accurate is the model?
A: Among the top thousand called, about thirty five percent are real leavers. That is more than three times the average rate.

Q: What would you do next?
A: Run the randomised offer test and then model who responds to the offer, not just who is likely to leave.

## Words explained
Churn: a customer leaving.
Logistic regression: a model that predicts the chance of a yes.
A U C: how well the model puts leavers above stayers. Zero point five is guessing and one is perfect.
Calibration: whether predicted chances match what really happens.
