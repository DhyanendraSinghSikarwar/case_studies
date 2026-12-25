# How much cash to put in each ATM
Source: ml_industry_case_studies/finance/20_finance_atm_cash_forecasting.md

## In 30 seconds
A bank refills ATMs on a fixed schedule. Some run empty and others hold idle cash. Forecasting demand with an uncertainty range and planning refills should save about 21 crore rupees a year.

## The business problem
The company is Sagar Bank, which is made up. It has 8,000 ATMs, each paying out about 1.8 lakh rupees a day. Idle cash costs about 73 crore a year, refill visits about 43 crore, and empty machines about 17.5 crore.

## The data
This is a written case study with teaching numbers, not real data.
Three years give about 87 lakh ATM day records. When an ATM runs empty, recorded withdrawals are less than what people wanted.

## How we solved it
1. Correct for empty days by estimating what demand would have been.
2. Compare against simple forecasts, such as the same weekday last week.
3. Use gradient boosting across all ATMs with calendar, festival and location features.
4. Predict a range, not one number.
5. Choose a high percentile because running short costs more than carrying extra cash.
6. Plan visits around vendor capacity, notice time and cassette size.
7. Test on rolling future periods, including festivals.

## What we found
These are targets. Idle cash falls 12 percent, saving about 8.7 crore. Empty ATM days halve, saving about 8.8 crore. Visits fall 8 percent, saving about 3.5 crore. Total about 21 crore, or 19 crore after running costs.

## What the business should do
Pilot in two regions for eight weeks. Randomise by ATM clusters, keeping a town in one group. Let regional teams override for local events.

## Limits
The three savings affect each other, so a full cost simulation must check them together. The cost ratio that sets the percentile is a simplification. All figures are teaching numbers.

## Likely questions
Q: Why not keep every ATM full?
A: It ties up a large amount of cash that could earn elsewhere.

Q: Why not one ARIMA model per ATM?
A: That is 8,000 models that handle events poorly. One model learns from all ATMs.

Q: Why not deep learning?
A: It costs more and gives little gain here, at least at first.

Q: Why not forecast the average?
A: Running out and holding extra have different costs, so we aim above the middle.

Q: What is censored demand?
A: When the machine is empty we see only what it could give, not what was wanted.

Q: Why not use MAPE?
A: It blows up on quiet days. A weighted error is more stable.

Q: What about Diwali?
A: Add festival features, preload early and raise the safety level.

Q: What if UPI keeps reducing cash use?
A: Watch level changes and retrain monthly.

## Words explained
Stock-out: an ATM with no cash.
Quantile: a level demand stays below a given share of the time.
Newsvendor rule: choosing stock by comparing the cost of too little and too much.
Cash-in-transit: the vendor that carries and loads cash.
