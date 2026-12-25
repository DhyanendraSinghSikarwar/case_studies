# Predicting delivery time, and what to promise the customer
Source: ml_industry_case_studies/qcommerce/06_qcommerce_eta_prediction.md

## In 30 seconds
The app promises a delivery time at checkout. Today it uses a fixed value per store and distance, and 18 percent of orders arrive more than 2 minutes late. The plan is to predict the spread of delivery time, then promise a time we expect to beat about 8 times in 10. The case expects about 31 crore rupees a year.

## The business problem
Jhatpat is a made up quick commerce company with about 3 lakh orders a day. A late order costs about 35 rupees, so late orders cost about 69 crore rupees a year. But a long promise also hurts. Each extra minute shown lowers checkout conversion by about 1.2 percent. The goal is fewer late orders and a shorter promise.
Real world note: in January 2026, Blinkit dropped its 10 minute delivery tagline after India's Labour Ministry raised rider safety concerns.

## The data
This is a written case study with teaching numbers. No data or code comes with it.
It would use order details, how busy the store is, free riders nearby, road distance and traffic, building type, weather and past delivery times. The target is minutes from order to handover. Typical delivery is 11.5 minutes, and 9 in 10 arrive within 19 minutes.

## How we solved it
1. Separate two numbers. The promise is a high quantile, because lateness costs more. The live tracker shows the median, the middle value.
2. Set baselines: the current fixed rule, and past times by store and hour of week.
3. Clean the timestamps using GPS, because riders sometimes tap buttons early or late.
4. Use only facts known at checkout. Rider pick up time is not known then.
5. Train LightGBM with quantile loss for the middle and the 80th percentile.
6. Keep it fast. Cache fixed features, and fall back to a simple table after 50 milliseconds.
7. Add a safety floor, so the app never promises a time that needs unsafe riding.
8. Check calibration by city, hour and rain, then run an online test by user.

## What we found
These are assumed results from the case.
Late orders fall from 18 percent to 10 percent. That is about 87 lakh fewer late orders a year, worth about 30 crore rupees. The case counts only 19 crore, to be cautious. A promise shorter by one minute adds about 12 crore rupees. Total is about 31 crore rupees.
The review added a warning. An average promise near 12 minutes is very tight when the typical delivery is 11.5 minutes. An 80 percent promise usually sits about 2 minutes above the middle. So prove the shorter promise before counting that 12 crore.

## What the business should do
Run the new estimate silently beside the old one for 2 weeks. Then test it on half the users. Watch late rate, conversion, refunds and rider safety. Keep the simple table as a fallback.

## Limits
Unusual days like heavy rain have little history. Showing a shorter time can change how customers, dispatch and riders behave. Offline tests cannot show that. New areas need a wider promise at first.

## Likely questions
Q: Why not just predict the average time and promise it?
A: Many orders would arrive later than the average, so the promise would break very often. Lateness costs more than earliness, so we promise a higher point.

Q: What is quantile loss?
A: It is a score that punishes under prediction and over prediction by different amounts. At 0.8, being too low costs four times as much as being too high.

Q: Why not use squared error?
A: Squared error aims at the average and is pulled around by rare very long deliveries. We need a chosen point of the spread.

Q: Why not deep learning on the road map?
A: It is heavier to serve and harder to debug. Start with LightGBM and good live features, and move only if the gain is proven.

Q: What is leakage here?
A: Using something learned after checkout, such as when the rider picked up. The model would look great in testing and fail live.

Q: Why not judge the model only by on time rate?
A: You can get a high on time rate by promising 30 minutes. Always show it next to the average promised minutes.

Q: Why test by user and not by order?
A: The same person should not see two different styles of estimate. Because riders are shared, a city and hour switching test is also worth considering.

Q: Does this make riders rush?
A: The model should predict normal safe riding, and the safety floor stops promises going lower. Safety signals are watched during the test.

## Words explained
ETA: estimated time of arrival.
Median: the middle value.
Calibration: an 80 percent promise is really met about 80 percent of the time.
Sharpness: how short the promise is while staying honest.
Fallback: the simple backup used when the model is slow or down.
Shadow mode: running a model without showing its output to customers.
Switchback test: switching a whole area between old and new at set times.
