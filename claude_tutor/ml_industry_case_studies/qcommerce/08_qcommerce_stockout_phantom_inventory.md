# Finding stock that the system shows but the shelf does not have
Source: ml_industry_case_studies/qcommerce/08_qcommerce_stockout_phantom_inventory.md

## In 30 seconds
Sometimes the system says an item is in stock, but the shelf is empty. The customer orders it and the picker cannot find it. This is called phantom inventory. The plan is to score every item every hour, send staff to recount the most suspicious ones, and hide the very clear cases. The target is about 20 crore rupees a year.

## The business problem
Jhatpat is a made up company with 320 dark stores. About 4.2 percent of orders have a missing item, roughly 12,600 a day. That costs about 28 crore rupees a year. Unexplained stock loss costs about 37 crore more. Each store can do at most 40 recounts a day.

## The data
This is a written case study with teaching numbers. No data or code is run.
It would use the stock ledger, hourly sales, demand forecasts, picker reports of items not found, app searches, goods receipts and past counts. A real label comes from a physical count.

## How we solved it
1. Look for surprising silence. If an item should have sold several units and sold none, while the system shows stock, the shelf may be empty. A Poisson test measures how surprising that is.
2. Compare with the same item in similar stores. If sales fell everywhere, it is demand and not phantom.
3. Keep part of the daily counts random, 30 percent. Otherwise we only learn about items the old rule already suspected.
4. Once counts build up, train a gradient boosted model on all the signals.
5. Rank recounts by expected loss avoided, not by probability alone. A best seller matters more.
6. Hide an item only when the cost of a failed order is clearly higher than the cost of hiding it wrongly.
7. Also predict which items will run out within 3 hours, and top them up.

## What we found
These are targets and assumptions in the case, not measured results.
Random counts find a mismatch 11 percent of the time. A simple rule finds one 20 percent of the time. The model aims for 55 percent. With 28 ranked and 12 random recounts per store, extra fixes avoid about 9 lakh failed orders a year, worth about 5.5 crore rupees. The case books 11 crore from fewer failed picks. So auto hide and top ups must deliver the other half. Lower stock loss adds about 5.5 crore, and top ups about 4 crore.

## What the business should do
Start with the simple statistical test and rules. Test model ranked recounts against rule ranked recounts across stores for 4 weeks. Keep the random counts permanently. Watch how often hidden items were really there.

## Limits
Labels are few at first and old counts are biased. A wrong forecast makes normal silence look odd. Once an item is hidden, it produces no more signals. The model cannot say who took something.

## Likely questions
Q: Why not count everything daily?
A: There are about 4,500 items per store. At around 2 minutes each, that is impossible.

Q: Why not just flag items with no sale in 24 hours?
A: Slow items are often silent for good reason. The test must compare with expected sales.

Q: Why not train on the old audit results?
A: They only cover items the old rule picked. Accuracy would look good and say nothing about the rest.

Q: Why not use accuracy as the measure?
A: Most records are right, so saying "nothing is wrong" scores about 90 percent or more. We use the hit rate of the recount list.

Q: Why not sequence models or autoencoders?
A: They are heavier and harder to explain. A statistical test plus boosted trees should be proven first.

Q: How is the hide threshold set?
A: By cost. Hide when the chance of an empty shelf times the cost of a failed order beats the chance of stock times the margin lost by hiding.

Q: How do you find the cause?
A: Slow steady loss suggests theft. A gap right after delivery suggests a receiving error. A sudden stop after shelves move suggests the item is in the wrong place.

Q: What is inverse propensity weighting?
A: Items that were unlikely to be counted get more weight, to make up for biased choosing.

## Words explained
Phantom inventory: system stock that is not really on the shelf.
Cycle count: a routine physical count of a few items.
Shrinkage: stock lost to theft, damage or errors.
Weak label: a noisy hint, such as a picker not finding an item.
Precision at K: how many of the top picks turn out to be real.
Feedback loop: the model's actions shape the data it learns from next.
