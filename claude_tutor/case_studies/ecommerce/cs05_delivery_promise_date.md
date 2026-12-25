# Promising a delivery date without breaking it

Source: case_studies/ecommerce/cs05_delivery_promise_date.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 5). Data folder: case_studies/ecommerce/data/cs05.

## In 30 seconds
An online fashion shop must say "delivery by Friday". The date should be late in at most 5 percent of orders, without padding. On simulated data, a learned model with a calibration step promised about 1.7 days sooner than a fixed table and stayed near 5 percent late on normal days. It failed on sale days.

## The business problem
A far away date loses sales. A missed date upsets customers. So the date should be a safe value, not the expected value.

## The data
The data is simulated, inspired by what Myntra has published about promise dates. It is not their data. Each order has a warehouse time, a shipping time, a zone, a courier type and whether it was a sale day.

## How we solved it
1. We scored a rule based table of fixed days per region, as the baseline.
2. We tried the average plus a buffer, and a loss that punishes lateness more.
3. We trained quantile regression for the 95th percentile.
4. We added split conformal calibration. It looks at errors on recent held out orders and shifts the promise by one correction.
5. We tested the promise on sale days and by zone and order time.
6. We checked feedback corrections and priced each option.

## What we found
The table promised 5.97 days on average, was late for only 2 percent of orders, and was close to the true day for only 17 percent.

Plain quantile regression promised 5.29 days with 1.3 percent late. It was too cautious.

With calibration, lateness was 4.9 percent, accuracy 74 percent and the average promise 4.28 days.

On sale days the calibrated promise was late about 10 percent of the time, and after the sale about 12 percent. Quick feedback corrections did not help, because most recent orders had not been delivered yet. A three day correction was very bad.

Our practical rule: calibrate on normal days, and use plain quantile regression on sale days. It gave about 5 percent late or less in all three periods. We chose it after seeing the sale results, so it needs a live check.

Money is uncertain. The calibrated promise is worth about 16 crore rupees a year in the base case, from a loss of about 1 crore to a gain of 42. Plain quantile regression is worth about 19 crore with a smaller downside.

## What the business should do
Replace the fixed table with a quantile model. Calibrate on normal days, but not on sale days. Watch lateness daily by zone. Run an A B test to learn how a shorter date really changes buying. If a late order is very costly, keep the more cautious plain model.

## Limits
Lanes, sales effects and customer reaction are assumed. The money depends on elasticities with no published source. A rerun of the notebook gives slightly different decimals.

## Likely questions
Q: Why not promise the average delivery time plus one day?
A: It can work on average, but it does not target the late share. In our pricing it was also reasonable, so it is a fair backup.

Q: What is conformal calibration in simple words?
A: Look at how far off the model was on recent orders it did not train on. Then move every promise by enough to reach the target share.

Q: Does conformal prediction guarantee 5 percent everywhere?
A: No. It holds when new orders look like the calibration orders. Sale days look different, so it breaks.

Q: Why not correct quickly from yesterday's deliveries?
A: Only fast orders have arrived after one or two days. Learning from them makes promises far too short.

Q: Why is the more cautious model sometimes better?
A: Under our assumed costs a late order is expensive. Then the ideal late share is about 3 percent, not 5.

Q: Can you prove 5 percent for every delivery route?
A: No. About 1,800 orders are needed to be within one point, more if days differ. A single route sees a few dozen a week, so check by zone.

Q: Why did some zones differ?
A: One correction for all zones fits each one differently. Orders placed after 4 pm were also late more often.

## Words explained
Breach: an order delivered after the promised date.
Quantile regression: predicting a value that is exceeded only rarely.
Conformal calibration: adjusting predictions using recent errors to reach a target.
Exchangeable: new data behaves like the calibration data.
