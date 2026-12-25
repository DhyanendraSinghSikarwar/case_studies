# Which home loan customers will repay early
Source: ml_industry_case_studies/finance/24_finance_loan_prepayment.md

## In 30 seconds
Home loans closing early lose future profit. The model estimates four endings separately: repaying from own money, moving to another lender, default, and normal closure. Targeted offers should gain about 1.4 to 1.7 crore rupees a year and improve cash forecasts.

## The business problem
The company is GrihaFin Capital, which is made up. It has about 1.1 lakh home loans worth 14,000 crore rupees. About 11 percent are fully repaid early each year, and about 4 in 10 of those move to another lender.

## The data
This is a written case study with teaching numbers, not real data.
About 1.7 lakh loans give about 58 lakh monthly rows. Live loans have not ended yet, so their ending is unknown.

## How we solved it
1. Treat the endings as competing risks, since one rules out the others.
2. Keep live loans in the data as not yet ended.
3. Make one row per loan per month.
4. Include the gap between the customer's rate and market offers, known at that time.
5. Use a boosted hazard model, with a classic Cox model as a baseline.
6. Test on later months and keep each loan on one side.
7. Randomise offers against no offer in the flagged group.

## What we found
These are planned figures. A broad list of 8,000 loans nets about 1.4 crore a year. A tighter list of 3,000 with better precision nets about 1.7 crore. A half point rate cut costs about 16,500 rupees per loan, while keeping it is worth about 45,000. One point of error in the yearly repayment rate is about 140 crore of cash timing.

## What the business should do
Offer only where expected value beats cost. Try cheaper offers such as service calls first. Give self funded repayers other products, not discounts.

## Limits
Only one rate cycle up and down to learn from. Rules on prepayment charges change the past data's meaning. All figures are teaching numbers.

## Likely questions
Q: Why not a simple yes or no model for 12 months?
A: It drops live and young loans and mixes different endings.

Q: Why is default included?
A: A defaulted loan cannot prepay, so ignoring it distorts the picture.

Q: Why not Kaplan Meier curves?
A: Treating other endings as censored overstates each ending.

Q: Why not deep survival models?
A: There are too few events per cause.

Q: Why not cut rates for everyone at risk?
A: Many would have stayed, so we give away margin.

Q: Can we charge a closing fee?
A: Not on floating rate loans to individuals for non business use.

Q: Why not use a request for a closure statement as a feature?
A: It comes days before closing. Use it as a trigger to call.

Q: What if rates fall?
A: Run scenarios and see which loans have the largest rate gap.

## Words explained
Prepayment: repaying a loan early.
Balance transfer: moving the loan to another lender.
Censoring: the loan has not ended yet.
Competing risks: several possible endings, only one of which happens.
