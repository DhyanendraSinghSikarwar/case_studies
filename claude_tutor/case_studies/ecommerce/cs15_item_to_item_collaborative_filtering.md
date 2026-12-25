# Customers who bought this also bought

Source: case_studies/ecommerce/cs15_item_to_item_collaborative_filtering.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 15). Data folder: case_studies/ecommerce/data/cs15.

## In 30 seconds
We recommend items by looking at which items are bought by the same people. This item to item method beat bestsellers and other methods in our simulated shop. It follows Amazon's published 2003 design.

## The business problem
A shop with many customers and items needs fast suggestions, even for people with only two or three purchases. Comparing every customer with every other customer is slow.

## The data
The data is simulated. There are 15,000 customers, 2,500 items and about 1.66 lakh purchases, built on a hidden taste model. Amazon's data is not public and the paper gives no result tables.

## How we solved it
1. For each item, we count how often other items are bought by the same customers, and turn that into a similarity. This is done offline.
2. Online, we look up the neighbours of the items a customer already bought. This is why it is fast.
3. We compare with bestsellers, similar customers, matrix factorisation and a method that uses purchase order.
4. We hide each customer's last purchase and see if the top ten contains it. This is called leave last out.
5. We check how the methods treat new customers, popular items and rare items.
6. We estimate money value and test size.

## What we found
The hit rate in the top ten was 19.7 percent for item to item. Bestsellers got 11.2, similar customers 16.6, matrix factorisation 13.6 and the order aware method 17.3.

For customers with one to three purchases, the gain over bestsellers was small, about 27 percent more hits. With ten or more purchases it was double.

It favours popular items. It hits popular items 41 percent of the time and rare ones under 4 percent. Reducing that bias helps rare items but lowers the overall hit rate to 14.3 percent.

For accessory pairs, such as a thing bought after its partner, the order aware method was right 70 percent of the time against 27. There were only 112 such cases.

The assumed value is about 73 crore rupees a year over bestsellers.

## What the business should do
Use item to item as the main way to pick candidates. Add an order aware list for accessories. Reduce popularity bias only where discovery matters. Test live before rollout, with about 6,000 customers per arm to detect a 5 percent rise in clicks.

## Limits
Purchases are simulated. The split hides the last purchase of each person, which is not a strict date cut. New items with no purchases are not handled. The money figure depends on assumed click rates.

## Likely questions
Q: Why item to item and not user to user?
A: Item relations are more stable than user relations and can be computed in advance. It also did better here, 19.7 against 16.6 percent.

Q: Why not matrix factorisation?
A: It scored 13.6 percent here. That may change with more data or tuning, so it is not a general rule.

Q: Why not a deep sequence model?
A: Start with a simple, fast baseline. The simple order aware version helped mainly for accessories.

Q: What about a brand new item?
A: It has no purchases, so this method cannot recommend it. Use product text or images until data arrives.

Q: Why are bestsellers a strong baseline?
A: New customers have little history, and popular items suit many people. Any new method must beat this.

Q: Is leave last out a fair test?
A: It is common, but other customers' later purchases can leak in. A date based split is stricter.

Q: What would you check in the live test?
A: Click rate, with add to cart as a guard that must not fall.

Q: What does damping popularity do?
A: It lowers the score of items that everyone buys. Rare items get more chance, at some cost in hits.

## Words explained
Collaborative filtering: recommending from the behaviour of many people.
Hit rate at 10: how often the next purchase is among ten suggestions.
Cold start: too little history to judge.
Coverage: the share of the catalogue that ever gets shown.
Gini: how unequal the exposure is across items.
