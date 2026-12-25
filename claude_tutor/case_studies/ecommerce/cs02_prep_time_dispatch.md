# Predicting kitchen time and sending the rider

Source: case_studies/ecommerce/cs02_prep_time_dispatch.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 2). Data folder: case_studies/ecommerce/data/cs02.

## In 30 seconds
A food app must guess how long a kitchen will take, so it can send the rider at the right moment. The usual record of cooking time is dirty. We showed how dirty, fixed it with a "food ready" button, and turned the prediction into a dispatch rule that cuts waiting cost by about a third.

## The business problem
If the rider arrives early, they stand and wait, and that is paid time. If they arrive late, the food gets cold and the customer waits. The second mistake costs more.

## The data
The data is simulated. It copies ideas that Zomato and Swiggy have published, not their data. It has about 150,000 orders from 250 restaurants over 60 days. The true moment when food was ready is hidden, so we can check our answers.

## How we solved it
1. We measured how wrong the pick up time is as a record of cooking time.
2. We checked who presses the "food ready" button, and when.
3. We compared six prediction methods, scored against the hidden truth.
4. We tested the differences on the same test orders.
5. We costed dispatch rules, with 3 rupees a minute for a waiting rider and 8 rupees a minute for waiting food.
6. We worked out how big a real experiment must be.

## What we found
The pick up time runs 1.25 minutes too long on average. For dishes ready in under 8 minutes it runs 3.3 minutes too long, because it records when the rider arrived.

The button is pressed on about half of orders, less often when the kitchen is busy.

With the same model, learning from the button cuts the error from 3.09 to 2.70 minutes.

The best rule leans early. It sends the rider based on a low point of the predicted time. Waiting cost per order falls from about 28.8 rupees, sending the rider at once, to 19.5.

Using the average prediction instead gives 21.4 rupees.

A surprise: the better label did not reduce dispatch cost, once each model was tuned on true times. Real companies do not see the true time.

At an assumed 5 lakh orders a day, the value is about 119 crore rupees a year, range 66 to 174. Against a simple just in time rule it is only about 25 crore.

## What the business should do
Send riders just in time with a tuned low percentile. Keep and improve the ready button. Run a switchback experiment before believing the money.

## Limits
The kitchen times and costs are assumptions. Rider refusals and rider shortages are not modelled. The tuning used the hidden truth.

## Likely questions
Q: Why is the pick up time a bad label?
A: Pick up happens only when both food and rider are ready. If the rider is late, the label shows the rider, not the kitchen.

Q: Why not just use the button?
A: Only about half of restaurants' orders get a press, and busy kitchens press less. So the pressed orders are not a fair sample.

Q: Why a low percentile and not the average?
A: A waiting rider costs less than waiting food. So it is better to send the rider a little early.

Q: Which mattered more, the label or the model?
A: The label. Boosting beat a simple ridge model by only 0.07 minutes, while the button label saved 0.40 minutes.

Q: Why not a deep neural network like Zomato?
A: Our aim was the label and the decision. A deep model could be tried later on the same test.

Q: Why does the better label not save money?
A: The dispatch rule adds a correction learned from true times. That correction hides much of the old label's bias. In real life you cannot learn it that way.

Q: How would you test this?
A: Switch the rule on and off by restaurant and day. Plan for about 118 restaurant days per group to see half the simulated gain.

Q: Is 119 crore realistic?
A: Treat it as an upper style estimate. It compares with sending riders at once, which is a weak starting point.

## Words explained
Label: the value a model learns to predict.
Ready button: the restaurant taps it when food is ready.
Just in time dispatch: send the rider so they arrive as the food is ready.
Percentile or quantile: a value that is exceeded only a chosen share of the time.
Switchback: turning a change on and off over time blocks to test it.
