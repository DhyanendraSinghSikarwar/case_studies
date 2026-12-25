# Telling a shopper to size up or down

Source: case_studies/ecommerce/cs26_size_fit_returns.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 26). Data folder: case_studies/ecommerce/data/cs26.

## In 30 seconds
We predict whether a clothing order will be too small or too large, and show a tip. Past purchases help most and review text helps a little.

## The business problem
Wrong size is a big reason for returns in fashion. A good tip saves return cost, but a wrong tip can cause one.

## The data
The data is simulated orders, returns and reviews with a hidden body and garment size, about 4.8 lakh clean orders. Flipkart's data and results are not public.

## How we solved it
1. We label orders as fit, too small or too large from return reasons. These labels are noisy.
2. We use the customer's usual size against the chosen size, plus brand and fabric.
3. We turn review text into features using a small classifier.
4. We train models with and without reviews and compare ranking quality.
5. We choose how often to show a tip using net rupee value.
6. We plan a test on the orders that get a tip.

## What we found
Only half of truly wrong sizes are returned, so labels miss many problems. A step above the usual size made too large about four times as likely by odds.

Reviews raised ranking quality a little, from 0.167 to 0.175. They helped only where products had reviews. The gain for new customers was not clear.

A classifier trained on public English reviews did much worse than one trained on platform tags.

Showing the tip on about a quarter of orders, if followed, cut size returns in that group from 13.4 to 2.3 percent. Assumed value is about 3.7 crore rupees a year, with a range from a 2 crore loss to a 10.6 crore gain.

## What the business should do
Pilot in two categories, show tips on the top 5 to 10 percent of orders to protect trust, and scale only if enough people follow them and returns fall.

## Limits
Body sizes and behaviour are invented. The money sign depends on how many shoppers follow the tip.

## Likely questions
Q: Why not predict only returns?
A: A return can be for many reasons. We want to know the direction of the size problem.

Q: Why is macro F1 weak here?
A: Most orders fit, so always saying fit scores almost as well as a model. Ranking quality shows the real signal.

Q: Why not a large language model on reviews?
A: It could help, but the gain from reviews was small. It should be tested for cost against this.

Q: Why show fewer tips than the value optimal level?
A: Wrong tips hurt trust. Showing fewer gives up some money, about 1.2 crore in our estimate.

Q: What about new customers?
A: There is little history, so brand fit and reviews matter. Our test did not show a clear extra gain.

Q: Why test only on tipped orders?
A: Untipped orders do not change, so including them hides the effect.

Q: How big is the test?
A: About 1,100 flagged orders per arm to see a 20 percent drop in size returns.

Q: What would you watch?
A: Follow rate, size returns among tipped orders and sales on tipped pages.

## Words explained
mAP: a ranking score averaged over classes.
Macro F1: a score that treats each class equally.
Calibration: predicted chances match reality.
Odds: the chance of yes compared with no.
Triggered test: measuring only where the change applies.
