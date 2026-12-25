# Ranking ads and normal products together

Source: case_studies/ecommerce/cs17_ads_ranking_ctr_cvr.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 17). Data folder: case_studies/ecommerce/data/cs17.

## In 30 seconds
Instead of putting ads in fixed places, one score ranks ads and normal products together. In our simulation this raised both normal orders and ad money. How much weight ads get is a business choice.

## The business problem
A marketplace earns from ads but also needs shoppers to find good products. Fixed ad places can waste both. One common score can balance them, if its predictions are trustworthy.

## The data
The data is simulated page impressions with a hidden truth for clicks and orders. The design follows Flipkart's Similar Products post. Flipkart's data and auction are not public.

## How we solved it
1. We predict the chance of a click and the chance of an order.
2. We add a flag that says whether an item is an ad, and let other signals behave differently for ads.
3. We check calibration, meaning a predicted 5 percent should happen about 5 percent of the time.
4. We rank by expected value, adding the ad bid times a weight.
5. We compare against fixed ad places, and test what happens when ad scores fail.
6. We size a live test and estimate money.

## What we found
Crossing the ad flag with other signals fixed ad calibration. The slope went from 0.78 to 1.00, where 1 is ideal.

With a normal weight on bids, orders from normal products rose 14.2 percent and ad money rose 5.7 percent. With a weight three times larger, ad money rose 44 percent, orders rose only 1.5 percent, and ads took about 40 percent of places, up from 25.

If 10 percent of ad scores failed to a wrong default, normal orders fell 7 percent. A safe default held them.

On our assumed money model, the higher weight is worth about 128 crore rupees a year and the normal weight about 261 crore. So the higher weight is not the most valuable one.

## What the business should do
Use one model with the ad flag, check calibration every day, use a safe default for failed scores, and test both weights against fixed places. Require that normal orders do not fall.

## Limits
Clicks, bids and auction are invented. The money figure assumes 60 rupees per normal order and 3 crore requests a day. Long term effects of showing more ads are not included. Our safety switch was too sensitive and needs redesign.

## Likely questions
Q: Why one model and not two?
A: It can rank all items on one scale. The ad flag lets it still treat ads differently.

Q: Why not choose the model by AUC?
A: AUC barely moved. Money decisions depend on the predicted chance being right, which is calibration.

Q: Why not gradient boosting?
A: It was no better here, and the simpler model is easier to check.

Q: Why does the weight matter so much?
A: It decides how much an advertiser's bid counts against what the shopper likes.

Q: Why did our safety switch fail?
A: It turned off the new ranking when all four ads were shown, which also happens normally. It reverted 42 percent of healthy requests.

Q: How big should the live test be?
A: Ad money shows up with about 2,500 requests per arm. A small change in orders needs about 28 lakh per arm.

Q: Why can we not trust old logs alone?
A: Items only have clicks if they were shown. We need some random traffic to judge fairly.

Q: Did this match Flipkart's numbers?
A: No. Flipkart reports small rises of about 1 and 3 percent. Ours come from a made up world, so they are not comparable.

## Words explained
pCTR: predicted chance of a click.
pCVR: predicted chance of an order after a click.
Calibration: predictions match what really happens.
Bid weight: how strongly the ad price counts in ranking.
Guardrail: a measure that must not get worse.
