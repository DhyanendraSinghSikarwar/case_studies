# Choosing where to open the next dark stores
Source: ml_industry_case_studies/qcommerce/35_qcommerce_dark_store_location_selection.md

## In 30 seconds
The company will open 120 stores. About 23 percent of recent stores lose money. The plan predicts how many orders each site would reach, subtracts what it steals from nearby stores, and ranks sites in rupees. The target is about 12 percent weak stores, worth about 6 crore rupees a year.

## The business problem
Jhatpat is a made up company with 320 dark stores. A store breaks even at about 800 orders a day. A weak store loses about 26 lakh rupees a year. A strong one earns about 44 lakh. You only learn the truth after about 6 months.

## The data
This is a written case study with teaching numbers. No data or model is run.
It has only about 260 stores with a mature result. Inputs are households nearby, housing type, offices and colleges, rivals, road barriers, rent and app opens from places we cannot yet serve.

## How we solved it
1. Define the target as orders per day around week 26.
2. Use a simple regularised linear model, because the sample is small.
3. Test by holding out whole areas and whole cities, since neighbours look alike.
4. Estimate lost orders at nearby stores from past openings. Closer than 1.5 kilometres, they lose about 18 percent.
5. Turn orders into money, with rent, set up cost and the ramp up period.
6. Let the field team visit every site and veto it, with a logged reason.
7. Keep about 5 openings to try places the team would not normally choose.

## What we found
These are targets and assumptions.
At 23 percent, about 28 of 120 new stores would be weak. At 12 percent, about 14. Each swap is worth about 70 lakh rupees a year. With a 70 percent haircut this is about 6.4 crore. That assumes the new site performs like a strong store. If it is only average, the gain is nearer 4 crore.
Also, about 77 percent of openings already clear break even. So the top ranked third must do much better than that. The review set the target at 90 percent.

## What the business should do
Run it each quarter as a screening tool. Log predictions before signing and compare at weeks 8, 14 and 26. A store far below its ramp up curve at week 8 needs action.

## Limits
The sample is tiny. Past sites were chosen by people, so the model knows little about other kinds of places. Rivals tend to open where demand is high, so their effect is easy to read wrongly.

## Likely questions
Q: Why not a random cross validation?
A: Neighbouring stores end up on both sides. The score looks great and new areas disappoint.

Q: Why not a big boosting model or deep learning on satellite images?
A: A few hundred rows cannot support them. They would memorise neighbourhoods.

Q: Why rank in rupees and not orders?
A: High rent can wipe out a busy area. At 9 lakh a month, break even moves to about 1,280 orders a day.

Q: What is cannibalisation?
A: A new store takes orders from our own nearby stores. Only the extra orders count.

Q: When do we know if a site was right?
A: An early sign at week 8, and the real answer at week 26.

Q: What if field staff disagree?
A: They can veto. The reason is recorded and can later become a feature.

Q: Will it ignore poorer areas?
A: It could. So coverage by area type is checked and a minimum coverage rule is kept.

Q: What is spatial block cross validation?
A: Stores are grouped by area, and a whole area is hidden during training, with a buffer around it.

## Words explained
Dark store: a small warehouse for online orders.
Break even: earning just enough to cover costs.
Capex: money spent once to set up.
Isochrone: the area reachable within a set travel time.
Ramp up: the growth period after opening.
NPV: today's value of future money from a project.
