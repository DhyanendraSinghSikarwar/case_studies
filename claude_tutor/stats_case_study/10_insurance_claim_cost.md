# How much will a health insurance claim cost?
Source: stats_case_study/case_studies/10_insurance_claim_cost/notebooks/01_analysis.ipynb, stats_case_study/case_studies/10_insurance_claim_cost/README.md

## In 30 seconds
An insurer wants to predict the cost of each health claim and set aside enough money for them. Claim amounts are very skewed. A few are huge. An ordinary straight line model does badly here. We used a gamma model, which works with percentages and handles the skew. On new claims its total was within about five percent, and almost exact once the effect of the policy limit was included.

## The business problem
The insurer needs two numbers. First, a fair estimate for one claim, based on things like treatment type and room type. Second, a reserve, which is money kept aside to pay claims. If the reserve is too low, there is trouble. If it is too high, money sits idle.

## The data
The data is simulated. It was made to look real, but it is not real customer data. There are about six thousand claims. The average claim is about one lakh forty thousand rupees. The middle claim is only about eighty seven thousand. Six claims had been typed in paise instead of rupees, so they looked a hundred times too big.

## How we solved it
1. We looked at the data and found the six typing mistakes, because they showed claims larger than the sum insured. We removed them before modelling.
2. We kept a separate set of fifteen hundred claims for testing, so the test is fair.
3. We tried an ordinary linear model first, as a baseline. It gave ninety six negative predictions, which is impossible for a cost.
4. We checked its assumptions. The spread of errors grew with the size of the claim, and the errors were not bell shaped.
5. We tried a log model. Logs turn multiplying effects into adding effects. But going back from logs to rupees underestimates the average, so we applied a correction called smearing.
6. We fitted a gamma model with a log link. It predicts the average cost directly and lets the spread grow with the size.
7. We added the policy limit as a cap and built the reserve with a range.

## What we found
Cardiac claims cost about one hundred and seventy five percent more than the comparison group. Cancer claims cost about two hundred and five percent more. Orthopaedic claims cost about eighty nine percent more. A suite room adds about fifty seven percent and a private room about thirty percent. Hospitals outside the network add about ten percent. Diabetes and smoking add a little, around six or seven percent. The smoking effect is weak.
On the test claims, the actual total was about eighteen point seven crore rupees. The simple log model was fourteen percent too low. The gamma model was about five percent too high. With the cap it was almost exact.
The suggested reserve is about eighteen point seven crore, with a ninety percent range of about eighteen point one to nineteen point three crore.

## What the business should do
Use the gamma model with the cap for reserving and for estimating claims. Keep a buffer above the central figure. Add a check at data entry so paise and rupees cannot be mixed.

## Limits
The data is simulated. Real claims may have even bigger extremes. The model ignores medical inflation and claims that happened but are not yet reported. The effects are associations, not proof of cause.

## Likely questions
Q: Why not ordinary linear regression?
A: It predicted negative costs and broke its own assumptions. Its total can look close, but individual predictions are not trustworthy.

Q: Why not just take the log and fit a line?
A: A log model predicts something like a typical claim, not the average. Turned straight back into rupees, it was fourteen percent short on the total.

Q: What is smearing?
A: It is a correction factor, taken from the model's own errors, used to get from the log scale back to an average in rupees. Here it was about one point two three.

Q: Why gamma?
A: Gamma suits positive amounts where the spread grows with the average. The data showed exactly that pattern.

Q: Why not remove all large claims?
A: Large claims are real money the insurer must pay. We removed only the typing mistakes, which were clearly impossible.

Q: Why not use a machine learning model?
A: It could be tried, but the business wants clear percentage effects and a reserve with a range. The gamma model gives both.

Q: How sure are you about the reserve?
A: Ninety percent range is about eighteen point one to nineteen point three crore. That range does not cover inflation or changes in the mix of claims.

Q: Does diabetes cause higher cost?
A: We can only say diabetic customers had somewhat higher claims after allowing for other factors. It is not proof of cause.

## Words explained
Skewed: many small values and a few very large ones.
Reserve: money set aside to pay claims.
Gamma model: a model for positive amounts whose spread grows with size.
Log link: effects act as percentages rather than fixed rupee amounts.
Holdout: data kept aside for testing.
