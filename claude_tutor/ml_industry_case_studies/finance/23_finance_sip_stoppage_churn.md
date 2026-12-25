# Which investors will stop their monthly investment
Source: ml_industry_case_studies/finance/23_finance_sip_stoppage_churn.md

## In 30 seconds
People stop monthly mutual fund investments more often when markets fall. The plan separates who is riskier from how many will stop this month. Calm messages to the riskiest 10 percent should keep about 1,620 investments a month, worth about 2.3 crore rupees a year.

## The business problem
The company is WealthWave, which is made up. It has about 20 lakh running monthly investments, called SIPs. About 1.2 percent stop each month in calm times and 3.6 percent after a big market fall.

## The data
This is a written case study with teaching numbers, not real data.
About 66 months of history give about 8 crore monthly rows. There are only three or four distinct market phases.

## How we solved it
1. Count only voluntary stops. Bank failures, pauses and fund switches are separate.
2. Build one row per investment per month.
3. Use a ranking model for who is at risk.
4. Scale the expected number with a market multiplier.
5. Test by leaving out one whole market phase at a time.
6. Send only approved, factual messages, with a pause or smaller amount as options.
7. Keep a random 10 percent of flagged investors without any message.

## What we found
These are targets. The top 10 percent of risk should hold at least 45 percent of those who stop. A message saving one in ten of those keeps 1,620 a month. Message cost is about 0.14 crore, so net benefit is about 2.2 crore a year.

## What the business should do
Flag by capacity, not by a fixed probability. Do not message on the worst market day. Cap messages at a few per quarter.

## Limits
Very few market phases, so behaviour in a new kind of crash is uncertain. The one in ten save rate is an assumption until tested. All figures are teaching numbers.

## Likely questions
Q: Why not a random train and test split?
A: It puts the same market conditions on both sides and flatters the model.

Q: Why not one model with many market features?
A: With so few phases it would learn noise. A simple multiplier is safer.

Q: Why not a deep sequence model?
A: There is too little variety of market history to justify it.

Q: Can we tell people the market will recover?
A: No. Communication cannot promise or predict returns.

Q: Why keep pauses separate?
A: About 70 percent of pauses resume.

Q: Why not use a visit to the cancel screen?
A: By then the decision is nearly made and there is no time to help.

Q: Why is accuracy useless?
A: Predicting that nobody stops is about 98 percent accurate.

Q: Why not message everyone?
A: It costs more, annoys people and may remind calm ones to stop.

## Words explained
SIP: a fixed monthly investment.
Regime: a period with a certain market behaviour.
Trail commission: a small yearly fee on money invested.
Lift: how much better than random the top group is.
