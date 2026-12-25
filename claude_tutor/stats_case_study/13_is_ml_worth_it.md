# Is machine learning worth it for loan approval?
Source: stats_case_study/case_studies/13_is_ml_worth_it/notebooks/01_analysis.ipynb, stats_case_study/case_studies/13_is_ml_worth_it/README.md

## In 30 seconds
A team proposed a machine learning model to approve loans, showing amazing accuracy. The accuracy was fake, caused by a piece of information from the future. After fixing that, a well built logistic scorecard was as good as, or better than, the machine learning model. We recommend the improved scorecard.

## The business problem
The lender must decide whether to replace its current scorecard, and with what. Machine learning costs more to run and is harder to explain.

## The data
The data is simulated. It is not real customer data. There are about forty thousand approved applications from two years, and about eight percent went bad. We built models on the earlier applications and tested on the latest six months.

## How we solved it
1. We checked every variable. One flag about contact by collections was only known after the loan was given. This is called leakage.
2. We screened variables one at a time, but remembered that a curved effect can hide from a simple correlation.
3. We compared four models: today's scorecard, a simple full logistic model, a carefully specified logistic model with curves and one interaction, and a gradient boosting model.
4. We judged them on later data the models had never seen.
5. We turned the differences into money, using assumed loss per bad loan and profit per good loan.

## What we found
With the leaked flag, boosting scored about zero point nine six on A U C. Without it, about zero point seven seven, almost the same as today's scorecard.
On the latest six months, today's scorecard scored zero point seven seven one. The improved logistic model scored zero point seven eight seven. Boosting scored zero point seven seven nine.
The improved logistic model is worth about two hundred and forty five lakh rupees a year more than today's scorecard, though the range is wide.
Boosting was worth about thirty nine lakh a year more than the improved logistic model, but the range includes zero, and the chance that it covers its extra running cost is under half.

## What the business should do
Reject the machine learning proposal as submitted. Put in the improved logistic scorecard. Run boosting quietly alongside as a challenger, and review in twelve months. Require every future proposal to beat a good statistical model on later data and to pay for itself.

## Limits
The data is simulated and covers only approved applicants, so we do not know how rejected ones would behave. There is one six month test window. Boosting was tuned only modestly. The improved model's design choices were made on the development data, so its internal score is a little optimistic. A rerun with newer software moved the boosting numbers a little. Its extra value even turned slightly negative. The recommendation stays the same.

## Likely questions
Q: What is target leakage?
A: It is using information that would not be available when the decision is made. It makes a model look brilliant in testing and fail in real use.

Q: Why not choose the model with the best accuracy?
A: Accuracy is not the business goal. We compare money, stability, explainability and running cost.

Q: Why not use boosting anyway?
A: On later data it was slightly worse in ranking, and its extra value is very uncertain. It is kept as a challenger.

Q: Why test on later months instead of a random split?
A: The model will be used on future applicants. Testing on later data shows how it behaves after time has passed.

Q: How can a variable with low correlation still be useful?
A: Credit utilisation had a tiny correlation because both very low and very high use were risky. A curve captures that and a straight line does not.

Q: Why did the simple model improve so much?
A: We let some variables bend and added one interaction, between debt burden and being self employed. These captured real patterns while staying explainable.

Q: When does machine learning win?
A: In our simulated experiments, boosting won when the true pattern was strongly non linear. With linear patterns or small data, logistic regression did better.

Q: What about rejected applicants?
A: We cannot see how they would have repaid. A reject inference study or a small random approval test would help.

## Words explained
Scorecard: a model that gives each applicant a risk score.
Gradient boosting: many small decision trees added together.
A U C: how well the model ranks bad loans above good ones.
Leakage: information from the future sneaking into the model.
Out of time test: testing on a later period.
