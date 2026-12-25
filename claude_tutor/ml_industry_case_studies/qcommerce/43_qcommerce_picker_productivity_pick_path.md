# Making picking faster inside the store
Source: ml_industry_case_studies/qcommerce/43_qcommerce_picker_productivity_pick_path.md

## In 30 seconds
Staff pick each order from shelves, and time is lost walking and waiting. The plan predicts pick time and moves popular and often paired items closer together. The case plans on about 11 crore rupees a year.

## The business problem
Jhatpat is a made up company. Picking and packing takes 3.4 minutes per order and the target is 3.0. Pickers cost about 119 crore rupees a year. Typical walking is 62 metres per order.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use order items, shelf locations, scan times, how busy aisles are, and a stopwatch study of 600 orders.

## How we solved it
1. Time real orders by hand, because scan times can mislead.
2. Predict pick time with boosted trees, using path length, items, weight and crowding.
3. Place fast movers in easy to reach spots near the packing bench.
4. Put things bought together close by, but respect chillers, heavy items and restocking.
5. Add a crowding cost, so one aisle does not clog.
6. Use a few layout templates, move a few shelves at a time.
7. Test in matched pairs of stores and ignore the first week.

## What we found
These are targets and assumptions.
Saving 0.4 minutes per order frees about 2,000 hours a day. About two thirds becomes fewer paid hours, worth about 9.5 crore. A shorter promise may add about 5 crore. The case takes a cautious 11 crore.
The review added a check. Walking 14 metres less saves only around 12 to 20 seconds, but the target is 24. The rest must come from less searching and waiting.

## What the business should do
Run the stopwatch study first. Re layout one store in each pair and compare over 6 weeks. Watch errors and injuries.

## Limits
There is no indoor position tracking. Shelf maps go out of date. Pickers may not follow the suggested path.

## Likely questions
Q: Why not use integer programming for the whole layout?
A: It is slow with thousands of items and hard to explain. Simple greedy search fits.

Q: Why not reinforcement learning?
A: Moving shelves is slow and physical, so there is no quick feedback.

Q: Why not just hire more pickers?
A: That raises cost per order.

Q: Why not compare pickers by raw time?
A: Some get bigger or colder orders. Adjust first, and use it only for coaching.

Q: Why ignore week one?
A: Staff are still learning where things are.

Q: Should the chiller move?
A: No. Move the light items towards it.

Q: Why is R squared not enough?
A: Item count explains most of it. Errors in seconds by store and hour matter more.

Q: Why matched store pairs?
A: A layout cannot change order by order.

## Words explained
Slotting: deciding which shelf holds which item.
Golden zone: waist high shelves close to packing.
Congestion: several pickers in one aisle.
Time and motion study: timing work by observing it.
Greedy search: place the most important item first, one by one.
Difference in differences: comparing changes in two groups.
