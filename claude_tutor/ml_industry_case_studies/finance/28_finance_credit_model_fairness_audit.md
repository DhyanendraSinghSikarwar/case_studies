# Checking whether a loan model is fair
Source: ml_industry_case_studies/finance/28_finance_credit_model_fairness_audit.md

## In 30 seconds
A lender suspects its model approves women less often. An audit measures approval among people who would repay: 51 percent for women and 64 percent for men. Closing the gap could add about 43,500 good customers and about 11 crore rupees a year.

## The business problem
The company is Sahaj Credit, which is made up. It gets about 12 lakh applications a year. Women are approved at 49 percent and men at 61 percent. The model never sees gender.

## The data
This is a written case study with teaching numbers, not real data.
Two years give about 24 lakh decisions. Repayment is seen only for approved loans, so bureau follow up and a small random approval pilot help for declined people.

## How we solved it
1. Make simple tables of approvals and defaults by group.
2. Check approval among good payers, called equal opportunity.
3. Check calibration, whether the same score means the same risk for each group.
4. Remove or swap inputs to find stand-ins for gender, such as pincode and phone price.
5. For community, use estimated groups only for audit, then delete them.
6. Prefer neutral fixes, such as removing proxies and adding rent or utility data.
7. Get legal review, test on a capped trial, and audit every quarter.

## What we found
These are teaching figures. Good payers approved are 51 percent of women and 64 percent of men. Raising women to the men's level adds about 43,500 good customers, about 13.9 crore. Extra bad loans cost about 2.7 crore, so net about 11.2 crore. In one scenario the model predicts 5 percent default for women but only 4.1 happens, so it is too harsh.

## What the business should do
Agree the main measures before seeing results. Fix inputs, not separate cut-offs by group. Write down every choice.

## Limits
Outcomes for declined people are uncertain, so the gain is an upper estimate. Group estimates from names have errors. All figures are teaching numbers.

## Likely questions
Q: We do not use gender, so are we not fair?
A: No. Other inputs can carry the same information.

Q: Why not a lower cut-off for women?
A: Different rules by group may be unlawful. Legal approval is needed.

Q: Why not just compare approval rates?
A: Rates can differ for real risk reasons, and can hide good people being refused.

Q: Can all fairness measures be met together?
A: Not when default rates differ between groups. We choose and explain.

Q: Why not fairness constrained training?
A: It is a candidate, after simpler fixes are tried.

Q: How do you audit community without collecting it?
A: With careful estimates and a consented survey, kept locked.

Q: Why not audit approved loans only?
A: The people refused would be invisible.

Q: Is it a one time task?
A: No. It repeats quarterly and before each new model.

## Words explained
Proxy: an input that indirectly reveals a trait.
Equal opportunity: deserving people approved equally often.
Calibration: predicted and actual risk match.
Reject inference: estimating outcomes for refused people.
