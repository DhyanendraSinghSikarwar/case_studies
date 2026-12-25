# Finding the unusual payments that really matter
Source: stats_case_study/case_studies/16_payment_outliers/notebooks/01_analysis.ipynb, stats_case_study/case_studies/16_payment_outliers/README.md

## In 30 seconds
A dashboard flags payments that are far from the average. It misses most fraud and many typing mistakes, and bothers people about harmless large payments. A better screen compares each payment with its customer group, with the customer's own habits, and with risk signals. It caught all the planted errors and frauds.

## The business problem
Operations wants to know which payments need action. Finance wants a trustworthy average payment size. An unusual value can be a mistake, a fraud, a rich customer or a festival purchase, and each needs a different action.

## The data
The data is simulated. It is not real customer data. There are about twenty thousand payments. We planted forty typing errors of about a hundred times the real amount, sixty frauds, fifty high value customer payments and eighty festival payments.

## How we solved it
1. We showed how skewed money is. The average was about sixteen thousand rupees, while the middle payment was about two thousand.
2. We showed that extreme values inflate the spread and hide each other. This is called masking.
3. We worked on the log scale, which tames the long tail.
4. We judged each payment against its customer segment, against the customer's own past, and against risk signals like a new device or odd hour.
5. We sorted flags into types: error, fraud, valued customer, festival or unexplained.
6. We compared ways of treating them for reporting the average.

## What we found
The old dashboard raised fifty eight flags. It caught about half of the errors and only two of the sixty frauds.
The new screen raised one hundred and thirty flags and caught all forty errors and all sixty frauds. It flagged none of the valued customer or festival payments.
The sorting rules found all forty errors and fifty eight of the sixty frauds.
The true average payment was about thirteen thousand six hundred rupees. Leaving bad records in overstated it by seventeen and a half percent. Correcting errors and removing identified fraud brought it almost exactly back.
A few extreme points also distorted correlation. It was zero point three with errors in and zero point eight one without.

## What the business should do
Replace the old rule with the combined screen. Send errors to correction and fraud to investigators. Do not bother valued customers or festival shoppers. Add a check at data entry that asks about amounts a hundred times too big. Audit a sample regularly.

## Limits
The data is simulated, and the rules were tuned to the kinds of problems we planted, so real results will be worse. Real fraud is confirmed only weeks later. The cut-off values are choices.

## Likely questions
Q: Why not use three standard deviations?
A: Money is very skewed, and big values inflate the standard deviation itself. So real problems hide and harmless large payments get flagged.

Q: Why not the box plot rule?
A: On raw rupees it flagged about two and a half thousand payments, far too many. On the log scale it flagged very few and missed context.

Q: Why not just delete outliers?
A: Some are real and valuable. Deleting all flagged values by the old rule made the average too low.

Q: What is the robust z score?
A: It measures distance from the middle using the median instead of the average, so extremes cannot stretch the ruler.

Q: Why not train a fraud model?
A: A model needs many confirmed examples. These rules can start now and later feed such a model.

Q: A perfect catch rate, is that realistic?
A: No. It comes from simulated problems with clear signals. In real life you should expect misses, which is why auditing matters.

Q: Which average should Finance report?
A: The average after correcting identified errors, shown together with the median.

Q: What about the flags nobody can explain?
A: Investigate a sample and keep them unless something is proven wrong.

## Words explained
Outlier: a value far from the others.
Masking: big outliers hiding other outliers.
Median: the middle value.
Log scale: a scale where each step means multiply, not add.
