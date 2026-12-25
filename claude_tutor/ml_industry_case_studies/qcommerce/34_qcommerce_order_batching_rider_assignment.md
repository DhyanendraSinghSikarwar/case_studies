# Deciding which rider takes which order
Source: ml_industry_case_studies/qcommerce/34_qcommerce_order_batching_rider_assignment.md

## In 30 seconds
Today the nearest free rider gets each order the moment it arrives. They often wait at the store, and orders that could share a trip do not. The plan predicts packing and travel times, then solves every 5 seconds for the best set of assignments and pairs. The case expects about 17 crore rupees a year.

## The business problem
Jhatpat is a made up company with about 3 lakh orders a day. Rider time costs about 1.83 rupees a minute. Only 8 percent of orders are paired. Riders spend about 3 minutes getting to the store and 2.4 minutes waiting there. About 18 percent of orders are late.

## The data
This is a written case study with teaching numbers. No data or simulator is run.
It would use order contents, store load, rider positions, road and traffic times, past delivery legs, promise times and rider history.

## How we solved it
1. Predict when each order will be packed, how long each leg takes and whether a rider will accept.
2. Send the rider so they arrive about when the order is ready.
3. Pair two orders from the same store only if both customers keep enough spare time before the promise.
4. Solve the matching with an optimiser with a strict time limit, and use a simple greedy rule if it is late.
5. Add a fairness cost, so the same riders do not get all the good orders. Never use age, gender or rating.
6. Test in a simulator that first copies today's results, then in a city pilot.

## What we found
These are targets and assumptions.
Raising paired orders from 8 to 18 percent saves about 9 crore rupees. Cutting travel and waiting by 1.1 minutes per order is worth about 22 crore. Only about 60 percent of that 31 crore becomes real savings, about 18.6 crore. Extra late orders cost about 1.15 crore. Net is about 17 crore.
The review fixed one rule. If a waiting order costs more than a waiting rider, send the rider a bit early, not late.

## What the business should do
Start with timed dispatch alone, which needs no pairing. Run shadow mode, then switch whole city time blocks between old and new. Keep the old rule ready for rollback.

## Limits
We only see travel times for riders who were actually chosen. Timestamps and GPS are noisy. Rain and jams break predictions. A small random share of second best choices is needed to learn.

## Likely questions
Q: Why not reinforcement learning?
A: It is hard to test and explain, and a safety risk. Good predictions and a simple solver give most of the gain first.

Q: Why not just find the exact best answer?
A: It can take too long at peak. A good answer in time beats a perfect answer late.

Q: Why is this an optimisation problem and not just ML?
A: ML supplies the times and chances. The decision is who gets what, under limits, which is optimisation.

Q: Will pairing make customers late?
A: A pair is allowed only when both keep enough spare time. Late orders are a guardrail.

Q: Why can the simulator be trusted?
A: Only after it reproduces today's late rate and rider minutes within 3 percent.

Q: Why not test by customer?
A: Riders are shared between customers, so the groups would affect each other.

Q: What is the Hungarian algorithm?
A: A fast method to find the best one to one match between riders and orders. It does not handle pairs.

Q: When should the rider leave?
A: It depends on which is costlier, the rider waiting or the order waiting. With little spare time, send the rider earlier.

## Words explained
Batching: one rider carries two orders.
Slack: spare time before the promise is broken.
Solver: software that finds the best choice under rules.
Shadow mode: the new system decides but nothing is acted on.
Gini coefficient: a score of how unevenly something is shared.
Greedy: take the cheapest choice right now.
