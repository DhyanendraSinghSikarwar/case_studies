# Deciding how much to send to each store
Source: ml_industry_case_studies/qcommerce/36_qcommerce_replenishment_reorder_optimisation.md

## In 30 seconds
Twice a day, trucks refill 320 stores. A fixed days of stock rule gives too much of slow items and too little of fast ones. The plan orders each item by the cost of running short against the cost of having too much, within truck and shelf limits. The case plans on about 13 crore rupees a year.

## The business problem
Jhatpat is a made up company. Lost sales are about 2.4 percent of sales, about 125 crore rupees. Fresh waste is about 43.5 crore. There are about 14 lakh store and item pairs. The goal is better availability with the same stock value.

## The data
This is a written case study with teaching numbers. No data or simulator is run.
It uses a demand forecast with a range, current and incoming stock, truck delay history, pack sizes, shelf life, costs, shelf space and truck size.

## How we solved it
1. Simulate demand over the time until the next delivery arrives, including late trucks.
2. Order up to a level set by the critical ratio. That is shortage cost divided by shortage plus excess cost.
3. Reorder only when stock falls to a trigger point.
4. Round to case packs by comparing the cost of rounding down and up.
5. Fit truck and shelf limits, cutting the least valuable items first.
6. Check the simulator reproduces today, then run a store pilot.

## What we found
These are targets and assumptions.
Lost sales fall from 2.4 to 1.6 percent, worth about 8.3 crore. Waste falls from 3.8 to 3.0 percent, worth about 9.2 crore. Fewer emergency trips save about 1.5 crore. That is about 19 crore. Planning at 70 percent gives about 13 crore.
The review added two cautions. Where an unsold unit can still sell tomorrow, the cost of having extra is much lower than its full price, so stock more. And the baselines differ from the forecasting case, so do not add the two savings.

## What the business should do
Agree costs with finance and category teams. Test in 40 pilot stores against 40 matched ones for 8 weeks. Keep the old rule as the fallback.

## Limits
Recorded sales hide demand when shelves were empty. Wrong pack sizes or costs give wrong orders. A forecast that looks too sure causes stock outs. Stores share a warehouse.

## Likely questions
Q: Why not stock more of everything?
A: Cash and shelf space are limited, and fresh items expire.

Q: Why not one service level for all items?
A: Losing a sale and wasting a unit cost different amounts per item. Cheap to hold staples deserve a higher level.

Q: Why not just add 20 percent to the middle forecast?
A: That buffer is the same for every item, which is the problem.

Q: Why does truck delay matter?
A: Late trucks lengthen the time you must cover. Using the real history of delays protects the right items.

Q: Why not reinforcement learning?
A: It is hard to audit and needs a very reliable simulator first.

Q: Why is forecast accuracy not the main measure?
A: A more accurate middle value can still give worse orders if the spread is wrong. We measure total cost.

Q: What is an s and S policy?
A: When stock falls to the lower level s, order up to the higher level S.

Q: Should planners override?
A: Better to change the demand uplift for an event, which is logged and checked, than the order itself.

## Words explained
Protection period: the time the current order must cover.
Critical ratio: the service level that balances the two costs.
Case pack: the fixed number of units in a box.
Safety stock: extra stock held against surprises.
Fill rate: share of demand served from stock.
Shadow price: how much one more unit of space or truck room is worth.
