# Stocking a quick-commerce dark store

Source: case_studies/ecommerce/cs03_dark_store_inventory.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 3). Data folder: case_studies/ecommerce/data/cs03.

## In 30 seconds
A dark store is a small warehouse that serves one neighbourhood. Each morning it must decide how much of each item to order. Too little means empty shelves. Too much means expired food. We tested smarter ordering rules on simulated data. The best one raised profit per store per day from about 1,700 to about 5,250 rupees, on a small set of 120 items.

## The business problem
Customers who see "out of stock" do not buy. Unsold bread, milk or vegetables are thrown away. So the store must balance availability against wastage. It must also judge forecasting models fairly, because past sales stop when the shelf is empty. A last question is about pickers. Should one picker carry two orders at once?

## The data
The data is simulated. It is built on the published design of Swiggy Instamart's demand planning, but it is not Swiggy's data or results. It holds daily and hourly records for stores and items, with the true demand hidden. The hidden truth lets us check our answers.

## How we solved it
1. We replayed the current rule: recent sales times a safety buffer of 10 to 25 percent. This gives a baseline.
2. We tried the newsvendor rule. It sets the order from the cost of running short against the cost of leftovers. It is the standard tool for perishable stock.
3. We trained a quantile gradient boosted model. It predicts a high or low point of demand, not the average, using each category's cost ratio.
4. We compared forecasting models using both the usual error measure and the availability and waste they produce. The usual measure can mislead.
5. We checked offline estimates against a randomised experiment across pods, and worked out how many pods such a test needs.
6. We simulated picking, with and without batching two orders.

## What we found
The current rule gave 86.4 percent availability and wasted 7.8 percent of units. On low availability days, true demand was almost twice what sales showed.

The newsvendor rule beat the fixed buffer for dairy, packaged food, snacks and home care. It was slightly worse for fresh vegetables and fruit, and no different for bakery.

The textbook cost ratio was wrong for items that last two or three days, because leftovers carry over to the next day.

The quantile model was best. Profit rose from 1,715 to 5,252 rupees per store per day. Availability went from 83.7 to 89.7 percent. Waste fell from 4.7 to 3.3 percent of sales value. These are the held out test stores, so the baseline differs a little from the first number above.

Forecast error on sales was a weak guide. The winner changed depending on which days were counted.

The 24 against 24 store experiment can detect only a change of about half a percentage point or more.

Batching two orders helped when pickers were short, saving about 18 seconds with 4 pickers. With more pickers it did not help.

With an assumed scale and only a quarter of the simulated gain surviving, the value is about 98 crore rupees a year. The range is 21 to 215 crore.

## What the business should do
Order by service level for each category, starting with non perishables and dairy. Keep the fixed buffer for fresh produce. Judge forecasting models by availability and waste, not error alone. Test with enough pods. Treat batching as a tool for busy periods only.

## Limits
Demand, margins, shelf lives and the cost of a lost customer are all assumptions. The very large gain partly comes from a weak current rule. The money figure depends on assumed store sales and store count.

## Likely questions
Q: What is the newsvendor rule in simple words?
A: A newspaper seller must buy papers before knowing how many will sell. If a lost sale hurts more than a leftover paper, buy more than average. The rule turns those two costs into a target.

Q: Why not just order the forecast average?
A: The average runs out about half the time. Running short and having leftovers cost different amounts. So the best order is usually above or below the average.

Q: Why not use one buffer for everything?
A: Bread lasts a day and shampoo lasts a year. Their costs are different, so one buffer is too much for some and too little for others.

Q: Why is error on past sales misleading?
A: When the shelf is empty, sales stop, but demand does not. A model that copies sales looks accurate while it keeps under ordering.

Q: Why did the newsvendor rule lose for fresh produce?
A: In this simulation the tuned fixed buffer happened to earn a bit more, about 68 rupees per category, store and day. So we keep the simpler rule there.

Q: How was the money estimated?
A: We took the simulated profit gain, kept only a quarter of it, and scaled it to about 400 stores. All of those inputs are assumptions.

Q: Why did batching not let us remove a picker?
A: A bigger basket takes longer to pick. It never made up for having one more person.

Q: Would you roll this out now?
A: Not directly. I would run a pod experiment first, and stop if availability fell more than one point below the control group for three days.

## Words explained
Dark store or pod: a small warehouse for online orders only.
Availability: how often an item is in stock when wanted.
Wastage: stock thrown away, mostly expired food.
Quantile: a value that demand stays below a chosen share of the time.
Newsvendor rule: order size chosen from the costs of too little and too much.
Batching: one picker collecting two orders in one trip.
