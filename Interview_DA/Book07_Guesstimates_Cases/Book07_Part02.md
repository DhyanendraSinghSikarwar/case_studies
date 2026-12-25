# Book 7 — Guesstimates, Case Studies & Business Metrics | Part 2: Market-Size Guesstimates 🟡

**Target:** 90 questions | **Actual:** 94 questions
**Scope:** market-size guesstimates for India (cities, consumer products, startup and HR/people markets), with fully specified estimation prompts, small numeric exercises with inline assumptions, and method questions on structuring, reconciling and sanity-checking a market-size estimate.

### Q1 ⭐⭐⭐ 🟢 Estimate the number of cups of chai sold in Hyderabad in a day.
**Asked at:** commonly asked (no company-specific report found); chai sizing is a plausible India interview topic per news coverage and prep material (unverified).
**What the interviewer is checking:** Whether you fix a clear definition (cups bought outside the home) and build the number from people or from stalls, with a cross-check.
**Say this in the interview:** "I will count only chai bought outside the home, estimate it two ways, from people and from stalls, and I expect roughly 45 lakh cups a day."
**Clarify first:** Does "chai" include coffee? (No, tea only.) Cups bought at stalls, cafes and offices only, not brewed at home? (Yes.) Hyderabad city, about 1 crore people in the urban area? (Yes.) A normal weekday.
**Approach:** Both. Top-down from people (quick), bottom-up from stalls (reality check). Two routes that land close give confidence.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Population | 1 crore | rough metro size |
| Share who drink chai on a typical day | 50% | tea is the default drink |
| Cups per drinker per day | 2 | morning and evening |
| Share of cups bought outside home | 40% | stalls, offices, cafes |
| People per chai stall | 400 | one stall per few lanes |
| Cups per stall per day | 200 | busy stall, assumed |
**Calculation:**
1. Top-down: 1 crore x 50% = 50 lakh drinkers; x 2 cups = 1 crore cups; x 40% outside = 40 lakh cups.
2. Bottom-up: 1 crore / 400 = 25,000 stalls; x 200 cups = 50 lakh cups.
3. The routes differ by 25%; take the middle, 45 lakh.
**Result:** about 45 lakh cups a day (plausible range 30 to 60 lakh).
**Sanity check:** 45 lakh over 1 crore people is about 0.45 outside cups per person per day, roughly one outside cup for every second person. Believable for a tea-loving city.
**Sensitivity:** The "share bought outside" moves the answer most: at 30% the top-down figure drops to 30 lakh, at 50% it rises to 50 lakh. Drinker share matters less (40% to 60% gives 32 to 48 lakh).
**Likely follow-ups:** 1) *Revenue?* At an assumed Rs 10 a cup, 45 lakh cups is about Rs 4.5 crore a day. 2) *Weekend difference?* Offices close, so fewer cups; I would trim 10 to 15%. 3) *Which assumption would you check first?* The share bought outside; I would count cups at a few stalls and offices for a day ({{Part 1 Q34}}).
**Common mistakes / traps:** Counting home-brewed cups with stall cups; not stating the definition; giving one route and no check.

### Q2 ⭐⭐⭐ 🟢 Estimate the number of cars in Hyderabad.
**Asked at:** commonly asked (no company-specific report found); "cars in a city" is a standard prep-site guesstimate (unverified).
**What the interviewer is checking:** Household-based segmentation and awareness that businesses also own cars.
**Say this in the interview:** "I will go through households, then add commercial cars: about 6 lakh cars, with a range of 4.5 to 7.5 lakh."
**Clarify first:** Cars only (not two-wheelers, autos, trucks)? Private plus taxis? Hyderabad urban area, assumed 1 crore people? Registered cars on the road today.
**Approach:** Bottom-up by households (people own cars as households do), with a per-1,000-people check.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Households | 25 lakh | 1 crore people / about 4 per home |
| Households owning a car | 20% | middle and upper income only |
| Cars per owning household | 1.1 | few own two |
| Commercial/taxi/company uplift | 10% on top | cabs, fleet, company cars |
**Calculation:**
1. Owning households: 25 lakh x 20% = 5 lakh.
2. Private cars: 5 lakh x 1.1 = 5.5 lakh.
3. Add 10% commercial: 5.5 lakh x 1.10 = 6.05 lakh.
**Result:** about 6 lakh cars (range 4.5 to 7.5 lakh, from ownership of 15% to 25%).
**Sanity check:** 6 lakh / 1 crore = about 60 cars per 1,000 people, i.e. one car per 16 people. Reasonable for an Indian metro, well below a Western city.
**Sensitivity:** Car ownership rate dominates: each 5 points of ownership shifts the total by about 1.5 lakh.
**Likely follow-ups:** 1) *Two-wheelers?* Many times more; see {{Q3}}. 2) *Growth?* Estimate cars added per year and compare with registrations.
**Common mistakes / traps:** Skipping commercial cars; mixing city limits with the wider metro region; using people instead of households.

### Q3 ⭐⭐⭐ 🟢 Estimate the number of two-wheelers in Bengaluru.
**Asked at:** commonly asked (no company-specific report found); a staple vehicle-count guesstimate on prep sites (unverified).
**What the interviewer is checking:** Choosing households as the unit and sanity-checking against a per-person figure.
**Say this in the interview:** "Households times two-wheeler ownership, plus a business uplift: about 26 lakh two-wheelers."
**Clarify first:** Scooters, motorbikes and mopeds all count; e-bikes included? (Yes, small share.) Bengaluru urban, assumed 1.3 crore people. Vehicles in use today.
**Approach:** Bottom-up by households, checked by vehicles per 1,000 people.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Population | 1.3 crore | rough urban size |
| People per household | 4 | typical urban home |
| Households with a two-wheeler | 60% | the main personal vehicle |
| Two-wheelers per such household | 1.2 | some own two |
| Commercial uplift | 10% | delivery riders, small business |
**Calculation:**
1. Households: 1.3 crore / 4 = 32.5 lakh.
2. With a two-wheeler: 32.5 lakh x 60% = 19.5 lakh.
3. Vehicles: 19.5 lakh x 1.2 = 23.4 lakh.
4. Add 10%: 23.4 lakh x 1.10 = 25.7 lakh.
**Result:** about 26 lakh (range 21 to 30 lakh, from ownership of 50% to 70%).
**Sanity check:** 26 lakh / 1.3 crore = about 200 per 1,000 people, one two-wheeler per five people. Plausible given the heavy two-wheeler use in Indian cities.
**Sensitivity:** Ownership share is the swing factor; 10 points up or down changes the total by about 4 lakh.
**Likely follow-ups:** 1) *Cars vs two-wheelers ratio?* I would need Bengaluru's car count; using Hyderabad's figures from {{Q2}} and {{Q21}} as a rough guide (about 20 lakh two-wheelers to 6 lakh cars), it is about 3 to 4 two-wheelers per car. 2) *HR angle?* Commute allowance policy depends on this mix.
**Common mistakes / traps:** Assuming one vehicle per person; forgetting the same household has both a car and a two-wheeler.

### Q4 ⭐⭐⭐ 🟢 Estimate the number of coffee shops in Bengaluru.
**Asked at:** Mu Sigma guesstimate rounds are reported to include "coffee shops in Bangalore" (prep-site report, unverified).
**What the interviewer is checking:** Defining "coffee shop" and sizing from demand (cups) divided by shop capacity.
**Say this in the interview:** "I will size cups demanded and divide by cups a shop sells: about 9,000 coffee shops."
**Clarify first:** Sit-down cafes and coffee counters, including chains, independents and filter-coffee joints; exclude tea stalls and restaurants where coffee is a side item. Today's count in Bengaluru urban, 1.3 crore people.
**Approach:** Top-down demand over per-shop capacity, then a people-per-shop cross-check.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Population | 1.3 crore | rough urban size |
| Share buying coffee at a shop on a day | 15% | office crowds and students |
| Cups per buyer per day | 1.3 | most have one |
| Cups per shop per day | 250 | mix of small and big outlets |
| People per shop (check) | 1,500 | dense areas have more |
**Calculation:**
1. Buyers: 1.3 crore x 15% = 19.5 lakh.
2. Cups: 19.5 lakh x 1.3 = 25.35 lakh a day.
3. Shops: 25.35 lakh / 250 = about 10,100.
4. Check: 1.3 crore / 1,500 = about 8,700.
**Result:** about 9,000 shops (range 6,000 to 13,000).
**Sanity check:** One shop per 1,500 people is about 1 per 400 households: you would pass several on a main road, which fits.
**Sensitivity:** Cups per shop matters most: 150 gives about 17,000 shops, 400 gives about 6,300.
**Likely follow-ups:** 1) *Which areas have most?* IT corridors and student areas. 2) *Chains vs independents?* Independents dominate by count.
**Common mistakes / traps:** Not defining the shop; using the wrong cups per shop; forgetting that 15% buyers is per day, not per month.

### Q5 ⭐⭐⭐ 🟢 Estimate the number of petrol stations in India.
**Asked at:** Mu Sigma guesstimate rounds are reported to include "petrol stations in India" (prep-site report, unverified).
**What the interviewer is checking:** Building fuel demand by vehicle type and dividing by what one pump can sell.
**Say this in the interview:** "Total fuel demand per day divided by sales of one station: about 1 lakh stations, range 80,000 to 1.4 lakh."
**Clarify first:** Retail outlets selling petrol and diesel (not CNG-only or industrial depots). India-wide, now.
**Approach:** Top-down by fuel demand per vehicle class, divided by a typical outlet's daily litres. People-per-station is the check.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Two-wheelers | 20 crore, 0.75 litre a day | about 30 km at 40 km per litre |
| Cars | 4 crore, 1.5 litres a day | lower daily use |
| Trucks and buses | 1 crore, 20 litres a day | heavy diesel use |
| Sales per station | 4,000 litres a day | average outlet |
**Calculation:**
1. Two-wheelers: 20 crore x 0.75 = 15 crore litres.
2. Cars: 4 crore x 1.5 = 6 crore litres.
3. Heavy vehicles: 1 crore x 20 = 20 crore litres.
4. Total: 41 crore litres a day.
5. Stations: 41 crore / 4,000 = 1.03 lakh.
**Result:** about 1 lakh stations (3,000 litres per station gives 1.37 lakh; 5,000 gives 82,000).
**Sanity check:** 140 crore people / 1 lakh = one station per 14,000 people, a believable spacing along roads and in towns. Official data reported about 1 lakh retail outlets (100,266) at the end of November 2025, so the estimate is in the right place.
**Sensitivity:** Litres per station and the truck assumption move the answer most.
**Likely follow-ups:** 1) *EV impact?* Small today; it would trim demand slowly. 2) *Highways vs city?* City stations sell more per outlet.
**Common mistakes / traps:** Forgetting trucks (the biggest fuel user here); one national daily figure with no breakdown.

### Q6 ⭐⭐⭐ 🟢 Estimate the number of smartphones sold in Delhi in a year.
**Asked at:** appears on a practice platform (Dataford) listing; attribution to a company comes from a search summary only (unverified).
**What the interviewer is checking:** Using users divided by replacement cycle rather than guessing sales directly.
**Say this in the interview:** "Smartphone users divided by how often they replace the phone: about 40 lakh a year."
**Clarify first:** New units sold to Delhi residents, all price bands, no second-hand or refurbished. Delhi at about 2 crore people. One calendar year.
**Approach:** Top-down from the user base and replacement cycle; a check on sales per person.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Population | 2 crore | rough city size |
| Share aged 15+ | 75% | people able to own one |
| Of them with a smartphone | 75% | high in a metro |
| Replacement cycle | 3 years | typical for a phone |
| Extra from NCR shoppers | 10% | Delhi markets serve nearby towns |
**Calculation:**
1. Adults: 2 crore x 75% = 1.5 crore.
2. Users: 1.5 crore x 75% = 1.125 crore.
3. Yearly replacements: 1.125 crore / 3 = 37.5 lakh.
4. Add 10%: 37.5 lakh x 1.10 = 41 lakh.
**Result:** about 40 lakh a year (31 lakh at a 4-year cycle; 62 lakh at 2 years, both including the 10% NCR uplift).
**Sanity check:** 40 lakh / 2 crore = 0.2 phones per resident a year, about one purchase per five people.
**Sensitivity:** The replacement cycle is the lever (2 vs 4 years doubles the answer).
**Likely follow-ups:** 1) *Value in rupees?* Multiply by an assumed average price. 2) *Festive effect?* Sales skew to the festive quarter.
**Common mistakes / traps:** Treating all residents as buyers; ignoring replacement versus first-time buyers.

### Q7 ⭐⭐⭐ 🟢 Estimate the number of sweet shops in a town of 5 lakh people.
**Asked at:** reported in prep-site summaries of Flipkart interviews (snippet-level, unverified).
**What the interviewer is checking:** Linking household spend to the revenue of one shop, and defining which shops count.
**Say this in the interview:** "Total sweet spend divided by what one shop sells: about 150 shops."
**Clarify first:** Dedicated sweet shops only (not bakeries, restaurants or tiny stalls)? A normal town, all-year view including festivals.
**Approach:** Demand over supply per shop, then a people-per-shop check.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| People per household | 4.5 | town household |
| Sweet spend per household per year | Rs 4,000 | festival heavy |
| Share bought from dedicated shops | 70% | rest home-made or packaged |
| Turnover per shop | Rs 20 lakh a year | about Rs 5,500 a day |
**Calculation:**
1. Households: 5 lakh / 4.5 = about 1.11 lakh.
2. Spend: 1.11 lakh x Rs 4,000 = Rs 44 crore.
3. Shop sales: Rs 44 crore x 70% = Rs 31 crore.
4. Shops: Rs 31 crore / Rs 20 lakh = about 155.
5. Check: 5 lakh / 3,000 people per shop = about 170.
**Result:** about 150 shops (100 to 300).
**Sanity check:** One shop per 3,000 people is about one per neighbourhood market.
**Sensitivity:** Turnover per shop: Rs 10 lakh gives about 310 shops; Rs 40 lakh about 78.
**Likely follow-ups:** 1) *Festival season?* Sales spike but the shop count does not. 2) *Rural?* Fewer, smaller shops.
**Common mistakes / traps:** Counting all food outlets; mixing monthly and yearly spend.

### Q8 ⭐⭐⭐ 🟢 What clarifying questions do you ask before sizing a market (units or rupees, geography, time period, what counts as the product)?
**Asked at:** commonly asked (no company-specific report found); clarifying scope is expected at the start of every guesstimate round (unverified).
**What the interviewer is checking:** That you fix the scope before computing, so the number answers the question asked.
**Say this in the interview:** "I ask four things first: what exactly counts as the product, the unit, the place, and the time period. Then I repeat the scope back."
**Explain simply:**
- **Product definition:** What is in and out? Chai only, or all hot drinks? A "car" with or without taxis? Without this, two people give numbers that cannot be compared.
- **Unit:** units (cups, cars) or rupees (revenue, called gross order value if it is orders)? Rupees need a price, so extra steps.
- **Geography:** city limits or the wider metro; India-wide or one tier of cities.
- **Time period:** per day, week or year; today or a future year; normal day or festival.
- **Purpose and who sells or buys:** why is the number needed? A launch needs the reachable segment, not everyone.
- **Mini-example:** "Chai in Hyderabad" becomes "cups of tea bought outside the home, Hyderabad urban, per normal weekday, in cups". Now the formula is clear.
- **Practice step:** pick any five guesstimate questions and write the four scope lines for each in under a minute.
**Likely follow-ups:** 1) *How many questions?* Two to four; ask the ones that change the answer. 2) *What if the interviewer says "your choice"?* State your pick and why.
**Common mistakes / traps:** Skipping clarification; asking ten questions and losing time; not repeating the scope back.

### Q9 ⭐⭐⭐ 🟢 How do you decide between a top-down and a bottom-up approach for a market-size question?
**Asked at:** commonly asked (no company-specific report found); top-down versus bottom-up is standard advice in prep material (unverified).
**What the interviewer is checking:** That you choose a method on purpose and know how to cross-check one with the other.
**Say this in the interview:** "I use top-down when I know the total population and a simple share; bottom-up when the market is made of countable units like stores or stalls. If time allows, I do both."
**Explain simply:**
- **Top-down:** start from a big total (population or households) and cut it down by shares. Fast; weak when the shares are guesses.
- **Bottom-up:** start from one unit (a stall, a store, a household) and multiply by how many exist. Slower; grounded in something you can picture.
- **Choose top-down when** the product is used by most people (chai, smartphones) and you can slice by simple shares.
- **Choose bottom-up when** supply is countable (petrol stations, sweet shops) or when you can estimate one shop's capacity well.
- **Mini-example:** chai in Hyderabad. Top-down: 1 crore x 50% drinkers x 2 cups x 40% outside = 40 lakh. Bottom-up: 25,000 stalls x 200 cups = 50 lakh. Close, so I trust about 45 lakh.
- **Practice step:** for every question, write both routes in one line each before you start.
**Likely follow-ups:** 1) *Which is more accurate?* Neither alone; agreement of both is the evidence. 2) *Demand-side vs supply-side?* Top-down from people is demand; stalls and shops are supply.
**Common mistakes / traps:** Doing only one route; picking top-down for a niche product where shares are unknown.

### Q10 ⭐⭐⭐ 🟢 Assume Hyderabad has 25 lakh households, 20% of them own at least one car, and a car-owning household owns 1.1 cars on average. How many cars are there, and what would you check next?
(These numbers are exercise inputs, not facts.)
**Asked at:** commonly asked (no company-specific report found); numeric exercise built for practice.
**What the interviewer is checking:** Clean multiplication of a chain of shares and sensible next checks.
**Say this in the interview:** "25 lakh x 20% x 1.1 gives 5.5 lakh private cars. Next I would add commercial cars and compare with cars per 1,000 people."
**Definition in plain words:** Cars = households x share owning a car x cars per owning household.
**Worked answer:**
1. Owning households: 25 lakh x 0.20 = 5 lakh.
2. Cars: 5 lakh x 1.1 = 5.5 lakh.
**Result:** 5,50,000 (5.5 lakh) private cars.
**Check:** Assuming a population of about 1 crore (my own assumption, not given), 5.5 lakh is 55 cars per 1,000 people. What I would check next: (a) company, taxi and fleet cars, not in household counts; (b) whether 25 lakh households means city limits or the wider region; (c) whether 1.1 is per owning household (as stated), not per all households; (d) registered versus actually driven cars (old, scrapped or shifted vehicles).
**Caveats:** Adding 10% commercial cars would give about 6 lakh. The 20% ownership rate is the weakest input; at 15% or 25% the answer is 4.1 or 6.9 lakh.
**Likely follow-ups:** 1) *If 1.1 meant all households?* Then cars = 25 lakh x 1.1 = 27.5 lakh, clearly too high, so wording matters. 2) *How to validate?* Compare with registration counts if available.
**Common mistakes / traps:** Multiplying 1.1 by all households; forgetting commercial cars.

### Q11 ⭐⭐⭐ 🟢 Assume a chai stall sells 200 cups a day at Rs 10 a cup and a locality has 150 such stalls. What is the daily chai revenue of the locality in rupees and in lakhs?
(These numbers are exercise inputs, not facts.)
**Asked at:** commonly asked (no company-specific report found); numeric exercise built for practice.
**What the interviewer is checking:** Accurate arithmetic and the rupee-to-lakh conversion (1 lakh = 1,00,000).
**Say this in the interview:** "One stall earns Rs 2,000 a day; 150 stalls give Rs 3,00,000, which is Rs 3 lakh a day."
**Definition in plain words:** Revenue = cups x price. Locality revenue = revenue per stall x number of stalls.
**Worked answer:**
1. Per stall: 200 x Rs 10 = Rs 2,000 a day.
2. Locality: Rs 2,000 x 150 = Rs 3,00,000.
3. In lakhs: 3,00,000 / 1,00,000 = 3.
**Result:** Rs 3,00,000 = Rs 3 lakh a day.
**Check:** Total cups = 200 x 150 = 30,000; x Rs 10 = Rs 3,00,000. Same answer by cups first. Over 30 days that is Rs 90 lakh a month.
**Caveats:** This is gross revenue, not profit (milk, tea, gas, rent are not subtracted). All stalls selling an identical 200 cups is a simplification.
**Likely follow-ups:** 1) *Profit?* Needs a margin assumption. 2) *Is 30,000 cups plausible?* Depends on locality population; that is the sanity check.
**Common mistakes / traps:** Mixing "lakh" and "thousand" zeros; reporting revenue as profit.

### Q12 ⭐⭐⭐ 🟢 Estimate the number of Swiggy or Zomato delivery partners needed in Hyderabad.
**Asked at:** commonly asked (no company-specific report found); Swiggy had no dedicated guesstimate report in the sources; the question is a delivery-operations practice case (unverified).
**What the interviewer is checking:** Linking orders to rider capacity at peak, not at the daily average.
**Say this in the interview:** "I size peak-hour orders, divide by orders a rider can do in an hour, and then scale up for riders who are not online at peak: about 15,000 to 17,000 partners."
**Clarify first:** Both platforms together, food only, partners on the rolls (not only on the road), a normal day in Hyderabad.
**Approach:** Bottom-up from orders per day, then peak capacity.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Households | 25 lakh | about 1 crore people |
| Households ordering food via apps | 30% | metro usage |
| Orders per ordering household per month | 5 | assumed |
| Share of orders in peak hours | 60% | lunch and dinner |
| Peak window | 5 hours | two windows of 2.5 hours |
| Orders per rider per peak hour | 1.5 | about 40 minutes each |
| Share of partners online at peak | 60% | part-time, multi-app |
**Calculation:**
1. Orders a month: 25 lakh x 30% x 5 = 37.5 lakh; per day 1.25 lakh.
2. Peak orders: 1.25 lakh x 60% = 75,000 over 5 hours = 15,000 an hour.
3. Riders on road at peak: 15,000 / 1.5 = 10,000.
4. Partners needed on the rolls: 10,000 / 0.60 = about 16,700.
**Result:** about 16,700 partners, so say 15,000 to 17,000 (12,500 to 25,000 depending on rider speed, 2.0 or 1.0 orders an hour).
**Sanity check:** 1.25 lakh orders a day over about 16,700 partners is under 8 orders per partner per day, normal for a mix of full and part-timers.
**Sensitivity:** Orders per rider per hour (distance, waiting at restaurants) moves it most.
**Likely follow-ups:** 1) *Rain?* Orders rise and speed falls, so demand for riders spikes. 2) *Cost?* Multiply partners by a payout per order.
**Common mistakes / traps:** Sizing on the daily average instead of peak; ignoring part-timers.

### Q13 ⭐⭐⭐ 🟡 Estimate the annual market size for online grocery delivery in a metropolitan city like Bengaluru.
**Asked at:** appears in a Dataford practice set labelled for a Tredence business-analytics round; the company attribution is from a search summary (unverified).
**What the interviewer is checking:** Two routes (spend share and order count) that agree, and a clear online-grocery definition.
**Say this in the interview:** "Roughly Rs 4,500 crore a year, from household grocery spend times online share, cross-checked with orders per household."
**Clarify first:** Includes quick commerce and scheduled delivery; groceries only (not restaurant food); gross value in rupees a year; Bengaluru urban, 1.3 crore people.
**Approach:** Top-down by spend share, bottom-up by order count.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Households | 32.5 lakh | 1.3 crore / 4 |
| Monthly grocery spend per household | Rs 9,000 | assumed |
| Online share of grocery spend | 12% | metros are ahead |
| Active online households | 35% | order at least monthly |
| Orders a month per active household | 6 | assumed |
| Average order value | Rs 600 | assumed |
**Calculation:**
1. Top-down: 32.5 lakh x Rs 9,000 x 12 months = Rs 35,100 crore total grocery; x 12% = Rs 4,212 crore.
2. Bottom-up: 32.5 lakh x 35% = 11.4 lakh active households; x 6 orders x Rs 600 x 12 months = Rs 4,914 crore.
3. Middle: about Rs 4,560 crore.
**Result:** about Rs 4,500 crore a year (Rs 2,800 to 5,600 crore if online share is 8% to 16%).
**Sanity check:** Rs 4,500 crore / 32.5 lakh households is about Rs 14,000 per household a year, about Rs 1,150 a month, one top-up order a fortnight. Plausible.
**Sensitivity:** Online share. Each 4 points moves the top-down figure by about Rs 1,400 crore.
**Likely follow-ups:** 1) *Quick commerce share?* Ask what share of online grocery comes through quick-commerce apps (very fast delivery). The apps dropped the "10-minute" slogan in January 2026 after the labour ministry asked, so do not build the estimate on that promise. 2) *Growth?* Assume yearly growth rate and project.
**Common mistakes / traps:** Using population instead of households; counting restaurants.

### Q14 ⭐⭐⭐ 🟡 Estimate the number of kilograms of chicken sold in your city in a year.
**Asked at:** one anonymous Glassdoor candidate report (a data analytics engineer round 2) mentions this question; single report, unverified.
**What the interviewer is checking:** Choosing your city, defining the weight basis, and cross-checking demand against shops.
**Say this in the interview:** "I will use Hyderabad: about 11 crore kg a year, from consumers and from retail shops."
**Clarify first:** Which city (Hyderabad, 1 crore people assumed)? Dressed meat weight, not live bird. Retail plus restaurants and eating out. One year.
**Approach:** Both: consumers x kg, and shops x daily sales.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Population | 1 crore | rough city size |
| Share who eat chicken | 60% | non-vegetarian share |
| Kg per consumer per month | 1.5 | incl. eating out |
| Retail chicken shops | 3,000 | one per 3,300 people |
| Kg per shop per day | 100 | assumed |
**Calculation:**
1. Top-down: 1 crore x 60% = 60 lakh; x 1.5 kg x 12 months = 10.8 crore kg.
2. Bottom-up: 3,000 x 100 kg x 365 = 10.95 crore kg.
3. Per person: 10.8 kg a year across everyone.
**Result:** about 11 crore kg a year (about 1.1 lakh tonnes); range 8 to 15 crore kg.
**Sanity check:** 10.8 kg a person a year is about 30 grams a day, a modest figure for a meat-friendly city.
**Sensitivity:** Kg per consumer per month: 1 kg gives 7.2 crore kg, 2 kg gives 14.4 crore kg.
**Likely follow-ups:** 1) *Rupees?* x an assumed price per kg. 2) *Festival effect?* Dip during some festivals, peak at others.
**Common mistakes / traps:** Not stating dressed versus live weight; ignoring restaurant consumption.

### Q15 ⭐⭐⭐ 🟡 Estimate the size of the diaper market in India in rupees per year.
**Asked at:** diaper questions appear in India campus and prep material for guesstimates (unverified); no company-specific report found.
**What the interviewer is checking:** Segmenting by age, usage and price, and recognising that only a share of babies use diapers.
**Say this in the interview:** "Babies under two, times the share using diapers, times diapers a day, times price: about Rs 6,300 crore."
**Clarify first:** Baby diapers only (adult and pants-style counted separately), retail value in rupees, one year, India.
**Approach:** Bottom-up from babies and usage.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Births a year | 2.4 crore | rough national figure |
| Diaper-wearing age | 2 years | so about 2 birth cohorts |
| Share of babies using disposable diapers | 15% | urban, higher income |
| Diapers per day for a user | 3 | not used all day |
| Price per diaper | Rs 8 | mixed brands |
**Calculation:**
1. Babies: 2.4 crore x 2 = 4.8 crore.
2. Users: 4.8 crore x 15% = 72 lakh.
3. Diapers a year: 72 lakh x 3 x 365 = 788 crore.
4. Value: 788.4 crore x Rs 8 = Rs 6,307 crore.
**Result:** about Rs 6,300 crore a year (Rs 4,200 to 10,500 crore for 10% to 25% usage).
**Sanity check:** Rs 8,760 per user a year (3 x 365 x Rs 8), about Rs 730 a month, matching a typical monthly pack purchase.
**Sensitivity:** Usage share drives it: 10% gives Rs 4,200 crore, 25% gives Rs 10,500 crore.
**Likely follow-ups:** 1) *Growth drivers?* Rising incomes and nuclear families. 2) *Adult diapers?* A small separate pool.
**Common mistakes / traps:** Using all babies as users; wrong diaper-wearing age; unit slips (crore versus lakh).

### Q16 ⭐⭐⭐ 🟡 Estimate the number of cups of tea consumed in all of India in a week.
**Asked at:** tea per week appears in India campus and prep-site guesstimate lists (unverified); a widely quoted "1 billion cups a day" claim could not be traced to a primary source.
**What the interviewer is checking:** Large-number handling and a household-based cross-check.
**Say this in the interview:** "About 1,600 crore cups a week, built from drinkers and cups per day, with a household cross-check."
**Clarify first:** Tea in all forms, home and outside, cups of about 100 ml; all of India, one normal week.
**Approach:** Top-down from population, checked per household.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Population | 140 crore | rounded |
| Share drinking tea | 65% | assumed |
| Cups per drinker per day | 2.5 | morning, afternoon, evening |
| People per household | 4.5 | for the check |
| Cups per household per day | 7 | check |
**Calculation:**
1. Drinkers: 140 crore x 65% = 91 crore.
2. Daily cups: 91 crore x 2.5 = 227.5 crore.
3. Weekly: 227.5 crore x 7 = 1,592 crore, about 1,600 crore cups (1.6 x 10^11).
4. Check: 140 crore / 4.5 = 31 crore households x 7 cups = 218 crore a day; x 7 = 1,524 crore a week.
**Result:** about 1,500 to 1,600 crore cups a week (range 1,300 to 1,900 crore at 2 or 3 cups).
**Sanity check:** 227 crore cups a day is about 1.6 cups per person including non-drinkers.
**Sensitivity:** Cups per drinker: 2 gives 1,274 crore, 3 gives 1,911 crore a week.
**Likely follow-ups:** 1) *Rupees?* Multiply by an assumed price per cup. 2) *Share outside home?* Assume 30 to 40%.
**Common mistakes / traps:** Confusing daily and weekly figures; no household check.

### Q17 ⭐⭐⭐ 🟡 Estimate the number of retail stores in New Delhi.
**Asked at:** reported in interview research for Meesho-type guesstimate rounds (stores in New Delhi); report-level evidence, unverified.
**What the interviewer is checking:** Segmenting stores by type and handling the unclear city boundary.
**Say this in the interview:** "I will segment market stores and neighbourhood shops: about 2 lakh stores, between 1.4 and 3 lakh."
**Clarify first:** New Delhi as the Delhi urban area, about 2 crore people (assumed); all physical retail (kirana, chemist, clothing, electronics), excluding street vendors and online sellers.
**Approach:** Both: bottom-up by market clusters and neighbourhood shops; top-down by stores per 1,000 people.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Market clusters | 1,000 | markets, high streets, malls |
| Shops per cluster | 120 | mix of big and small |
| People per household | 4.5 | for neighbourhood shops |
| Households per neighbourhood shop | 250 | kirana, dairy, chemist |
| Stores per 1,000 people (top-down) | 15 | assumed |
**Calculation:**
1. Households: 2 crore / 4.5 = 44.4 lakh.
2. Market shops: 1,000 x 120 = 1.2 lakh.
3. Neighbourhood shops: 44.4 lakh / 250 = 17,800.
4. Bottom-up total: 1.2 lakh + 0.18 lakh = 1.38 lakh.
5. Top-down: 2 crore x 15 / 1,000 = 3 lakh.
6. Reconcile: the geometric mean of 1.38 and 3.0 lakh is 2.03 lakh.
**Result:** about 2 lakh stores (1.4 to 3 lakh).
**Sanity check:** 2 lakh / 2 crore is one store per 100 residents, a dense but believable retail city.
**Sensitivity:** Shops per cluster and number of clusters; doubling clusters doubles the bottom-up figure.
**Likely follow-ups:** 1) *Why do routes differ?* The top-down 15 per 1,000 includes informal shops that my clusters miss. 2) *Malls?* A small share by count.
**Common mistakes / traps:** Not defining New Delhi; counting street vendors and online stores.

### Q18 ⭐⭐⭐ 🟡 Your top-down and bottom-up estimates for the chai market in Hyderabad differ by a factor of three. What do you do?
**Asked at:** commonly asked (no company-specific report found); reconciliation is standard guesstimate follow-up (unverified).
**What the interviewer is checking:** Calm, systematic debugging of two estimates instead of picking one.
**Say this in the interview:** "A gap of 3x means a definition or one big assumption differs. I line up the definitions, find the weakest input in each route, and only then average."
**Explain simply:**
- **Step 1, align definitions.** Does top-down count home-brewed cups while bottom-up counts only stall cups? That alone can create a 3x gap.
- **Step 2, same time and place.** Both for a normal day, same city boundary.
- **Step 3, find the biggest-leverage input in each route.** Top-down: drinker share and outside share. Bottom-up: number of stalls and cups per stall.
- **Step 4, test each with a second source.** For example, cups per stall from an assumed Rs 2,000 daily revenue; stalls from people per stall.
- **Step 5, decide.** If you cannot tell which is wrong, give the geometric mean and the range.
- **Mini-example:** top-down 60 lakh cups, bottom-up 20 lakh. Gap 3x. If top-down included 20 lakh home cups, it is 40 lakh outside. Stalls missed offices and cafes (add 10 lakh): bottom-up 30 lakh. Now the gap is 1.3x and I answer about 35 lakh. Without any fix, the geometric mean is sqrt(60 x 20) = 34.6 lakh.
- **Practice step:** write both routes for chai and deliberately inflate one input by 3x to see the gap.
**Likely follow-ups:** 1) *Why geometric, not arithmetic mean?* It treats a factor-of-3 error up and down equally. 2) *Which do you trust?* The route with fewer guessed shares.
**Common mistakes / traps:** Silently choosing the bigger number; averaging without finding the cause.

### Q19 ⭐⭐⭐ 🟡 How do you sanity-check a market-size estimate before giving the final number to the interviewer?
**Asked at:** commonly asked (no company-specific report found); sanity checks are expected at the end of every guesstimate (unverified).
**What the interviewer is checking:** That you test your answer against reality before announcing it.
**Say this in the interview:** "I check units, per-person scale, a second route, and comparison with a known larger or smaller number."
**Explain simply:**
- **Units:** cups, rupees, kg? A per-year number against a per-day question is a classic slip.
- **Per-person or per-household:** divide the answer by population. Cars: 5.5 lakh / 1 crore = 55 per 1,000 people. Does that feel right?
- **Second route:** a quick bottom-up check against the top-down one; agreement within 2x is good.
- **Compare to a neighbour:** the answer should be below the national total and in proportion to other items (two-wheelers outnumber cars).
- **Extremes:** try a low and high value for the shakiest input and see the range.
- **Mini-example:** Chai at 45 lakh cups a day means 0.45 outside cups per person; if I got 5 per person, I would know something is off.
- **Practice step:** after every practice question, write the per-person figure and one second route.
**Likely follow-ups:** 1) *What if the check fails?* Revisit the biggest assumption, say so aloud. 2) *How close is close?* Within about a factor of 2 is acceptable for a guesstimate.
**Common mistakes / traps:** Giving the number with no check; checking only the arithmetic and not the plausibility.

### Q20 ⭐⭐⭐ 🟡 Estimate the annual gross order value of food delivery in Hyderabad.
**Asked at:** commonly asked (no company-specific report found); food-delivery sizing is a startup-style practice question (unverified).
**What the interviewer is checking:** Orders per day times order value, with gross order value defined clearly.
**Say this in the interview:** "About 1.25 lakh orders a day at Rs 400 each: roughly Rs 1,800 crore a year."
**Clarify first:** Gross order value (GOV) means the total value of food orders before platform discounts, including both major apps; food only; Hyderabad urban, 1 crore people; one year.
**Approach:** Bottom-up from ordering households, cross-checked per household.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Households | 25 lakh | 1 crore / 4 |
| Households ordering via apps | 30% | metro usage |
| Orders per ordering household per month | 5 | assumed |
| Average order value | Rs 400 | assumed |
**Calculation:**
1. Orders a month: 25 lakh x 30% x 5 = 37.5 lakh; a day 1.25 lakh.
2. Orders a year: 1.25 lakh x 365 = 4.56 crore.
3. GOV: 4.56 crore x Rs 400 = Rs 1,825 crore.
**Result:** about Rs 1,800 crore a year (Rs 1,600 to 2,300 crore at Rs 350 to 500).
**Sanity check:** Rs 1,825 crore / 25 lakh households is Rs 7,300 per household a year, about Rs 600 a month across all households.
**Sensitivity:** Ordering share and order frequency, since they scale the order count; average order value matters less.
**Likely follow-ups:** 1) *Platform revenue?* Apply an assumed commission. 2) *Link to the delivery fleet?* The same order volume sizes it ({{Q12}}). 3) *What would cut demand?* Higher delivery or platform fees, fewer ordering households or bad-weather disruption; I name which input each one changes.
**Common mistakes / traps:** Using monthly numbers as yearly; confusing GOV with platform revenue.

### Q21 ⭐⭐⭐ 🟡 Estimate the number of electric vehicles in Hyderabad.
**Asked at:** commonly asked (no company-specific report found); EV counts are a plausible current-affairs guesstimate (unverified).
**What the interviewer is checking:** Segmenting by vehicle type with different adoption rates, since EV share of the stock is small.
**Say this in the interview:** "Segment by vehicle type and apply an EV share to each: about 85,000 electric vehicles, mostly two-wheelers."
**Clarify first:** Registered EVs on the road, four types (two-wheelers, cars, autos, commercial/buses), Hyderabad urban, today.
**Approach:** Bottom-up by segment, because EV share varies widely.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Two-wheelers | 20 lakh (25 lakh households x 60% x 1.2 x 1.1) | as in {{Q3}} |
| EV share of two-wheelers | 3% | recent sales, small stock |
| Cars | 6 lakh (from {{Q2}}) | |
| EV share of cars | 1.5% | assumed |
| Autos | 1.3 lakh (from {{Q23}}) | |
| EV share of autos | 8% | fleet push |
| Delivery vans, e-buses, others | 5,000 | assumed |
**Calculation:**
1. Two-wheelers: 20 lakh x 3% = 60,000.
2. Cars: 6 lakh x 1.5% = 9,000.
3. Autos: 1.3 lakh x 8% = 10,400.
4. Others: 5,000.
5. Total: 60,000 + 9,000 + 10,400 + 5,000 = 84,400.
**Result:** about 85,000 (range 55,000 to 1.25 lakh).
**Sanity check:** 85,000 against about 27 lakh vehicles (20 lakh + 6 lakh + 1.3 lakh) is about 3%.
**Sensitivity:** The two-wheeler EV share: 1.5% gives 54,000; 5% gives 1.24 lakh.
**Likely follow-ups:** 1) *Charging points needed?* Assume vehicles per charger. 2) *Growth?* New EV sales per year.
**Common mistakes / traps:** One flat EV share; counting sales in one year as the stock.

### Q22 ⭐⭐⭐ 🔴 Estimate the market size for digital health insurance among young professionals in tier-2 cities in India.
**Asked at:** appears in a Dataford practice listing labelled for a fintech insurance company; the company link is the site's claim (unverified).
**What the interviewer is checking:** Funnel thinking and the distinction between TAM (total addressable market: the whole yearly spend if every possible customer bought), the reachable segment, and rupees of premium.
**Say this in the interview:** "A funnel: tier-2 population, young professionals, those willing to buy digitally, times premium: about Rs 900 crore a year, with a larger theoretical ceiling."
**Clarify first:** Young professionals means ages 22 to 35 in salaried or professional jobs; tier-2 cities defined as roughly 100 cities (about 12 crore people, assumed); market in annual premium rupees; individual policies bought online, beyond employer cover.
**Approach:** Bottom-up funnel, with segments shown.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Tier-2 population | 12 crore | assumed definition |
| Share aged 22 to 35 | 25% | |
| Of them in professional jobs | 25% | |
| Share willing to buy an individual digital policy | 15% | |
| Annual premium | Rs 8,000 | assumed |
**Calculation:**
1. Young people: 12 crore x 25% = 3 crore.
2. Young professionals: 3 crore x 25% = 75 lakh.
3. Ceiling (TAM): 75 lakh x Rs 8,000 = Rs 6,000 crore.
4. Reachable buyers: 75 lakh x 15% = 11.25 lakh.
5. Reachable market: 11.25 lakh x Rs 8,000 = Rs 900 crore.
6. A 5% share of that is Rs 45 crore.
**Result:** about Rs 900 crore a year reachable (Rs 560 to 1,350 crore with premium Rs 5,000 to 12,000; Rs 600 to 1,500 crore with willingness of 10% to 25%).
**Sanity check:** Rs 900 crore over 12 crore tier-2 residents is about Rs 75 a head a year, and 11.25 lakh policies is about one per 107 residents; modest for an emerging product. (The 15% is an input, so this is a reality check, not a second route.)
**Sensitivity:** Willingness to buy: a 10-point change moves the answer by Rs 600 crore.
**Likely follow-ups:** 1) *Which tier-2 cities first?* Those with highest professional density. 2) *Employer cover?* It lowers the reachable share.
**Common mistakes / traps:** Treating all residents as buyers; confusing TAM and what a firm can win.

### Q23 ⭐⭐ 🟢 Estimate the number of auto-rickshaws in Hyderabad.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Estimating from trips, and converting rides per auto into a fleet.
**Say this in the interview:** "Daily auto trips divided by trips per auto, adjusted for idle vehicles: about 1.3 lakh autos."
**Clarify first:** Registered passenger autos (not goods autos), Hyderabad urban, 1 crore people.
**Approach:** Top-down from trips, bottom-up check from people per auto.
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Population | 1 crore | |
| Trips per person per day | 2.5 | |
| Share of trips by auto | 5% | |
| Paid rides per auto per day | 12 | |
| Share of registered autos on road | 80% | |
| People per auto (check) | 75 | |
**Calculation:**
1. Trips: 1 crore x 2.5 = 2.5 crore a day.
2. Auto trips: 2.5 crore x 5% = 12.5 lakh.
3. Autos on road: 12.5 lakh / 12 = 1.04 lakh.
4. Registered: 1.04 lakh / 0.80 = 1.30 lakh.
5. Check: 1 crore / 75 = 1.33 lakh.
**Result:** about 1.3 lakh autos (78,000 at a 3% share; 2.1 lakh at 8%).
**Sanity check:** One auto for 75 people; an easy count at any main junction.
**Sensitivity:** Auto share of trips; 3% to 8% swings the answer from 78,000 to 2.1 lakh.
**Likely follow-ups:** 1) *App cabs' effect?* Reduces auto share. 2) *Earnings?* Rides x fare.
**Common mistakes / traps:** Forgetting idle or off-road vehicles; assuming 25 rides a day.

### Q24 ⭐⭐ 🟢 Estimate the number of biryani plates sold in Hyderabad on a Sunday.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Choosing a single-day scope with a weekend uplift and defining a plate.
**Say this in the interview:** "About 12 lakh plates, from 12% of people and from 6,000 outlets, which agree."
**Clarify first:** A plate is a full single serving; includes dine-in, takeaway and delivery, not homemade; Hyderabad urban, 1 crore people; one typical Sunday.
**Approach:** Both top-down (people) and bottom-up (outlets).
**Assumptions (all assumed / approximate, unverified):**
| Input | Value | Reason |
|---|---|---|
| Population | 1 crore | |
| Share eating restaurant or ordered biryani on Sunday | 12% | Sunday is the peak day |
| Plates per person | 1 | |
| Outlets selling biryani | 6,000 | restaurants, hotels, takeaways |
| Plates per outlet on Sunday | 200 | mix of small and large |
**Calculation:**
1. Top-down: 1 crore x 12% x 1 = 12 lakh plates.
2. Bottom-up: 6,000 x 200 = 12 lakh plates.
**Result:** about 12 lakh plates (8 to 16 lakh at 8% to 16%).
**Sanity check:** At an assumed Rs 250 a plate, that is Rs 30 crore on one Sunday, which is a big food spend but in line with the city's food culture.
**Sensitivity:** The share of people who eat biryani out on Sunday.
**Likely follow-ups:** 1) *Weekday figure?* Perhaps 40 to 50% lower. 2) *Share of delivery?* Around a third, assumed.
**Common mistakes / traps:** The two routes agreeing exactly looks suspicious; say both rest on assumptions. Not defining a plate.

### Q25 ⭐⭐ 🟢 Estimate the number of barber shops in a city of 10 lakh people.
**Asked at:** commonly asked (no company-specific report found) (barber and salon counts are a common campus-style variant, unverified).
**What the interviewer is checking:** Whether you size demand (haircuts) and divide by one shop's capacity.
**Say this in the interview:** "I will size haircuts a year and divide by what one shop can do. That gives about 1,000 barber shops, roughly 1 per 1,000 people."
**Clarify first:** Men's barber shops only, or unisex salons too? I will fix: men's shops, one mid-sized city, no home-visit barbers.
**Approach:** Bottom-up from demand (visits) divided by supply per shop, then a top-down check per 1,000 people.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 10 lakh | given |
| Males | 50% | about half |
| Men and boys who use a shop | 85% | some shave or cut at home, young kids included |
| Visits per user per year | 18 | about every 3 weeks |
| Customers per shop per day | 25 | 2 chairs, busy hours |
| Working days | 300 | weekly off, festivals |

**Calculation:**
1. Males = 10 lakh x 50% = 5 lakh.
2. Shop users = 5 lakh x 85% = 4.25 lakh.
3. Visits a year = 4.25 lakh x 18 = 76.5 lakh.
4. One shop serves 25 x 300 = 7,500 visits a year.
5. Shops = 76.5 lakh / 7,500 = about 1,020.
**Result:** About 1,000 shops (range 700 to 1,500).
**Sanity check:** Top-down: 1 shop per 1,000 people is a believable street density (about 1 per colony lane cluster).
**Sensitivity:** Customers per shop per day moves the answer most: 20 instead of 25 gives about 1,275 shops (+25%).
**Likely follow-ups:** 1) Add women's salons? Add a separate estimate on women's visits (fewer, costlier). 2) Why not count chairs? Same logic, divide demand by chair capacity.
**Common mistakes / traps:** Counting every resident as a customer; forgetting that many men cut hair at home or at a home barber; no capacity per shop.

### Q26 ⭐⭐ 🟢 Estimate the number of ATMs in Hyderabad.
**Asked at:** commonly asked (no company-specific report found) (Mu Sigma reports mention petrol stations and coffee shops, a similar count-the-outlets style; unverified).
**What the interviewer is checking:** Whether you can size outlets by density and cross-check with bank branches.
**Say this in the interview:** "I will use ATMs per lakh adults and cross-check with branches. That gives about 3,000 ATMs in Hyderabad, range 2,000 to 4,500."
**Clarify first:** City limits or the whole metro region? On-site and off-site ATMs both? I will fix: metro of about 1 crore people, all bank ATMs, cash-recycler machines counted as ATMs.
**Approach:** Top-down by density, bottom-up by branches plus stand-alone ATMs.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 1 crore | assumed, approximate |
| Adults | 75% | assumed |
| ATMs per lakh adults | 40 | assumed density for a large metro |
| Bank branches | 1,200 | assumed |
| ATMs per branch | 1.2 | on-site, some branches have 2 |
| Stand-alone ATMs | 1,500 | malls, streets, offices |

**Calculation:**
1. Adults = 1 crore x 75% = 75 lakh.
2. Top-down ATMs = 75 lakh adults x 40 ATMs per lakh adults = 3,000.
3. Branch ATMs = 1,200 x 1.2 = 1,440.
4. Total bottom-up = 1,440 + 1,500 = 2,940.
**Result:** About 3,000 ATMs (range 2,000 to 4,500).
**Sanity check:** Both routes (3,000 and 2,940) land within 10% of each other; about 1 ATM per 3,000 to 3,500 people.
**Sensitivity:** ATMs per lakh adults: 30 instead of 40 cuts the top-down answer by a quarter (to 2,250).
**Likely follow-ups:** 1) Is UPI reducing ATMs? Possibly; I would assume the count is roughly flat and use today's density, not older ratios (an assumption, unverified). 2) Which bank has most? A separate share question.
**Common mistakes / traps:** Mixing city and metro population; ignoring stand-alone ATMs; quoting a precise number with no range.

### Q27 ⭐⭐ 🟢 Estimate the number of school-going children in Hyderabad.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Whether you use age bands and an enrolment rate rather than guessing.
**Say this in the interview:** "School-going means about 5 to 17 years old and enrolled. I get about 16 lakh children."
**Clarify first:** Class 1 to 12 only (no nursery)? Private and government both? I will fix: ages 5 to 17, all school types, metro of 1 crore people.
**Approach:** Top-down by age share, cross-checked by the one-age-cohort method.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 1 crore | assumed |
| Share aged 5 to 17 | 18% | assumed, 13 age years in a young urban population |
| Enrolment | 90% | assumed; a few are out of school |

**Calculation:**
1. Children aged 5 to 17 = 1 crore x 18% = 18 lakh.
2. Enrolled = 18 lakh x 90% = 16.2 lakh.
3. Check route: one age cohort = 1 crore / 70 years = 1.4 lakh; 13 cohorts x 90% = 16.7 lakh.
**Result:** About 16 lakh children (range 14 to 19 lakh).
**Sanity check:** The cohort route gives 16.7 lakh, close to the first route. About 1 child in 6 residents is at school, believable.
**Sensitivity:** Age share: 15% instead of 18% gives 13.5 lakh (-17%).
**Likely follow-ups:** 1) Add pre-primary? Add roughly 3 age years, about +4 lakh. 2) Private share? Assume about half, a separate step.
**Common mistakes / traps:** Using 0 to 18 as school age; forgetting the enrolment rate; counting only the city boundary but using metro population.

### Q28 ⭐⭐ 🟢 Estimate the number of weddings in India in a year.
**Asked at:** commonly asked (no company-specific report found) (a wedding-industry question appears in campus guesstimate lists, unverified).
**What the interviewer is checking:** Whether you estimate from the life-cycle: how many people reach marriage age each year.
**Say this in the interview:** "Every year one age group marries, and each wedding has two people. I get about 90 lakh, close to 1 crore weddings."
**Clarify first:** First marriages only, or remarriages too? Registered or all? I will fix: all weddings, mostly first marriages, one calendar year.
**Approach:** Life-cycle (cohort) method, cross-checked by household formation.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 140 crore | assumed, approximate |
| Life span used for cohorts | 70 years | simple average |
| Share of men who ever marry | 90% | assumed |
| Household size | 4.5 | assumed |
| New households a year | 3% | assumed |

**Calculation:**
1. People per single age year = 140 crore / 70 = 2 crore; half are men, so each gender cohort is 1 crore.
2. Weddings a year = about one gender cohort x 90% = 1 crore x 0.9 = 90 lakh.
3. Check: households = 140 crore / 4.5 = 31.11 crore; new households at 3% = 93.3 lakh.
**Result:** About 90 lakh weddings a year (range 70 lakh to 1.2 crore).
**Sanity check:** Household formation gives 93.3 lakh, within about 4% of the first route.
**Sensitivity:** Share who marry and the 70-year divisor: using 65 years raises the answer by 8% (to 97 lakh).
**Likely follow-ups:** 1) Peak season? Weddings cluster in auspicious months, so the busiest month can carry 2x the average. 2) Market value? Multiply by an average spend per wedding.
**Common mistakes / traps:** Counting people instead of weddings (double counting, two people per wedding); forgetting that one cohort marries in one year.

### Q29 ⭐⭐ 🟢 Estimate the number of IT-sector employees working in Hyderabad.
HR flavour: state how you would separate employees from contractors.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Estimation from two sides, and the HR habit of separating payroll employees from contractors.
**Say this in the interview:** "Bottom-up by company size and top-down by workforce share both point to about 8 lakh IT workers, of whom roughly 85% are on payroll."
**Clarify first:** Which sectors count: software services, product firms, global capability centres (GCCs, India offices of foreign firms), BPO? I will fix: IT and GCCs, BPO excluded; HR split: payroll employees versus contractors and third-party staff.
**Approach:** Bottom-up by company tier (more reliable here), top-down by workforce share as a check.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Large firms | 50 firms x 8,000 staff | campuses of big services/product firms |
| Mid firms | 400 x 500 | assumed |
| Small firms and start-ups | 1,500 x 50 | assumed |
| GCCs | 300 x 1,000 | assumed |
| Payroll share | 85% | rest contractors, interns, vendor staff |
| Top-down: metro population | 1 crore | assumed |
| Working age 70%, in work 50%, IT share 20% |  | assumed; Hyderabad is an IT hub |

**Calculation:**
1. Large = 50 x 8,000 = 400,000; mid = 400 x 500 = 200,000; small = 1,500 x 50 = 75,000; GCCs = 300 x 1,000 = 300,000.
2. Bottom-up total = 975,000 (about 9.8 lakh).
3. Top-down: workers = 1 crore x 70% x 50% = 35 lakh; IT at 20% = 7 lakh.
4. Payroll employees = 8 lakh x 85% = 6.8 lakh; contractors about 1.2 lakh.
**Result:** About 8 lakh IT workers (range 6 to 10 lakh); about 6.8 lakh on company payroll.
**Sanity check:** The two routes (9.8 lakh and 7 lakh) agree within about 30%, acceptable for a guesstimate.
**Sensitivity:** The IT share of workers: 15% instead of 20% gives 5.3 lakh top-down (-25%).
**Likely follow-ups:** 1) How to count contractors in real data? Use payroll records for employees and vendor-invoice headcount for contractors. 2) Why the HR split matters? Cost, benefits and attrition rules differ.
**Common mistakes / traps:** Mixing employees and contractors; double counting people who work for a vendor on a client's campus; leaving out GCCs.

### Q30 ⭐⭐ 🟢 What is the difference between TAM, SAM and SOM, and which one does a market-size guesstimate usually give?
**Asked at:** commonly asked (no company-specific report found) (market sizing vocabulary expected in analyst case rounds; unverified).
**What the interviewer is checking:** Whether you know the three market layers and where a guesstimate sits.
**Say this in the interview:** "TAM is everyone who could buy, SAM is the part my product and channel can reach, SOM is what I can realistically win. A basic guesstimate gives the TAM."
**Explain simply:**
- TAM (total addressable market): the full yearly spend if every possible customer bought.
- SAM (serviceable available market): the slice of TAM you can serve given product, region and price.
- SOM (serviceable obtainable market): the share of SAM you can actually win in the near term given competitors and capacity.
- A guesstimate such as "size the market for payroll software" normally stops at TAM; the interviewer may then ask you to narrow to SAM and SOM.
**Worked mini-example (illustrative numbers):** TAM for payroll software = Rs 1,000 crore. A start-up serving only small firms in metros reaches 40%: SAM = Rs 400 crore. It can win 5% of that in year 1: SOM = Rs 20 crore. Each layer is a subset of the one before.
**Practice step:** Take any Part 2 question and write TAM, SAM and SOM beside the answer with one filter each.
**Likely follow-ups:** 1) Which is used for a revenue target? SOM. 2) Which is largest? TAM. 3) Can SAM grow? Yes, by adding regions, products or channels.
**Common mistakes / traps:** Treating TAM as revenue you will earn; filters that overlap so SAM is not a true subset; forgetting to say which layer your number is.

### Q31 ⭐⭐ 🟢 Estimate the number of mobile phone users in a city of 20 lakh people who use mobile data daily.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Funnel logic: population, then age, then device, then daily data use.
**Say this in the interview:** "I narrow the population step by step: age, smartphone, then daily data. I get about 11 lakh daily mobile-data users."
**Clarify first:** Count people, not SIM cards? What counts as daily use (any data session)? I will fix: people aged 12+, one count per person, tier-2 city.
**Approach:** Top-down funnel, cross-checked by households.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 20 lakh | given |
| Aged 12 and above | 82% | assumed |
| Smartphone owners among them | 80% | assumed |
| Use mobile data daily | 85% | assumed; many use Wi-Fi only or save data |

**Calculation:**
1. Aged 12+ = 20 lakh x 82% = 16.4 lakh.
2. Smartphone owners = 16.4 lakh x 80% = 13.1 lakh.
3. Daily data users = 13.1 lakh x 85% = 11.2 lakh.
4. Check: households = 20 lakh / 4 = 5 lakh; x 2.2 data-using phones = 11 lakh.
**Result:** About 11 lakh users (range 9 to 13 lakh), about 55% of the city.
**Sanity check:** The household route gives 11 lakh, close to the funnel.
**Sensitivity:** Smartphone share: 70% instead of 80% gives 9.8 lakh (about -12%).
**Likely follow-ups:** 1) Dual-SIM people? Count people, not SIMs. 2) Rural-edge residents? They lower the share a bit.
**Common mistakes / traps:** Counting SIM cards or connections as users; applying ownership to the whole population including infants.

### Q32 ⭐⭐ 🟢 Assume India has 140 crore people, 35% live in urban areas, and 60% of urban people use a smartphone. How many urban smartphone users are there, in crores?
(These numbers are exercise inputs, not facts.)
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Clean percentage-of-percentage arithmetic and unit handling (crore).
**Say this in the interview:** "Urban people are 35% of 140 crore, which is 49 crore; 60% of those is 29.4 crore smartphone users."
**Definition in plain words:** A chain of shares: smartphone users in towns = total people x urban share x smartphone share among urban people.
**Worked answer:**
1. Urban people = 140 x 0.35 = 49 crore.
2. Urban smartphone users = 49 x 0.60 = 29.4 crore.
3. One-line version: 140 x 0.35 x 0.60 = 29.4 crore.
**Result:** 29.4 crore urban smartphone users (these are exercise inputs, not facts).
**Check:** 35% x 60% = 21%; 21% of 140 = 29.4 crore, same answer. Sensible: it is less than the 49 crore urban people.
**Caveats:** The 60% applies to urban people only, not to all 140 crore; a person with two phones is still one user; the inputs are made up for practice.
**Likely follow-ups:** 1) Rural users if 30% of rural people have one? Rural = 91 crore x 0.30 = 27.3 crore. 2) Total? 29.4 + 27.3 = 56.7 crore.
**Common mistakes / traps:** Applying 60% to 140 crore (gives 84 crore); adding the percentages instead of multiplying; mixing lakh and crore.

### Q33 ⭐⭐ 🟢 A tea company wants to know the number of cups served by tea stalls in a district. Assume 4,000 stalls, 150 cups a day each, and stalls open 28 days a month. What is the monthly cup count in lakhs?
(These numbers are exercise inputs, not facts.)
**Asked at:** commonly asked (no company-specific report found); chai-cup sizing is a plausible interview topic per news coverage (unverified).
**What the interviewer is checking:** Multiplying a chain accurately and converting to lakhs.
**Say this in the interview:** "4,000 stalls x 150 cups x 28 days gives 16,800,000 cups, which is 168 lakh cups a month."
**Definition in plain words:** Monthly cups = number of stalls x cups per stall per day x open days in the month.
**Worked answer:**
1. Cups a day = 4,000 x 150 = 600,000 (6 lakh).
2. Cups a month = 600,000 x 28 = 16,800,000.
3. Convert: 1 lakh = 1,00,000, so 16,800,000 / 1,00,000 = 168 lakh.
**Result:** 168 lakh cups a month (1.68 crore); exercise inputs, not facts.
**Check:** Per stall per month = 150 x 28 = 4,200 cups; x 4,000 = 16,800,000. Same.
**Caveats:** Real stalls differ in size, so an average of 150 hides large and small stalls; closed days reduce the 28 days further in monsoon.
**Likely follow-ups:** 1) Value at Rs 10 a cup? 16.8 crore rupees a month. 2) Yearly at 12 months? 20.16 crore cups.
**Common mistakes / traps:** Using 30 days; slipping a zero while converting to lakhs; quoting the daily figure.

### Q34 ⭐⭐ 🟢 Estimate the number of mangoes sold in Hyderabad in one summer season.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Seasonal demand logic: households, share buying, quantity per week, weeks of season.
**Say this in the interview:** "Households buy about 2 kg a week for 12 weeks; with 80% buying that is about 19.2 crore mangoes, around 20 crore."
**Clarify first:** Fresh whole mangoes only (no juice, pulp, pickle)? Which season: April to June? I will fix: fresh fruit, 12 weeks, metro of 1 crore people.
**Approach:** Bottom-up by household, with weight cross-check per person.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Households | 25 lakh | 1 crore people / 4 |
| Households buying mangoes | 80% | assumed |
| Kg per buying household per week | 2 | assumed |
| Weeks in season | 12 | April to June |
| Average mango weight | 250 g (4 per kg) | assumed |

**Calculation:**
1. Buying households = 25 lakh x 80% = 20 lakh.
2. Kg per household per season = 2 x 12 = 24; total kg = 20 lakh x 24 = 4.8 crore kg (about 48,000 tonnes).
3. Mangoes = 4.8 crore kg x 4 = 19.2 crore fruits.
**Result:** About 19.2 crore mangoes (about 5 crore kg); range 10 to 30 crore.
**Sanity check:** Per person: 19.2 crore fruits over 1 crore people is about 19 mangoes each in a season, about 1.6 a week; believable.
**Sensitivity:** Kg per week per household: 3 instead of 2 gives 29 crore (+50%).
**Likely follow-ups:** 1) Add restaurants and juice sellers? Add about 10%. 2) Value? Multiply kg by an average price per kg.
**Common mistakes / traps:** Using the whole year; forgetting weight per mango so kg cannot become count; ignoring that some households do not buy.

### Q35 ⭐⭐ 🟢 Estimate the number of hospitals and clinics in a city of 50 lakh people.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Splitting a healthcare question into outpatient clinics and bed-based hospitals.
**Say this in the interview:** "Clinics from outpatient visits, hospitals from beds. About 1,200 clinics and 190 hospitals, so about 1,400 facilities."
**Clarify first:** Include dental, diagnostic labs, pharmacies? Nursing homes? I will fix: general and specialist clinics plus hospitals and nursing homes; labs and pharmacies excluded.
**Approach:** Demand-side for clinics (visits divided by clinic capacity); beds for hospitals.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 50 lakh | given |
| OPD (outpatient) visits per person per year | 4 | assumed |
| Visits handled by clinics | 65% | rest at hospital OPDs |
| Visits per clinic per day | 35 | one doctor, 300 days |
| Hospital beds per 1,000 people | 1.5 | assumed |
| Average beds per hospital | 40 | mix of small nursing homes and large hospitals |

**Calculation:**
1. Annual visits = 50 lakh x 4 = 2 crore.
2. Clinic visits = 2 crore x 65% = 1.3 crore.
3. One clinic = 35 x 300 = 10,500 visits; clinics = 1.3 crore / 10,500 = 1,238.
4. Beds = 50 lakh x 1.5 / 1,000 = 7,500; hospitals = 7,500 / 40 = 188.
5. Total = 1,426.
**Result:** About 1,200 clinics + 190 hospitals = about 1,400 (range 1,000 to 2,500).
**Sanity check:** Doctor check: assuming about 1 doctor per 1,000 people gives 5,000 doctors; around 1,400 sites implies 3 to 4 doctors per site, plausible for a mix of solo clinics and hospitals.
**Sensitivity:** Visits per clinic per day: 25 instead of 35 gives about 1,730 clinics (+40%).
**Likely follow-ups:** 1) Add labs and pharmacies? Separate estimate, usually more outlets. 2) Government versus private? Split by share of visits.
**Common mistakes / traps:** Mixing clinics and hospitals into one capacity number; ignoring that hospitals also run outpatient clinics.

### Q36 ⭐⭐ 🟢 Estimate the number of government school teachers in a district of 20 lakh people.
HR flavour: headcount from population.
**Asked at:** commonly asked (no company-specific report found) (HR headcount flavour).
**What the interviewer is checking:** Whether you build a headcount from population using a pupil-teacher ratio.
**Say this in the interview:** "Children, then government school share, then pupil-teacher ratio. About 6,700 teachers are needed, about 6,000 actually in position."
**Clarify first:** Class 1 to 12? Do you count sanctioned posts or people in position? I will fix: class 1 to 12, teaching staff only, needed headcount, then adjust for vacancies.
**Approach:** Top-down from children and pupil-teacher ratio (PTR).
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 20 lakh | given |
| Share aged 5 to 17 | 20% | assumed |
| Enrolled in government schools | 50% | assumed |
| Pupils per teacher (PTR) | 30 | assumed typical target |
| Vacancy | 10% | assumed gap between needed and in position |

**Calculation:**
1. Children = 20 lakh x 20% = 4 lakh.
2. In government schools = 4 lakh x 50% = 2 lakh.
3. Teachers needed = 200,000 / 30 = 6,667.
4. In position at 10% vacancy = 6,667 x 0.9 = 6,000.
**Result:** About 6,667 teachers needed (range 5,000 to 9,000); about 6,000 in position.
**Sanity check:** 300 residents per teacher; believable for a district (about 1 teacher per 300 residents).
**Sensitivity:** Government share: 35% instead of 50% gives about 4,700 (-30%).
**Likely follow-ups:** 1) How would you check actual headcount? HR records: sanctioned versus filled posts. 2) Rural districts? PTR is lower, so more teachers per child.
**Common mistakes / traps:** Using all residents as pupils; mixing sanctioned posts with people in position; forgetting non-teaching staff are excluded.

### Q37 ⭐⭐ 🟡 Estimate the number of data analysts employed in India.
HR flavour: state which job titles you will count as data analysts.
**Asked at:** commonly asked (no company-specific report found) (Mu Sigma and Fractal rounds report guesstimates; no analyst-count report found; unverified).
**What the interviewer is checking:** Whether you define the role first and then size by sector.
**Say this in the interview:** "I fix the job titles first, then count by sector. I get about 5 lakh data analysts."
**Clarify first:** Which titles count? HR flavour: I will count data analyst, business analyst (data-heavy), BI/reporting analyst, people-analytics analyst; exclude data scientists, engineers and Excel-only clerks.
**Approach:** Top-down by sector employment times analyst share.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| IT-BPM and GCC employees | 50 lakh | assumed |
| Analyst share there | 5% | assumed |
| Other white-collar (banks, retail, telecom, e-commerce, health) | 1.5 crore | assumed |
| Analyst share there | 1.5% | assumed |
| Small firms and consultancies | 50,000 | assumed, one analyst each |

**Calculation:**
1. IT and GCC = 50 lakh x 5% = 2.5 lakh.
2. Other sectors = 1.5 crore x 1.5% = 2.25 lakh.
3. Small firms = 50,000.
4. Total = 2.5 lakh + 2.25 lakh + 50,000 = 5.25 lakh.
**Result:** About 5 lakh data analysts (range 3 to 8 lakh).
**Sanity check:** 5.25 lakh analysts over about 2 crore white-collar workers (50 lakh + 1.5 crore) is roughly 1 analyst in 38 (about 2.6%); plausible but a reality check, not a second route.
**Sensitivity:** Analyst share in non-IT sectors: 1% instead of 1.5% lowers the total to 4.5 lakh (about -14%).
**Likely follow-ups:** 1) Include data scientists? State separately; they are fewer. 2) How to verify? Job-portal posting counts or HRIS titles.
**Common mistakes / traps:** Not defining the title; mixing data analysts with data engineers; skipping non-IT employers.

### Q38 ⭐⭐ 🟡 Estimate the annual market for corporate payroll software in India.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Choosing between per-employee and per-firm pricing and reconciling both.
**Say this in the interview:** "Employees on paid payroll software times a monthly price per employee gives about Rs 1,728 crore a year; a firm-tier build gives Rs 1,850 crore. I would say about Rs 1,800 crore."
**Clarify first:** Standalone payroll software or full HR suites? Only paid software (not Excel)? I will fix: payroll modules priced separately, paid licences, organised-sector employers.
**Approach:** Two routes: per employee and per firm tier (this is TAM, the whole yearly spend).
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Organised-sector salaried employees | 6 crore | assumed |
| On paid payroll software | 40% | assumed; rest use Excel or in-house ERP |
| Price per employee per month | Rs 60 | assumed blend |
| Large firms | 5,000 x Rs 10 lakh | assumed |
| Mid firms | 50,000 x Rs 1.5 lakh | assumed |
| Small firms | 3 lakh x Rs 20,000 | assumed |

**Calculation:**
1. Paid employees = 6 crore x 40% = 2.4 crore.
2. Spend = 2.4 crore x Rs 60 x 12 = Rs 1,728 crore.
3. Firm route: large = Rs 500 crore; mid = Rs 750 crore; small = Rs 600 crore; total Rs 1,850 crore.
**Result:** About Rs 1,800 crore a year (range Rs 1,000 to 3,000 crore); a TAM figure.
**Sanity check:** The two routes (Rs 1,728 and Rs 1,850 crore) are within 10%.
**Sensitivity:** Price per employee per month: Rs 40 instead of 60 gives about Rs 1,150 crore (-33%).
**Likely follow-ups:** 1) SAM for a start-up? Say small firms only: Rs 600 crore. 2) Growth driver? Labour-code compliance and formalisation.
**Common mistakes / traps:** Counting only large firms; mixing software spend with payroll service-bureau fees; using prices of full HR suites.

### Q39 ⭐⭐ 🟡 Estimate the market size for school uniforms in Hyderabad in a year.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Reusing a population base (school children) and applying sets and price.
**Say this in the interview:** "About 16 lakh school children; most wear uniforms, 2 sets a year at Rs 900. That is about Rs 245 crore."
**Clarify first:** Only stitched cloth and sets, or shoes, ties and bags too? Free government supply counted? I will fix: shirt-and-bottom sets and sports T-shirts, retail value, free supply excluded where schools give them.
**Approach:** Bottom-up: children x uniform share x sets x price.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| School children | 16 lakh | from {{Q27}}, rounded down |
| Buying uniforms themselves | 85% | rest get free supply or no uniform |
| Sets a year | 2 | growth and wear |
| Price per set | Rs 900 | assumed |

**Calculation:**
1. Buyers = 16 lakh x 85% = 13.6 lakh.
2. Sets = 13.6 lakh x 2 = 27.2 lakh.
3. Value = 27.2 lakh x Rs 900 = Rs 245 crore.
**Result:** About Rs 245 crore a year (range Rs 150 to 350 crore).
**Sanity check:** Per child spend = Rs 1,530 a year; believable for a middle-income city.
**Sensitivity:** Price per set: Rs 700 instead of 900 gives Rs 190 crore (-22%).
**Likely follow-ups:** 1) Add accessories? Add 10 to 20%. 2) Who buys? Mostly through school tie-ups, so a few vendors hold large shares.
**Common mistakes / traps:** Using a different child count than your earlier answer; counting private and free-supplied children alike.

### Q40 ⭐⭐ 🟡 Estimate the number of used cars sold in Hyderabad in a year.
**Asked at:** commonly asked (no company-specific report found) (a related cars-in-a-city question is a reported classic, unverified).
**What the interviewer is checking:** Stock-and-flow thinking: cars owned, then how often they change hands.
**Say this in the interview:** "Cars in the city divided by how long an owner keeps a car gives sales a year. About 1 lakh used cars."
**Clarify first:** Count transactions (ownership transfers) or only dealer sales? I will fix: all ownership transfers of cars, no scooters or commercial vehicles.
**Approach:** Stock divided by holding period, cross-checked by used-to-new ratio.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Cars in Hyderabad | 6 lakh | from {{Q2}}, so answers stay consistent |
| Years before the car is sold on | 5 | assumed |
| New car life | 10 years | assumed |
| Used-to-new ratio | 1.5 | assumed |

**Calculation:**
1. Cars = 6 lakh (from {{Q2}}).
2. Used sales = 6 lakh / 5 = 1.2 lakh.
3. Check: new sales = 6 lakh / 10 = 60,000; x 1.5 = 90,000.
**Result:** About 1 lakh used cars (range 70,000 to 1.3 lakh).
**Sanity check:** The routes give 1.2 lakh and 0.9 lakh; they bracket about 1 lakh.
**Sensitivity:** Holding period: 7 years instead of 5 gives about 86,000 (-29%).
**Likely follow-ups:** 1) Value? Multiply by an average price per car. 2) Online share? A separate assumption.
**Common mistakes / traps:** Using new-car sales as used sales; forgetting multi-owner chains; counting only dealer deals.

### Q41 ⭐⭐ 🟡 Estimate the annual market for electric two-wheelers in India in units.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Top-down market and penetration, with a realism check per month.
**Say this in the interview:** "About 2.1 crore two-wheelers sell a year; at about 6.5% electric that is roughly 14 lakh units."
**Clarify first:** Only scooters and bikes, not e-cycles or e-3-wheelers? New sales a year (not stock)? I will fix: new e-scooters and e-motorcycles, one financial year.
**Approach:** Top-down: total two-wheeler sales times EV share; second route by month.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| All new two-wheelers sold a year | 2.1 crore | rounded from FY2026 registration data (dealer federation FADA, as reported) |
| EV share of sales | 6.5% | the FY2026 share as reported |
| Low and high share | 5% to 8% | scenarios for the next year |

**Calculation:**
1. Total sales = 210 lakh.
2. EVs = 210 lakh x 6.5% = 13.65 lakh units.
3. Per month = about 1.14 lakh; per day = about 3,740.
4. Range: 5% = 10.5 lakh; 8% = 16.8 lakh.
**Result:** About 14 lakh units a year (range 10 to 17 lakh). Reported FY2026 electric two-wheeler registrations were about 14 lakh, so quote the year with the figure.
**Sanity check:** About 1.14 lakh a month across all states and brands, around 5 per district per day if India has about 750 districts (assumed); reasonable.
**Sensitivity:** EV share: each 1 point is about 2.1 lakh units; 6.5% to 8% moves the answer by about 23%.
**Likely follow-ups:** 1) Include e-3-wheelers? Separate segment. 2) Subsidies? They shift the share up or down; state the assumption.
**Common mistakes / traps:** Using the stock of vehicles instead of annual sales; ignoring the fast-changing EV share; claiming a precise figure.

### Q42 ⭐⭐ 🟡 Estimate the number of gym members in Bengaluru.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Funnel by age and a supply-side cross-check by gym count.
**Say this in the interview:** "About 58 lakh people aged 18 to 45, and about 6% have a gym membership: about 3.5 lakh. Counting gyms gives 4.5 lakh."
**Clarify first:** Active members or all who ever signed up? Chains and local gyms both? I will fix: paying members active this year, all types.
**Approach:** Demand-side funnel and supply-side (gyms x members).
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 1.3 crore | assumed, same as {{Q3}} and {{Q4}} |
| Aged 18 to 45 | 45% | assumed |
| Gym members among them | 6% | assumed |
| Gyms in the city | 3,000 | assumed |
| Active members per gym | 150 | assumed |

**Calculation:**
1. Adults 18 to 45 = 1.3 crore x 45% = 58.5 lakh.
2. Members = 58.5 lakh x 6% = 3.5 lakh.
3. Supply route: 3,000 x 150 = 4.5 lakh.
**Result:** About 4 lakh members (range 3 to 5 lakh).
**Sanity check:** Demand 3.5 lakh versus supply 4.5 lakh: within about 30%.
**Sensitivity:** Membership share: 4% instead of 6% gives 2.3 lakh (-33%).
**Likely follow-ups:** 1) HR angle? Corporate wellness tie-ups raise it. 2) Seasonality? January peak, many lapse by March.
**Common mistakes / traps:** Counting sign-ups as active members; applying membership rate to the full population.

### Q43 ⭐⭐ 🟡 Estimate the daily milk consumption of Hyderabad in litres.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Per-capita consumption and a household cross-check.
**Say this in the interview:** "About 250 ml per person a day, including tea, curd base and sweets. That is about 25 lakh litres a day."
**Clarify first:** Packet milk only, or all milk including curd and sweets? I will fix: milk equivalent for homes and tea stalls.
**Approach:** Per-capita top-down; per-household bottom-up as a check.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 1 crore | assumed |
| Milk per person per day | 250 ml | assumed, milk equivalent |
| Households | 25 lakh | assumed |
| Litres per household per day | 1 | assumed |

**Calculation:**
1. Daily litres = 1 crore x 0.25 = 2,500,000 litres (25 lakh litres).
2. Check: households = 25 lakh; x 1 litre = 25 lakh litres.
**Result:** About 25 lakh litres a day (range 18 to 35 lakh).
**Sanity check:** A rule of thumb of about 1 litre per household per day matches the first route.
**Sensitivity:** Per person: 200 ml instead of 250 ml gives 20 lakh litres (-20%).
**Likely follow-ups:** 1) Peak? Tea-shop demand is early morning. 2) Value? Multiply by Rs 60 per litre, about Rs 15 crore a day.
**Common mistakes / traps:** Quoting millilitres per head without converting to litres; omitting tea stalls; double counting curd and milk.

### Q44 ⭐⭐ 🟡 Estimate the annual LPG cylinder demand of Hyderabad.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Households with LPG times cylinders a year, plus a commercial layer.
**Say this in the interview:** "About 22 lakh households use LPG at about 7 cylinders a year: about 1.6 crore domestic cylinders, plus about 8 lakh commercial."
**Clarify first:** Domestic 14.2 kg cylinders only, or commercial too? I will fix: domestic as the main figure, commercial added separately.
**Approach:** Bottom-up by household; mass cross-check.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Households | 25 lakh | assumed |
| Using LPG | 90% | assumed |
| Cylinders a year (14.2 kg, assumed standard domestic size) | 7 | assumed |
| Commercial users | 20,000 | restaurants, hotels |
| Commercial cylinders a year each | 40 | 19 kg, assumed |

**Calculation:**
1. LPG households = 25 lakh x 90% = 22.5 lakh.
2. Domestic cylinders = 22.5 lakh x 7 = 1.57 crore.
3. Mass = 1.57 crore x 14.2 kg = 223,650 tonnes.
4. Commercial = 20,000 x 40 = 8 lakh cylinders.
**Result:** About 1.6 crore domestic cylinders plus 8 lakh commercial (range 1.2 to 2 crore domestic).
**Sanity check:** About 8.3 kg per household per month (2.1 kg per person), believable for an urban family.
**Sensitivity:** Cylinders per household: 6 instead of 7 gives 1.35 crore (-14%).
**Likely follow-ups:** 1) PNG (piped gas) effect? Lowers the LPG share in new areas. 2) Value? Multiply by a subsidised or market price.
**Common mistakes / traps:** Mixing 14.2 kg and 19 kg cylinders; assuming all households use LPG.

### Q45 ⭐⭐ 🟡 Estimate the annual market for corporate health check-ups in Hyderabad.
HR flavour: employer-paid annual check-ups for salaried staff.
**Asked at:** commonly asked (no company-specific report found) (HR flavour: employer-paid check-ups).
**What the interviewer is checking:** Combining workforce size, employer offering rate, uptake and price.
**Say this in the interview:** "About 3.6 lakh employees get an annual employer-paid check-up at Rs 2,500, so about Rs 90 crore."
**Clarify first:** Only employer-paid, not self-paid? Which eligibility (age 30+ or all)? I will fix: salaried staff of employers who pay, one check-up a year.
**Approach:** Bottom-up by workforce segment: IT and others.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Salaried workforce | 20 lakh | assumed |
| IT employees among them | 8 lakh | from {{Q29}} |
| IT employers offering check-ups | 60% | assumed |
| Uptake | 50% | assumed |
| Other employers offering | 25% | assumed |
| Uptake there | 40% | assumed |
| Average package price | Rs 2,500 | assumed |

**Calculation:**
1. IT check-ups = 8 lakh x 60% x 50% = 2.4 lakh.
2. Others = 12 lakh x 25% x 40% = 1.2 lakh.
3. Total check-ups = 3.6 lakh.
4. Market = 3.6 lakh x Rs 2,500 = Rs 90 crore.
**Result:** About Rs 90 crore a year (range Rs 50 to 150 crore).
**Sanity check:** Per covered employee in a company that offers: about Rs 1,154 per head per year; believable HR benefit cost.
**Sensitivity:** Uptake: 35% instead of 50% in IT lowers the total by about 20%.
**Likely follow-ups:** 1) HR lever? Raise uptake with paid time off and slots. 2) Package mix? Executive packages cost more.
**Common mistakes / traps:** Assuming every employee takes a check-up; mixing employer-paid with self-paid; ignoring uptake.

### Q46 ⭐⭐ 🟡 Estimate the market size of quick-commerce in Hyderabad in rupees per year.
**Asked at:** commonly asked (no company-specific report found) (a similar grocery-delivery market question appears on a practice platform, unverified).
**What the interviewer is checking:** Active users, order frequency and average order value, with a per-store check.
**Say this in the interview:** "About 5 lakh active households order 6 times a month at Rs 450: about Rs 1,620 crore a year."
**Clarify first:** Gross merchandise value (GMV, the total value of orders placed) or company revenue? Food delivery excluded? I will fix: GMV of grocery and essentials, dark-store apps.
**Approach:** Demand-side by active households; supply-side check per store.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Households | 25 lakh | assumed |
| Active quick-commerce households | 20% | assumed |
| Orders per month | 6 | assumed |
| Average order value | Rs 450 | assumed |
| Dark stores (check) | 150 | assumed |

**Calculation:**
1. Active households = 25 lakh x 20% = 5 lakh.
2. Orders a year = 5 lakh x 6 x 12 = 3.6 crore.
3. Value = 3.6 crore x Rs 450 = Rs 1,620 crore.
4. Per day = 98,630 orders; at 150 stores, 658 per store.
**Result:** About Rs 1,620 crore a year (range Rs 800 to 3,000 crore).
**Sanity check:** About 658 orders per store per day at an assumed 150 stores; I would call that plausible for a busy dark store (unverified).
**Sensitivity:** Active share: 15% instead of 20% gives about Rs 1,215 crore (-25%).
**Likely follow-ups:** 1) GMV versus revenue? Revenue is the platform's cut, a fraction of GMV. 2) Growth? Raise active share and frequency.
**Common mistakes / traps:** Counting all households as users; mixing GMV with revenue.

### Q47 ⭐⭐ 🟡 Estimate the annual market for online tutoring for Class 10 students in India.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Funnel logic and unit pricing for an education market.
**Say this in the interview:** "About 1.8 crore Class 10 students; those with devices and who pay for online tutoring are about 8.64 lakh. At Rs 15,000 a year, about Rs 1,296 crore."
**Clarify first:** Live tutoring or recorded courses? Board-exam prep only? I will fix: paid online tutoring for Class 10, one academic year.
**Approach:** Top-down funnel.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Class 10 students | 1.8 crore | assumed |
| With a device and good internet | 40% | assumed |
| Pay for online tutoring | 12% | assumed |
| Annual fee | Rs 15,000 | assumed |

**Calculation:**
1. With access = 1.8 crore x 40% = 72 lakh.
2. Paying = 72 lakh x 12% = 8.64 lakh.
3. Market = 8.64 lakh x Rs 15,000 = Rs 1,296 crore.
**Result:** About Rs 1,296 crore a year (range Rs 600 to 2,500 crore).
**Sanity check:** Per Class 10 student overall: Rs 720, small versus the typical tuition spend.
**Sensitivity:** Paying share: 8% instead of 12% gives about Rs 860 crore (-33%).
**Likely follow-ups:** 1) SAM? English-medium urban students. 2) Free apps? Lower paying share.
**Common mistakes / traps:** Using all Class 9 to 12 students; forgetting the paying filter.

### Q48 ⭐⭐ 🟡 Estimate the number of credit cards in use in India.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Splitting urban and rural, then holders and cards per holder.
**Say this in the interview:** "Unique holders are about 5.07 crore; at 1.8 cards each that is about 9.1 crore cards."
**Clarify first:** Active cards only? Credit cards only (not debit)? I will fix: cards in use, credit only.
**Approach:** Top-down by urban and rural adults, then multiply by cards per holder.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 140 crore | assumed |
| Adults 18+ | 70% | assumed |
| Urban share | 35% | assumed |
| Urban holders | 12% | assumed |
| Rural holders | 1.5% | assumed |
| Cards per holder | 1.8 | assumed |

**Calculation:**
1. Adults = 140 crore x 70% = 98 crore.
2. Urban adults = 34.3 crore; rural = 63.7 crore.
3. Holders = 34.3 crore x 12% + 63.7 crore x 1.5% = 5.07 crore.
4. Cards = 5.07 crore x 1.8 = 9.13 crore.
**Result:** About 9.1 crore credit cards in use (range 6 to 13 crore).
**Sanity check:** About 9 cards per 100 adults; believable. Reports based on RBI data put cards outstanding at about 12 crore in 2026, so this estimate is about a quarter low. With 16% urban holders instead of 12% it becomes about 11.6 crore; say which input you would raise and why.
**Sensitivity:** Cards per holder: 2.2 instead of 1.8 gives 11 crore (+22%).
**Likely follow-ups:** 1) Dormant cards? Exclude them. 2) Debit cards? Separate, far more.
**Common mistakes / traps:** Mixing holders with cards; counting debit cards; applying one share nationally.

### Q49 ⭐⭐ 🟡 Estimate the number of laptops a company with 5,000 employees will buy in a year.
HR flavour: consider replacement cycle, new hires and attrition.
**Asked at:** commonly asked (no company-specific report found); an HR-flavoured headcount variant, judgement not a reported question.
**What the interviewer is checking:** Whether you split demand into refresh, growth and churn instead of one lump guess.
**Say this in the interview:** "I will count laptops needed for refresh, for net new hires, for leavers' replacements and for damage or loss. My answer is about 1,850 laptops, range 1,400 to 2,400."
**Clarify first:** Is it a services company where almost everyone has a laptop? Do we count only company-bought devices (not BYOD, bring your own device)? Is headcount growing? I fix: IT-type company, all new devices bought, one year.
**Approach:** Bottom-up by reason for purchase, because HR data (attrition, hiring) drives each piece.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Employees with a laptop | 90% = 4,500 | some desk or shop-floor roles have none |
| Refresh cycle | 4 years | typical corporate policy |
| Headcount growth | 10% a year | moderate growth |
| Attrition | 15% a year | common for services firms |
| Leaver laptops not reusable (too old) | 25% | returned devices mostly recycled to new joiners |
| Damage or loss | 2% of fleet | spares |

**Calculation:**
1. Refresh: 4,500 / 4 = 1,125.
2. Net new hires from growth: 5,000 x 10% x 90% = 450.
3. Replacement hires: 5,000 x 15% = 750 leavers; only 25% of their laptops cannot be reissued, so 750 x 25% = about 188 new purchases.
4. Damage and loss: 4,500 x 2% = 90.
5. Total = 1,125 + 450 + 188 + 90 = about 1,853.

**Result:** about 1,850 laptops a year (rounded), range 1,400 to 2,400; roughly 0.37 per employee.
**Sanity check:** A pure steady-state refresh would be 4,500 / 4 = 1,125 (0.25 per head); growth and churn add about 65%, plausible for a growing firm.
**Sensitivity:** Refresh cycle moves it most: 3 years gives 1,500 refresh (total about 2,230); 5 years gives 900 (total about 1,630).
**Likely follow-ups:** 1) *What if remote hiring rises?* Reissue rate falls, so purchases rise. 2) *Which HR data do you ask for?* Hiring plan and attrition by month.
**Common mistakes / traps:** Counting every leaver as a new purchase; forgetting growth hires; ignoring the replacement cycle.

### Q50 ⭐⭐ 🟡 Estimate the annual market for mobile phone repair in Bengaluru in rupees.
**Asked at:** commonly asked (no company-specific report found); a smartphones-in-a-city style question appears on practice platforms (unverified).
**What the interviewer is checking:** Whether you build users x repair rate x ticket size and state the scope.
**Say this in the interview:** "Smartphones in the city, times the share repaired each year, times average bill. I land near Rs 270 crore a year, range Rs 180 to 400 crore."
**Clarify first:** Include both authorised and roadside shops? Only smartphones? Repairs only, not accessories? I fix: smartphones, all repair channels, paid repairs, one year.
**Approach:** Bottom-up from users, because repairs scale with phones in use.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Residents | 1.3 crore | same Bengaluru base as {{Q3}} and {{Q4}} |
| Smartphone owners | 70% = 91 lakh | adults and teens |
| Phones repaired per year | 25% | screens, batteries, charging ports |
| Average bill | Rs 1,200 | mix of Rs 300 minor jobs and Rs 2,500+ screens |

**Calculation:**
1. Smartphones: 130 lakh x 70% = 91 lakh.
2. Repairs per year: 91 lakh x 25% = 22.75 lakh.
3. Value: 22.75 lakh x Rs 1,200 = Rs 273 crore.

**Result:** about Rs 270 crore a year (range Rs 180 to 400 crore).
**Sanity check:** Rs 1,200 x 25% = Rs 300 per phone per year, about 2% of an assumed Rs 15,000 phone, believable.
**Sensitivity:** Repair rate: 15% gives Rs 164 crore, 35% gives Rs 382 crore.
**Likely follow-ups:** 1) *How would you split by channel?* Assume shares (e.g. roadside 70%) and mark them as guesses. 2) *Effect of rising phone prices?* Higher ticket, same rate.
**Common mistakes / traps:** Using the whole population, not phone owners; mixing monthly and yearly rates; no scope on accessories.

### Q51 ⭐⭐ 🟡 Assume an online grocery app has 8 lakh monthly users in a city, 40% order in a month, and an ordering user places 3 orders at Rs 600 each. What is the monthly gross order value in crores?
(These numbers are exercise inputs, not facts.)
**Asked at:** an online-grocery market question is listed on a practice platform as a Tredence business analytics practice item (search summary only, unverified); this version with inline numbers is an exercise.
**What the interviewer is checking:** Clean unit handling (lakh, crore) and a funnel chain.
**Say this in the interview:** "Users who order, times orders, times basket value. That is Rs 57.6 crore of gross order value a month."
**Definition in plain words:** Gross order value (GOV) is the total value of all orders placed before discounts, cancellations or returns are removed. Formula: GOV = ordering users x orders per user x average order value.
**Worked answer:**
1. Ordering users = 8 lakh x 40% = 3.2 lakh.
2. Orders = 3.2 lakh x 3 = 9.6 lakh.
3. GOV = 9.6 lakh x Rs 600 = Rs 57.6 crore (1 crore = 100 lakh; 9.6 lakh x Rs 600 = Rs 5,760 lakh = Rs 57.6 crore).

**Result:** 3.2 lakh ordering users, 9.6 lakh orders, Rs 57.6 crore a month.
**Check:** Per monthly user: 57.6 crore / 8 lakh = Rs 720 per user per month, which equals 40% x 3 x 600. Edge test: at 30% ordering, Rs 43.2 crore; at 50%, Rs 72 crore.
**Caveats:** GOV is not revenue (the app keeps only a margin or fee); "3 orders" is an average among orderers; "monthly users" may mean app opens, not buyers.
**Likely follow-ups:** 1) *Annual?* Rs 57.6 crore x 12 = Rs 691 crore, ignoring seasonality. 2) *Which lever matters?* All three multiply, so a 10% gain in any one raises GOV 10%.
**Common mistakes / traps:** Treating 40% as 40 lakh; lakh to crore slips; applying 3 orders to all 8 lakh users.

### Q52 ⭐⭐ 🟡 A bottom-up estimate of cars in Hyderabad gives 5.5 lakh. A friend says a top-down check using 70 cars per 1,000 people and a population of 1 crore gives 7 lakh. How do you reconcile the two numbers?
(These numbers are exercise inputs, not facts.)
**Asked at:** commonly asked (no company-specific report found); "cars in a city" is a reported classic style, and the reconciliation step is a standard sanity-check question.
**What the interviewer is checking:** Whether you hunt for the assumption that differs instead of averaging blindly.
**Say this in the interview:** "The arithmetic checks out; the gap is 1.5 lakh, about 27% above bottom-up. I would find which input differs, then present a range of 5.5 to 7 lakh with a point estimate near 6 lakh."
**Explain simply:**
- Check the maths first: 70 per 1,000 x 1 crore = 7 lakh. Correct. Bottom-up implies 55 cars per 1,000 people, or the top-down ratio would need a population of 78.6 lakh to give 5.5 lakh.
- Likely causes, in order: (a) population scope (city limits vs urban region); (b) ownership rate taken from a larger area, so it may overstate the city; (c) bottom-up missed company, taxi and rental cars, or second cars; (d) on-road vs registered cars (old registrations still on record).
- Ask which side is easier to defend. Fix the scope on both, rerun, and see how much of the gap closes.
- If gap remains, report both as low and high cases; a midpoint is 6.25 lakh, so "about 6 lakh, range 5.5 to 7".

**Worked mini-example:** If the 1 crore includes 15 lakh people in outer areas with only 40 cars per 1,000, top-down becomes 85 lakh x 70/1,000 + 15 lakh x 40/1,000 = 5.95 + 0.6 = 6.55 lakh, closing about a third of the gap (1.5 lakh down to 1.05 lakh; illustrative split). Adding commercial cars to the bottom-up (about 6 lakh, see {{Q2}}) would close more.
**Practice step:** Write two sentences stating each estimate's scope before comparing numbers.
**Likely follow-ups:** 1) *Why not just average?* It hides the cause; a range with reasons is more useful. 2) *Which number do you trust?* The one whose inputs you can verify.
**Common mistakes / traps:** Picking the number you built; ignoring scope mismatch; not checking the arithmetic.

### Q53 ⭐⭐ 🟡 How do you size a market when you can only estimate the number of potential customers and not their spending?
**Asked at:** commonly asked (no company-specific report found); a method question.
**What the interviewer is checking:** Whether you can borrow a price from somewhere defensible.
**Say this in the interview:** "I size customers first, then get spend from a proxy: a similar product's price, what they pay now for the problem, or a willingness-to-pay survey, and present a low-base-high range."
**Explain simply:**
- Market value = customers x adoption share x spend per customer per year.
- Ways to get spend: (1) analogue, the price of a similar product or service; (2) current spend on the substitute, since people rarely pay more than they pay now; (3) value created (cost saved or revenue gained) and a fair share of it, say 10 to 20%; (4) a quick survey or price-ladder test with a sample.
- Give three scenarios and say which input you would verify first.

**Worked mini-example:** 2 lakh small shops; 30% adopt a billing app = 60,000. At Rs 500 a month: 60,000 x 6,000 = Rs 36 crore a year. At Rs 300: Rs 21.6 crore; at Rs 800: Rs 57.6 crore. Range Rs 22 to 58 crore (all inputs assumed).
**Practice step:** Pick a service and find three price anchors for it.
**Likely follow-ups:** 1) *Free product?* Size advertising or paid upgrade revenue instead. 2) *Which assumption matters most?* Price and adoption multiply, so test both.
**Common mistakes / traps:** Reporting only customers; using price of premium brands for all; ignoring adoption share.

### Q54 ⭐⭐ 🟡 How do you adjust a market-size estimate for seasonality, such as festival months?
**Asked at:** commonly asked (no company-specific report found); a method question.
**What the interviewer is checking:** Whether you avoid multiplying one month by 12.
**Say this in the interview:** "I split the year into peak and normal months with a seasonal index, then add them, instead of scaling one month by 12."
**Explain simply:**
- A seasonal index is a month's sales divided by the normal month. A festival month at 1.5 means 50% above normal.
- Steps: estimate a normal month; set an index for each month group; annual = normal month x sum of indices.
- If your data is from a festival month, divide by its index to find the normal month first.
- Say what the festival does: more volume, higher basket, or just shifting demand (pull-forward) from the next month.

**Worked mini-example:** Normal month Rs 100 crore; two festival months at 1.5 = 150. Annual = 10 x 100 + 2 x 150 = Rs 1,300 crore. Naive 12 x 150 = 1,800 (38% too high); naive 12 x 100 = 1,200 (about 8% too low). Illustrative numbers.
**Practice step:** Take any monthly sales or attendance series and compute each month divided by the yearly average.
**Likely follow-ups:** 1) *Festival dates move?* Use a festival-based window, not calendar months. 2) *HR example?* Hiring and attendance dips around festivals.
**Common mistakes / traps:** Annualising a peak month; forgetting the post-festival dip; one index for all categories (sweets and cement differ).

### Q55 ⭐⭐ 🟡 How do you decide whether a guesstimate should be in units, rupees or users, and how do you convert between them?
**Asked at:** commonly asked (no company-specific report found); a method question.
**What the interviewer is checking:** Whether you match the unit to the decision being made.
**Say this in the interview:** "I ask what decision this feeds: capacity needs units, revenue needs rupees, reach needs users. Then I convert with frequency and price."
**Explain simply:**
- Users: how many people touch the product (reach, market penetration).
- Units: how many items move (stock, factories, deliveries).
- Rupees: what the market is worth (revenue, pricing, investor view).
- Conversion chain: users x units per user per period = units; units x price per unit = rupees. Reverse by dividing.
- State the period (day, month, year) with every unit.

**Worked mini-example:** 20 lakh users x 2 packs a month x 12 months = 4.8 crore packs a year; x Rs 40 = Rs 192 crore. If the average price is 25% higher (Rs 50), Rs 240 crore. Illustrative numbers.
**Practice step:** Rewrite any estimate you have done in all three units.
**Likely follow-ups:** 1) *When is it wrong to convert?* When price varies a lot across segments; convert by segment. 2) *Retail or manufacturer price?* Say which one.
**Common mistakes / traps:** Mixing users and customers; mixing per-month and per-year; mixing retail price with ex-factory price.

### Q56 ⭐⭐ 🟡 Estimate the annual market for packaged snacks in Hyderabad.
**Asked at:** commonly asked (no company-specific report found); snack and FMCG market sizing is a common style.
**What the interviewer is checking:** Scope definition and a consumer-by-consumer build with a second route.
**Say this in the interview:** "I will size chips, namkeen and similar packaged snacks, bottom-up from consumers. I get about Rs 1,450 crore a year, range Rs 1,000 to 2,000 crore."
**Clarify first:** Which products (chips, namkeen, extruded, popcorn; not biscuits, chocolates or loose street snacks)? Retail value or manufacturer sales? Fix: packaged snacks, retail value, city of about 1 crore people.
**Approach:** Bottom-up by consumers, cross-checked with households.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 1 crore | city plus fringe |
| Packaged snack consumers | 80% = 80 lakh | most people, excluding infants and some elderly |
| Packs per month per consumer | 10 | small Rs 10 to 20 packs, a few a week |
| Average price per pack | Rs 15 | mostly small packs |

**Calculation:**
1. Consumers = 1 crore x 80% = 80 lakh.
2. Packs a month = 80 lakh x 10 = 8 crore.
3. Value a month = 8 crore x Rs 15 = Rs 120 crore.
4. Annual = 120 x 12 = Rs 1,440 crore.

**Result:** about Rs 1,450 crore a year (range Rs 1,000 to 2,000 crore).
**Sanity check:** Reality check per household: Rs 1,440 crore / 25 lakh households = Rs 480 a month (about Rs 16 a day), plausible for packaged snacks; Rs 300 a month would give about Rs 900 crore. (Same total by construction, so this tests plausibility, not a new route.)
**Sensitivity:** Packs per month: 7 gives about Rs 1,010 crore, 14 gives about Rs 2,020 crore; price moves it equally.
**Likely follow-ups:** 1) *Add festivals?* Apply a seasonal index. 2) *Share of a brand?* Multiply by an assumed share.
**Common mistakes / traps:** Including biscuits without saying; counting pack price as per-kg price; using all 1 crore as consumers.

### Q57 ⭐⭐ 🟡 Estimate the number of Hyderabad residents who use UPI for at least one payment a day.
**Asked at:** commonly asked (no company-specific report found); a fintech-style funnel question.
**What the interviewer is checking:** A clear funnel: population, adults, smartphone, UPI user, daily user.
**Say this in the interview:** "I narrow the population step by step. I get about 21 lakh daily UPI users, range 15 to 30 lakh."
**Clarify first:** Residents of the city only, or the wider region? Daily means at least one UPI payment on a typical day. Fix: about 1 crore residents.
**Approach:** Funnel from population, with a share for each filter.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 1 crore | city plus fringe |
| Aged 15 and above | 75% = 75 lakh | young population but excludes children |
| Has a smartphone | 70% = 52.5 lakh | urban adults |
| Uses UPI at all | 80% = 42 lakh | widespread in cities |
| Pays daily | 50% = 21 lakh | tea, groceries, transport are daily |

**Calculation:**
1. Adults: 1 crore x 75% = 75 lakh.
2. With smartphone: 75 lakh x 70% = 52.5 lakh.
3. UPI users: 52.5 lakh x 80% = 42 lakh.
4. Daily users: 42 lakh x 50% = 21 lakh.

**Result:** about 21 lakh people (21% of residents); range 15 to 30 lakh.
**Sanity check:** 21 lakh daily users over 25 lakh households is about 0.84 daily UPI payers per household of 4, roughly one family member per home; plausible for a city (a reality check on the funnel).
**Sensitivity:** Daily share: 35% gives 14.7 lakh, 65% gives 27.3 lakh.
**Likely follow-ups:** 1) *Feature phones?* UPI via voice or USSD is small; ignore and note it. 2) *Data I would ask for?* Bank or app transaction counts per user.
**Common mistakes / traps:** Starting from 1 crore as all users; confusing "has used" with "uses daily".

### Q58 ⭐⭐ 🟡 Estimate the annual number of job applications received by India's large IT employers.
HR flavour: state how you split fresher and experienced applicants.
**Asked at:** commonly asked (no company-specific report found); HR-flavoured variant, judgement not a reported question.
**What the interviewer is checking:** The fresher vs experienced split and the point that applications are not people.
**Say this in the interview:** "I count applicants in two groups, freshers and experienced, then multiply by applications each person sends. About 65 to 80 lakh applications a year, range 40 lakh to 1 crore."
**Clarify first:** Which employers (say the top 10 IT services firms)? Count applications, not unique people? Fix: top 10 employers, one year, all channels.
**Approach:** Bottom-up by group, cross-checked top-down from hires and applications per hire.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Engineering and related graduates a year | 15 lakh | rough national pool |
| Share who apply to these employers | 30% = 4.5 lakh | big firms dominate campus drives |
| Applications each | 5 | spread across several firms |
| IT professionals in India | 55 lakh | rough workforce |
| Share job hunting in a year | 20% = 11 lakh | typical churn |
| Applications to these employers each | 4 | |

**Calculation:**
1. Freshers: 4.5 lakh x 5 = 22.5 lakh.
2. Experienced: 11 lakh x 4 = 44 lakh.
3. Total = 66.5 lakh.

**Result:** about 65 to 80 lakh applications (bottom-up 66.5 lakh, top-down 82.5 lakh; fresher about a third).
**Sanity check:** Top-down: assume these firms hire 2.5 lakh freshers (as in {{Q77}}) and 1.5 lakh experienced; at 9 and 40 applications per hire (assumed): 22.5 lakh + 60 lakh = 82.5 lakh, within about 25%.
**Sensitivity:** The experienced group dominates; at 2 applications each it falls to 22 lakh (total about 45 lakh).
**Likely follow-ups:** 1) *Referrals?* Add as a separate, smaller channel. 2) *Why applications per hire?* It is an HR funnel ratio you can check with data.
**Common mistakes / traps:** Equating applications with unique applicants; no fresher vs experienced split.

### Q59 ⭐⭐ 🟡 Estimate the annual market for engineering-college coaching in Hyderabad in rupees.
**Asked at:** commonly asked (no company-specific report found); an edtech market variant, judgement.
**What the interviewer is checking:** A cohort-based build with fee and scope assumptions.
**Say this in the interview:** "Coaching students in two class years times average fee, plus repeaters. I get about Rs 1,090 crore, range Rs 600 to 1,400 crore."
**Clarify first:** Which exams (state and national engineering entrance tests)? Include classroom and integrated college programmes? Fix: entrance coaching for Class 11 and 12 plus repeaters.
**Approach:** Cohort funnel, student by student.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Single age cohort (17-year-olds) | 1.4 lakh | 1 crore / 70 years, as in {{Q27}} |
| In Class 11 or 12 | 80% = 1.12 lakh | |
| Maths stream | 35% = 39,200 per class year | |
| Two class years | 78,400 | |
| In paid coaching | 70% = 54,880 | |
| Add outside-city students (hostels) | +20% = 65,856 | |
| Average fee a year | Rs 1.5 lakh | wide spread |
| Repeaters | 10,000 at Rs 1 lakh | |

**Calculation:**
1. Coaching students = 65,856 (about 66,000).
2. Fee revenue = 65,856 x Rs 1.5 lakh = Rs 988 crore.
3. Repeaters = 10,000 x Rs 1 lakh = Rs 100 crore.
4. Total = about Rs 1,088 crore.

**Result:** about Rs 1,090 crore a year (range Rs 600 to 1,400 crore).
**Sanity check:** Rs 1,088 crore / 75,856 students (65,856 + 10,000 repeaters) = Rs 1.43 lakh each, which only confirms the blended fee; the real test would be fee data from a few institutes.
**Sensitivity:** Fee: Rs 1 lakh gives about Rs 760 crore, Rs 2 lakh about Rs 1,420 crore.
**Likely follow-ups:** 1) *Online players?* Add as a separate line. 2) *Scholarships and discounts?* Lower the average fee.
**Common mistakes / traps:** Counting only one class year; using list fees; ignoring outside-city students.

### Q60 ⭐⭐ 🔴 Estimate the addressable market for a B2B SaaS HR tool for companies with 50 to 500 employees in India.
**Asked at:** commonly asked (no company-specific report found); an HR tech variant, judgement.
**What the interviewer is checking:** The TAM, SAM, SOM ladder and per-seat pricing, not just a big number.
**Say this in the interview:** "Total market first, then the part I can really sell. TAM is about Rs 1,550 crore a year, serviceable about Rs 620 crore, and a realistic five-year share about Rs 31 crore."
**Clarify first:** Does the tool cover payroll, attendance and hiring, or one module? Priced per employee per month? Fix: core HR and payroll suite at Rs 80 per employee per month.
**Approach:** Bottom-up by company size band. TAM is the total yearly spend if every firm bought; SAM is the part my product can serve; SOM is the part I can realistically win.
**Assumptions (all assumed / approximate, unverified):**

| Band | Companies | Avg employees | Reason |
|---|---|---|---|
| 50 to 100 | 72,000 | 75 | 60% of 1.2 lakh firms |
| 100 to 250 | 33,600 | 170 | 28% |
| 250 to 500 | 14,400 | 350 | 12% |

Price Rs 80 per employee per month (Rs 960 a year); 40% of firms serviceable (digitally ready, not locked in); 5% share in five years.
**Calculation:**
1. Band 1: 72,000 x 75 x 960 = Rs 518 crore.
2. Band 2: 33,600 x 170 x 960 = Rs 548 crore.
3. Band 3: 14,400 x 350 x 960 = Rs 484 crore.
4. TAM = Rs 1,551 crore (about 1.6 crore employees covered).
5. SAM = 40% = Rs 620 crore; SOM = 5% = Rs 31 crore.

**Result:** TAM about Rs 1,550 crore; SAM about Rs 620 crore; SOM about Rs 31 crore.
**Sanity check:** 1.6 crore employees in this size band is a believable share of formal private employment (assumed). Revenue per company about Rs 1.3 lakh a year.
**Sensitivity:** Price: Rs 50 gives about Rs 970 crore TAM; company count: 1 lakh gives about Rs 1,290 crore.
**Likely follow-ups:** 1) *Why not TAM only?* Investors care about what you can win. 2) *Free competitors?* Lower the price or SAM.
**Common mistakes / traps:** Giving TAM as the revenue target; counting all 50 to 500 firms as buyers; one average company size.

### Q61 ⭐⭐ 🔴 Estimate the market size for a UPI-based working-capital loan for small shopkeepers in India.
**Asked at:** commonly asked (no company-specific report found); a fintech variant, judgement not a reported question.
**What the interviewer is checking:** Funnel from shops to eligible borrowers, then loan book and revenue.
**Say this in the interview:** "Shops, to UPI-accepting shops, to those wanting credit, to approved. I get about 12 lakh borrowers, a loan book of about Rs 6,000 crore and revenue near Rs 1,080 crore a year."
**Clarify first:** Loan size and tenure? Do we count loan book or revenue? Fix: average loan Rs 50,000, revolving, 18% yearly yield, report both.
**Approach:** Funnel, then value. The loan book is the total money lent and still outstanding; yield is the interest and fees earned a year as a share of it.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Small shops | 1 crore | rough retail count |
| Accept UPI | 60% = 60 lakh | data needed for underwriting |
| Want working-capital credit | 40% = 24 lakh | |
| Pass credit checks | 50% = 12 lakh | |
| Average loan | Rs 50,000 | |
| Yield | 18% a year | |
| Turns per year | 2.5 | repaid and redrawn |

**Calculation:**
1. UPI shops: 1 crore x 60% = 60 lakh; wanting credit 24 lakh; approved 12 lakh.
2. Loan book (outstanding) = 12 lakh x Rs 50,000 = Rs 6,000 crore.
3. Annual disbursement = Rs 6,000 crore x 2.5 = Rs 15,000 crore.
4. Revenue = 18% x Rs 6,000 crore = Rs 1,080 crore.

**Result:** about 12 lakh borrowers, Rs 6,000 crore book, about Rs 1,080 crore revenue (before credit losses).
**Sanity check:** Rs 6,000 crore / 1 crore shops = Rs 6,000 per shop across the sector; small relative to turnover, plausible.
**Sensitivity:** Approval share (50% to 30%) cuts everything by 40%; loan size scales it directly.
**Likely follow-ups:** 1) *Defaults?* Subtract expected losses (say 3 to 5% of book) for net profit. 2) *Why UPI data?* It is a proxy for sales.
**Common mistakes / traps:** Treating all shops as borrowers; confusing book with annual disbursement; no credit-loss mention.

### Q62 ⭐⭐ 🔴 Estimate the number of EV charging points Hyderabad would need in five years.
**Asked at:** commonly asked (no company-specific report found); an EV variant, judgement.
**What the interviewer is checking:** Demand-led build: vehicles, public-charging share, sessions per point.
**Say this in the interview:** "Vehicles that will be electric, share that depend on public charging, sessions per day, divided by what a point handles. About 2,200 public points, range 1,300 to 3,500."
**Clarify first:** Public chargers only (not home)? Which vehicles (cars, two-wheelers; buses and trucks excluded)? Fix: public points for cars and two-wheelers.
**Approach:** Demand-based, by vehicle type.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Cars now | 6 lakh, growing 6% a year | from {{Q2}} |
| Cars in 5 years | 8.0 lakh | 6 x 1.06^5 |
| Two-wheelers now | 20 lakh, growing 4% | from {{Q21}} |
| Two-wheelers in 5 years | 24.3 lakh | 20 x 1.04^5 |
| EV share of fleet | 8% cars, 10% two-wheelers | |
| Needing public charging | 30% cars, 15% two-wheelers | rest charge at home |
| Public sessions per week | 2 cars, 3 two-wheelers | |
| Sessions a point handles a day | 6 cars, 12 two-wheelers | |

**Calculation:**
1. EV cars = 8.0 lakh x 8% = about 64,000; public users = 19,300; sessions a day = 19,300 x 2 / 7 = 5,500; points = 5,500 / 6 = about 920.
2. EV two-wheelers = 24.3 lakh x 10% = 2.43 lakh; public users = 36,500; sessions a day = 15,600; points = 15,600 / 12 = about 1,300.
3. Total = about 2,220.

**Result:** about 2,200 public charging points (range 1,300 to 3,500).
**Sanity check:** Roughly 1 point for 140 EVs (3.07 lakh EVs / 2,220), or about 7 per 1,000 EVs; reasonable if two-wheelers use light, cheap points.
**Sensitivity:** Two-wheeler EV share: 5% instead of 10% cuts the total to about 1,570.
**Likely follow-ups:** 1) *Battery swapping?* It would replace many two-wheeler points. 2) *Where to place them?* Near offices, malls and highways, mapped from traffic data.
**Common mistakes / traps:** Counting home charging; using one point type for all; ignoring time-of-day peaks.

### Q63 ⭐⭐ 🔴 Estimate the market size for a new diabetes drug launch in India.
**Asked at:** commonly asked (no company-specific report found); a pharma-launch market question appears in one 2017 candidate report for an analytics firm (search summary only, unverified).
**What the interviewer is checking:** A patient-funnel with diagnosis, treatment, eligibility, share and price.
**Say this in the interview:** "Patients, to diagnosed, to on treatment, to eligible for this drug, to share I can win, times annual price. About 4.5 lakh patients and Rs 270 crore a year at peak, range Rs 100 to 540 crore."
**Clarify first:** Type 2 diabetes drug? Add-on or first-line? Price band? Fix: type 2 add-on drug at Rs 500 a month.
**Approach:** Epidemiological funnel (count of patients by stage).
**Assumptions (all assumed / approximate, unverified):**

| Step | Value | Reason |
|---|---|---|
| People with diabetes | 10 crore | rough adult estimate |
| Diagnosed | 50% = 5 crore | many undiagnosed |
| On medication | 60% = 3 crore | |
| Eligible for this drug | 15% = 45 lakh | clinical criteria |
| Peak share | 10% = 4.5 lakh | competition from existing drugs |
| Annual price | Rs 6,000 | about Rs 500 a month |

**Calculation:**
1. 10 crore x 50% = 5 crore; x 60% = 3 crore.
2. 3 crore x 15% = 45 lakh; x 10% = 4.5 lakh.
3. Revenue = 4.5 lakh x Rs 6,000 = Rs 270 crore a year at peak (about year 4 to 5).

**Result:** about Rs 270 crore a year at peak.
**Sanity check:** Rs 270 crore / 3 crore treated = Rs 90 per treated patient across the market, a small slice.
**Sensitivity:** Price: Rs 3,000 gives Rs 135 crore, Rs 12,000 gives Rs 540 crore.
**Likely follow-ups:** 1) *Launch ramp?* Year 1 about 10 to 20% of peak. 2) *Out-of-pocket vs insured?* Affects price and adoption.
**Common mistakes / traps:** Starting from the whole population; assuming all patients are treated; ignoring competitors.

### Q64 ⭐⭐ 🔴 Estimate the potential market for an insurance product for gig delivery workers in India.
**Asked at:** commonly asked (no company-specific report found); a digital-insurance market question appears on a practice platform (unverified).
**What the interviewer is checking:** Workers x take-up x premium, and the potential vs realistic distinction.
**Say this in the interview:** "Workers, times the share who would buy, times premium. Full potential is about Rs 160 crore a year, a realistic take-up gives about Rs 48 crore."
**Clarify first:** Accident and health cover? Platform-paid or worker-paid? Fix: accident plus small health cover at Rs 800 a year, worker or platform paid.
**Approach:** Bottom-up from workers.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Active delivery workers | 20 lakh | food, grocery, parcel |
| Premium | Rs 800 a year | about Rs 67 a month |
| Realistic take-up | 30% = 6 lakh | cheap and bundled |

**Calculation:**
1. Full potential: 20 lakh x Rs 800 = Rs 160 crore.
2. Realistic: 6 lakh x Rs 800 = Rs 48 crore.

**Result:** potential about Rs 160 crore; realistic about Rs 48 crore a year in premium.
**Sanity check:** Rs 800 a year is about Rs 67 a month, roughly 0.3% of an assumed Rs 20,000 monthly earning, small enough that 30% take-up is plausible. (Insurer view, assuming 70% of premium is paid out in claims: about Rs 34 crore paid, Rs 14 crore kept.)
**Sensitivity:** Take-up: 15% gives Rs 24 crore, 50% gives Rs 80 crore.
**Likely follow-ups:** 1) *Who pays?* Platform-funded cover raises take-up sharply. 2) *Churn of workers?* Many leave within a year, so use active workers.
**Common mistakes / traps:** Counting all gig workers; assuming 100% take-up.

### Q65 ⭐⭐ 🔴 How do you estimate the market size for a product that does not exist yet?
**Asked at:** commonly asked (no company-specific report found); a method question.
**What the interviewer is checking:** Structured thinking without data.
**Say this in the interview:** "I define the problem and who has it, count them, find what they spend now, estimate adoption with a ramp, and show low, base and high cases."
**Explain simply:**
- Define the problem solved and the users who have it.
- Count users (top-down and bottom-up).
- Find a spend anchor: current substitute spend or similar products.
- Adoption: an S-shaped curve; use early share (say 5%), then growth.
- Test with a quick survey or pilot. Present scenarios and what would change them.

**Worked mini-example:** An AI interview-scheduling tool for HR teams: 1 lakh HR teams; 20% adopt = 20,000; Rs 3,000 a month x 12 = Rs 36,000; market = Rs 72 crore. At 10% adopt, Rs 36 crore; at 30%, Rs 108 crore (all assumed).
**Practice step:** Pick a new product idea and list who has the problem and what they spend now.
**Likely follow-ups:** 1) *Why not trust the survey?* People overstate buying intent. 2) *Analogues?* Use a similar product's early adoption curve.
**Common mistakes / traps:** One point estimate; assuming everyone adopts; ignoring alternatives.

### Q66 ⭐ 🟢 Estimate the number of Activa scooters sold in Mumbai in a year.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Stock-and-replacement estimate with brand share.
**Say this in the interview:** "Two-wheelers in the city, replaced every 10 years plus growth, scooter share, then the brand share. About 64,000 a year, range 40,000 to 90,000."
**Clarify first:** City only or the metro region? New sales only? Fix: city, new scooters of one brand.
**Approach:** Stock-replacement, cross-checked with dealer volume.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Two-wheelers in the city | 20 lakh | |
| Life before replacement | 10 years | |
| Fleet growth | 3% a year | |
| Scooter share of two-wheeler sales | 70% | scooters popular in Mumbai |
| Activa share of scooters | 35% | |

**Calculation:**
1. Replacement = 20 lakh / 10 = 2 lakh; growth = 20 lakh x 3% = 0.6 lakh; total sales = 2.6 lakh.
2. Scooters = 2.6 lakh x 70% = 1.82 lakh.
3. Activa = 1.82 lakh x 35% = about 63,700.

**Result:** about 64,000 a year (about 175 a day).
**Sanity check:** Supply side, assuming 40 dealers selling 4 a day each = 160 a day, consistent with about 175.
**Sensitivity:** Brand share: 25% gives about 45,500; 45% gives about 82,000.
**Likely follow-ups:** 1) *Why replacement of 10 years?* Typical vehicle life, resale shifts matter. 2) *Seasonality?* Peaks at festivals.
**Common mistakes / traps:** Using national share for one city; ignoring growth; mixing registration with sale.

### Q67 ⭐ 🟢 Estimate the number of flower bunches sold in Hyderabad during a major festival week.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** A household-based build for a seasonal spike.
**Say this in the interview:** "Households that buy flowers that week, bunches each, plus temples and shops. About 47 lakh bunches, range 30 to 75 lakh."
**Clarify first:** Which festival and what is a bunch? Fix: a standard Rs 40 bunch or garland of marigold and mixed flowers for puja.
**Approach:** Bottom-up by households.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Households | 25 lakh | 1 crore at 4 per household |
| Buy that week | 60% | festival |
| Bunches each | 3 | puja, doorway, vehicle |
| Add temples and shops | +5% | |
| Price per bunch | Rs 40 | |

**Calculation:**
1. Buyers = 25 lakh x 60% = 15 lakh.
2. Bunches = 15 lakh x 3 = 45 lakh; plus 5% = 47.25 lakh.
3. Value = 47.25 lakh x Rs 40 = Rs 18.9 crore.

**Result:** about 47 lakh bunches (about Rs 19 crore) in the week.
**Sanity check:** About 7 lakh bunches a day across the city, supply-side plausible if about 7,000 vendors sell about 100 a day each (assumed).
**Sensitivity:** Buying share 40% gives 31.5 lakh; 80% gives 63 lakh.
**Likely follow-ups:** 1) *Peak day?* Eve of festival can take 30%. 2) *Supply limit?* Check market arrivals.
**Common mistakes / traps:** Undefined bunch; counting all residents rather than households.

### Q68 ⭐ 🟢 Estimate the number of tonnes of rice consumed in Hyderabad in a month.
**Asked at:** commonly asked (no company-specific report found); a food-quantity question is reported once on a candidate site (chicken kilos a year, unverified).
**What the interviewer is checking:** Per-person daily quantity and units conversion.
**Say this in the interview:** "Per-person rice a day, times population, times 30 days. About 45,000 tonnes a month, range 35,000 to 55,000."
**Clarify first:** Raw rice, all uses? Fix: uncooked rice, including restaurants and hostels (through the per-person average).
**Approach:** Top-down per capita, cross-checked per household.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Population | 1 crore | |
| Uncooked rice per person per day | 150 g | rice-heavy diet with other staples |

**Calculation:**
1. Per day = 1 crore x 0.15 kg = 15 lakh kg = 1,500 tonnes.
2. Per month = 1,500 x 30 = 45,000 tonnes.

**Result:** about 45,000 tonnes a month (range 36,000 to 54,000).
**Sanity check:** Households: 25 lakh x an assumed 20 kg a month = 50,000 tonnes, close.
**Sensitivity:** 120 g gives 36,000; 180 g gives 54,000.
**Likely follow-ups:** 1) *Biryani season?* Raises restaurant share. 2) *Value?* x Rs 50 a kg = about Rs 225 crore.
**Common mistakes / traps:** Cooked vs raw weight (cooked is about 2.5 to 3 times heavier); 1 tonne = 1,000 kg slip.

### Q69 ⭐ 🟢 Estimate the number of cigarettes smoked in India in a month.
**Asked at:** cigarettes per month appears in campus and prep-site guesstimate lists (undated search summaries, unverified).
**What the interviewer is checking:** Smoker count, average sticks, and sensible exclusions.
**Say this in the interview:** "Smokers times sticks a day times 30. About 450 crore cigarettes a month, range 300 to 900 crore."
**Clarify first:** Factory cigarettes only, not bidis or chewing? Fix: cigarettes only.
**Approach:** Top-down from adults, to smokers.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Cigarette smokers | 5 crore | rough share of about 100 crore adults |
| Average sticks a day | 3 | many are occasional |

**Calculation:**
1. 5 crore x 3 = 15 crore sticks a day.
2. 15 crore x 30 = 450 crore a month.

**Result:** about 450 crore cigarettes a month (about 5,400 crore a year). Some industry estimates put yearly volume above 100 billion sticks, about 830 crore a month (secondary sources, not verified), so treat 450 crore as possibly low.
**Sanity check:** About 4.5 per adult per month; at an assumed Rs 10 a stick about Rs 4,500 crore a month in retail value; 5 crore smokers is 5% of about 100 crore adults (assumed), a modest share.
**Sensitivity:** 2 sticks a day gives 300 crore; 4.5 gives 675 crore.
**Likely follow-ups:** 1) *Illicit trade?* Adds to the count. 2) *Gender split?* Mostly men; the split sets the smoker count.
**Common mistakes / traps:** Including bidis; heavy-smoker average (10 a day) for everyone.

### Q70 ⭐ 🟢 Estimate the number of newspapers sold in a city of 30 lakh people each day.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Households, readership share and copies per household.
**Say this in the interview:** "Households, times the share buying a paper, times copies, plus commercial. About 4.5 lakh copies a day, range 3 to 6 lakh."
**Clarify first:** All languages? Print only? Fix: all languages, print copies sold.
**Approach:** Bottom-up by households.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| People per household | 4 | |
| Households buying a paper | 45% | |
| Copies per buying household | 1.2 | some take two languages |
| Commercial extra | +10% | hotels, offices, tea stalls |

**Calculation:**
1. Households = 30 lakh / 4 = 7.5 lakh.
2. Buying households = 7.5 lakh x 45% = 3.4 lakh.
3. Copies = 3.4 lakh x 1.2 = 4.05 lakh; plus 10% = 4.46 lakh.

**Result:** about 4.5 lakh copies a day (150 per 1,000 people).
**Sanity check:** 150 copies per 1,000 people is about 1 per 7 people, plausible for a literate city.
**Sensitivity:** 30% buying gives 3 lakh; 60% gives 5.9 lakh.
**Likely follow-ups:** 1) *Digital shift?* Lowers the buying share. 2) *Revenue?* Copies x about Rs 5 = about Rs 22 lakh a day (assumed).
**Common mistakes / traps:** Using people rather than households; no commercial buyers.

### Q71 ⭐ 🟢 Estimate the number of auto-rickshaw drivers who would switch to an EV auto if offered a subsidy in a city of your choice.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Choosing a city, segmenting drivers, and a realistic switching rate.
**Say this in the interview:** "I will take Hyderabad. Autos, those at replacement time, and the share who switch with a subsidy. About 14,000 autos, so about 20,000 drivers, range 13,000 to 27,000."
**Clarify first:** One-time subsidy? Switching over what period (say 2 years)? Fix: subsidy window of 2 years.
**Approach:** Segmented funnel: at replacement vs not.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Autos in the city | 1.3 lakh | from {{Q23}} |
| Due for replacement in window | 25% = 32,500 | 8-year life, 2-year window |
| Switch with subsidy among them | 35% | |
| Others switching early | 3% of 97,500 = 2,925 | |
| Drivers per auto | 1.4 | shift driving |

**Calculation:**
1. Replacement switchers = 32,500 x 35% = 11,375.
2. Early adopters = 97,500 x 3% = 2,925.
3. Autos switching = 14,300; drivers = 14,300 x 1.4 = about 20,000.

**Result:** about 14,000 autos, about 20,000 drivers (range 13,000 to 27,000 drivers).
**Sanity check:** 11% of the auto fleet converting over 2 years is believable for a good subsidy (a judgement, not a measured figure). Note the owner usually decides, so I count drivers only through autos.
**Sensitivity:** Switching share: 20% gives about 9,400 autos (13,200 drivers); 50% gives about 19,200 autos (26,800 drivers).
**Likely follow-ups:** 1) *What blocks switching?* Charging access, range and resale. 2) *Why a drivers count?* The question asks for drivers, so convert autos using drivers per auto.
**Common mistakes / traps:** Counting all autos; ignoring replacement timing; mixing autos and drivers.

### Q72 ⭐ 🟡 Estimate the size of the chewing gum market in India.
**Asked at:** commonly asked in campus and prep-site guesstimate lists (IIT Guwahati "Guess It Matters", InsideIIM, Amity Online; prep-site claims, unverified); no company-specific report found.
**What the interviewer is checking:** Whether you can size a small impulse product by splitting people into buyers and non-buyers, with a sensible price.
**Say this in the interview:** "I will size it bottom-up: urban young people who buy gum, times packs per year, times price. I get about Rs 650 crore a year, and I will cross-check from the shop side."

**Clarify first:** Retail value or volume? (Rupees at retail.) Only chewing gum, not bubble gum or mints? (Yes, gum and bubble gum together.) Whole India, all channels? (Yes, but I will count only urban buyers as the core and mention rural as upside.)
**Approach:** Demand side (people), then a supply-side cross-check (shops), because gum is bought at small shops, not online.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| India population | 140 crore | round figure |
| Urban share | 35% | rough, round |
| Aged 10 to 35 (gum-buying age) | 40% of urban | gum skews young |
| Regular buyers among them | 20% | most never buy |
| Packs per buyer per year | 24 | about 2 a month |
| Average price per pack | Rs 7 | small packs, assumed |

**Calculation:**
1. Urban people = 140 crore x 35% = 49 crore.
2. Aged 10 to 35 = 49 crore x 40% = 19.6 crore.
3. Regular buyers = 19.6 crore x 20% = 3.92 crore.
4. Packs per year = 3.92 crore x 24 = 94 crore packs.
5. Value = 94 crore x Rs 7 = Rs 659 crore (rounded about Rs 650 crore).
**Result:** About Rs 650 crore a year (range Rs 500 to 850 crore, from 15% to 25% buyers). Rural could add a few hundred crore at most; I leave it out and say so.
**Sanity check:** Shop route: assume 40 lakh outlets (kirana, pan shops, chemists) each sell 0.6 packs a day: 40 lakh x 0.6 x 365 = 88 crore packs, close to 94 crore. Per person across India that is about Rs 5 a year, plausible for a minor treat.
**Sensitivity:** The buyer share (15% to 25%) moves the answer most, about plus or minus 25%; price (Rs 5 to Rs 10) moves it from about -29% to +43%.

**Likely follow-ups:** 1) *How would you check the price?* Walk into three shops and note pack prices. 2) *Which segment is growing?* Sugar-free packs in metros; I would ask for sales data by pack type.
**Common mistakes / traps:** Multiplying total population by a usage rate (children under 10 and many rural people are not buyers); mixing packs and pieces; forgetting to say retail versus company revenue.

### Q73 ⭐ 🟡 Estimate the size of the Indian cement industry in tonnes per year.
**Asked at:** commonly asked in campus and prep-site guesstimate lists (IIT Guwahati, InsideIIM; prep-site claims, unverified); no company-specific report found.
**What the interviewer is checking:** Whether you size an industrial product from what drives its demand (construction), not from per-person guesses alone.
**Say this in the interview:** "Cement goes into houses, roads and factories, so I will size housing demand, scale up by housing's share and check it per person. The build-up gives about 355 million tonnes and the per-person check nearer 450 to 500, so I quote 350 to 500 and would revisit the housing inputs."

**Clarify first:** Consumption or production? (Domestic consumption in a year.) Cement only, not concrete? (Cement only.) A normal recent year, ignoring slumps? (Yes.)
**Approach:** Bottom-up from housing, cross-checked top-down per person.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| New homes built per year | 1 crore | rural plus urban |
| Average built area | 70 sq m | mix of small and large |
| Cement per sq m built | 0.25 tonne | about 5 bags, including walls, floors, plaster |
| Repair/extension jobs | 2 crore a year, 1 tonne each | small works |
| Housing share of all cement | 55% | rest is roads, industry, infrastructure |
| Per-person use (check) | 300 to 360 kg a year | assumed |

**Calculation:**
1. New homes = 1 crore x 70 sq m = 70 crore sq m; x 0.25 tonne = 17.5 crore tonnes = 175 million tonnes.
2. Repairs = 2 crore x 1 tonne = 20 million tonnes.
3. Housing total = 175 + 20 = 195 million tonnes.
4. All demand = 195 / 0.55 = 355 million tonnes.
**Result:** About 350 to 500 million tonnes a year. The build-up gives 355 million; the per-person check points to the upper part of the range.
**Sanity check:** Top-down: 140 crore people x 350 kg = 490 million tonnes (420 million at 300 kg, 504 million at 360 kg), about 40% above the build-up. An industry summary (IBEF) reports FY2026 production of about 492 million tonnes (production, not consumption), so the build-up is about a quarter low. Say so and name the suspects: homes built, area per home and the housing share.
**Sensitivity:** The housing share (50% to 60% gives 390 to 325 million; 40% gives about 490 million) and the cement per sq m matter most; population is fixed.

**Likely follow-ups:** 1) *How would you get from tonnes to rupees?* Tonnes x price per tonne (a bag is 50 kg, so 20 bags a tonne; ask for the bag price). 2) *What would shift demand?* Monsoon, elections and government infrastructure spending.
**Common mistakes / traps:** Confusing a tonne with a bag; treating 1 crore homes as 1 crore tonnes; forgetting non-housing demand.

### Q74 ⭐ 🟡 Estimate the annual market for bicycles in India.
**Asked at:** commonly asked in campus and prep-site guesstimate lists (IIT Guwahati, InsideIIM; prep-site claims, unverified); no company-specific report found.
**What the interviewer is checking:** Whether you use a stock and replacement logic (how many exist, how long they last) and split by customer type.
**Say this in the interview:** "I will estimate cycles in use, divide by how long a cycle lasts to get replacements, and confirm by buyer type. That gives about 18 million cycles, around Rs 8,200 crore."

**Clarify first:** Units or rupees? (Both.) New cycles only, not second-hand? (New.) Include premium and e-cycles? (Included in the average price, not separately.)
**Approach:** Stock-and-replacement top-down, cross-checked by segments.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value | Reason |
|---|---|---|
| Households | 140 crore / 4.5 = about 31 crore | average family size assumed, same as {{Q16}} |
| Share owning a cycle | 45% | common in villages and small towns |
| Cycles per owning household | 1.3 | some own two |
| Life of a cycle | 10 years | cheap cycles last long |
| Average price | Rs 4,500 | kids' and basic cycles dominate |

**Calculation:**
1. Households = 140 crore / 4.5 = 31.1 crore.
2. Cycles in use = 31.1 crore x 45% x 1.3 = 18.2 crore (182 million).
3. Replacements per year = 182 million / 10 = 18.2 million.
4. Value = 18.2 million x Rs 4,500 = Rs 8,190 crore.
**Result:** About 18 million cycles, about Rs 8,200 crore a year (units range 15.2 to 22.8 million for a life of 12 to 8 years).
**Sanity check:** By segment (assumed): school children 25 crore x 5% = 12.5 million; adult commuters 4 million; free-cycle government schemes 2 million; sports and premium 0.5 million; total 19 million, close to 18.2 million.
**Sensitivity:** Cycle life is the most powerful input (8 versus 12 years moves units by about 50%); price moves rupees directly.

**Likely follow-ups:** 1) *What about e-cycles?* Treat as a separate small segment with a higher price. 2) *Which month sells most?* Likely before school opening and festivals; check with dealers.
**Common mistakes / traps:** Counting all 140 crore people as potential buyers; ignoring life of the product; one price for kids' and sports cycles.

### Q75 ⭐ 🟡 Estimate the market size of the Indian wedding industry in rupees.
**Asked at:** commonly asked in campus and prep-site guesstimate lists (IIT Guwahati, InsideIIM, AdmitStreet; prep-site claims, unverified); no company-specific report found.
**What the interviewer is checking:** Whether you count the number of events and then use spending tiers, since wedding spend varies enormously.
**Say this in the interview:** "Count weddings per year, split them into spending tiers, and multiply. I get about Rs 5.8 lakh crore a year."

**Clarify first:** Spend only on the event, or also jewellery, clothes and gifts? (I include all wedding-related spend.) Only Hindu weddings? (All communities.) One year, normal times? (Yes.)
**Approach:** Bottom-up: weddings x average spend by tier (the mean is pulled up by a few very large weddings).
**Assumptions (all assumed / approximate, unverified):**

| Tier | Share of weddings | Weddings | Spend each |
|---|---|---|---|
| Modest | 70% | 63 lakh | Rs 3 lakh |
| Mid | 25% | 22.5 lakh | Rs 10 lakh |
| Premium | 4.5% | 4.05 lakh | Rs 30 lakh |
| Luxury | 0.5% | 0.45 lakh | Rs 1 crore |

Total weddings assumed 90 lakh a year, the figure from {{Q28}}.
**Calculation:**
1. Modest: 63 lakh x Rs 3 lakh = Rs 1.89 lakh crore.
2. Mid: 22.5 lakh x Rs 10 lakh = Rs 2.25 lakh crore.
3. Premium: 4.05 lakh x Rs 30 lakh = Rs 1.22 lakh crore.
4. Luxury: 0.45 lakh x Rs 1 crore = Rs 0.45 lakh crore.
5. Total = Rs 5.8 lakh crore (1 lakh crore = Rs 10,00,00,00,00,000).
**Result:** About Rs 5.8 lakh crore a year (range Rs 3.5 to 8 lakh crore).
**Sanity check:** Average spend per wedding = 5.8 lakh crore / 90 lakh = Rs 6.45 lakh, a believable all-India average once luxury weddings lift the mean. The modest tier alone gives one-third of the total.
**Sensitivity:** The modest-tier spend (Rs 2 to 4 lakh) moves the total by about Rs 0.63 lakh crore; the luxury tier is small in count but big in money.

**Likely follow-ups:** 1) *Which parts would you target for a startup?* Photography and venues; ask for a spend breakdown. 2) *What if you exclude jewellery?* Reduce each tier; ask for a share of spend.
**Common mistakes / traps:** Using one average spend for every wedding; counting guests instead of weddings; forgetting that spend is skewed (mean is far above median).

### Q76 ⭐ 🟡 Estimate the number of people in India who change jobs in a year.
HR flavour: define what counts as a job change.
**Asked at:** commonly asked (no company-specific report found); HR-flavoured gap-fill question, not traced to a named company.
**What the interviewer is checking:** Whether you define the term first and apply different rates to different workforce groups.
**Say this in the interview:** "I define a job change as moving to a different employer in the year, for salaried people only. Applying group-wise churn gives about 1.3 crore people."

**Clarify first:** Does moving within the same company, a promotion, or a gig or farm job count? (No: only a new employer.) Salaried only? (Yes, since casual and self-employed workers have no clear "job".) Count people, not moves? (People.)
**Approach:** Segment the salaried workforce and apply a different annual change rate to each.
**Assumptions (all assumed / approximate, unverified):**

| Group | Size | Change rate | Reason |
|---|---|---|---|
| Private organised white-collar | 6 crore | 15% | average tenure about 6 to 7 years |
| Other regular salaried (government, small firms) | 7 crore | 6% | more stable |

**Calculation:**
1. White-collar movers = 6 crore x 15% = 90 lakh.
2. Other salaried movers = 7 crore x 6% = 42 lakh.
3. Total = 90 + 42 = 132 lakh = 1.32 crore.
**Result:** About 1.3 crore people a year (range 1.1 to 1.6 crore).
**Sanity check:** A 15% rate means average tenure of 1/0.15 = 6.7 years, a reasonable figure. Overall, 1.32 crore of 13 crore salaried is about 10%.
**Sensitivity:** The white-collar rate matters most: 12% to 18% moves the total from 1.14 to 1.50 crore.

**Likely follow-ups:** 1) *How would an HR team measure it?* Attrition rate = leavers / average headcount (for a company); here it is the sum across employers. 2) *Does fresher joining count?* No, a first job is not a change.
**Common mistakes / traps:** Not defining "job change"; applying one rate to everyone; counting moves rather than people (one person switching twice).

### Q77 ⭐ 🟡 Estimate the annual number of campus hires made by IT companies in India.
HR flavour: state which companies and degrees you include.
**Asked at:** commonly asked (no company-specific report found); HR-flavoured gap-fill question, not traced to a named company.
**What the interviewer is checking:** Whether you state scope (companies, degrees) and then triangulate from both the supply and demand sides.
**Say this in the interview:** "I include B.E./B.Tech, MCA and BCA fresh graduates hired by IT services and product companies on campus. Supply and demand routes both give about 3 lakh."

**Clarify first:** Which companies? (The top 10 large IT services firms plus mid-size and product companies.) Which degrees? (B.E./B.Tech, MCA, BCA.) Campus only, not off-campus drives? (Campus.)
**Approach:** Demand side (company hiring) and supply side (graduates), then compare.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value |
|---|---|
| Large IT firms | 10, each hiring 25,000 freshers |
| Mid-size firms and product companies | 1 lakh in total |
| Eligible graduates a year | 14 lakh B.E./B.Tech + 6 lakh MCA/BCA = 20 lakh |
| Share in IT-relevant branches | 70% |
| Share hired by IT on campus | 20% |

**Calculation:**
1. Demand: 10 x 25,000 = 2.5 lakh; plus 1 lakh = 3.5 lakh.
2. Supply: 20 lakh x 70% = 14 lakh relevant graduates; x 20% = 2.8 lakh.
3. The two routes are 3.5 and 2.8 lakh; I take the middle, about 3 lakh.
**Result:** About 3 lakh campus hires a year (range 2.1 to 3.5 lakh).
**Sanity check:** 3.5 lakh out of 20 lakh graduates is 17.5%, believable since many graduates go to core jobs, higher studies or off-campus hiring.
**Sensitivity:** The hiring rate per large firm (15,000 to 35,000) shifts the demand route by 1 lakh.

**Likely follow-ups:** 1) *How would the number change in a slowdown?* Large firms cut intake; check last year's offer numbers. 2) *Which data helps?* Company annual reports and placement-cell data.
**Common mistakes / traps:** Not naming which companies; counting offers rather than joiners (some offers are not accepted or not honoured); double counting students with several offers.

### Q78 ⭐ 🟡 Estimate the number of pizza slices sold in Mumbai on a Saturday evening.
**Asked at:** commonly asked (no company-specific report found); food and city-level guesstimates are common in the sources, but this wording is not traced.
**What the interviewer is checking:** Whether you fix a time window and use people and outlet routes that you reconcile.
**Say this in the interview:** "Saturday evening means 6 to 10 pm. I will count eaters and then outlets. Both give around 15 lakh slices."

**Clarify first:** Which area? (Mumbai city with the suburbs, about 2 crore people.) Dine-in plus delivery plus takeaway? (All.) A pizza is 8 slices? (Yes, a medium pizza.)
**Approach:** Demand side (people), cross-checked by supply side (outlets).
**Assumptions (all assumed / approximate, unverified):**

| Input | Value |
|---|---|
| Population | 2 crore |
| Pizza-eating age and income | 40% = 80 lakh |
| Share who eat pizza that evening | 6% |
| Slices per eater | 3 |
| Outlets (chains, local, cloud kitchens) | 2,500 |
| Pizzas per outlet that evening | 75 |

**Calculation:**
1. Eaters = 80 lakh x 6% = 4.8 lakh.
2. Slices = 4.8 lakh x 3 = 14.4 lakh.
3. Supply: 2,500 outlets x 75 pizzas = 1.875 lakh pizzas; x 8 slices = 15 lakh slices.
**Result:** About 15 lakh slices (range 10 to 20 lakh).
**Sanity check:** Both routes land within 5%. 15 lakh slices is about 1.9 lakh whole pizzas, so around 75 per outlet in four hours, about one every three minutes.
**Sensitivity:** The share eating pizza: 4% to 8% gives 9.6 to 19.2 lakh slices.

**Likely follow-ups:** 1) *Would a rainy day change it?* More delivery, fewer dine-in. 2) *Are slices equal across chains?* No, some sell personal pizzas; ask for the mix.
**Common mistakes / traps:** Forgetting to define the time window; assuming everyone eats pizza; mixing slices and whole pizzas.

### Q79 ⭐ 🟡 Estimate the annual revenue pool of recruitment agency fees in India.
HR flavour.
**Asked at:** commonly asked (no company-specific report found); HR-flavoured gap-fill question, not traced to a named company.
**What the interviewer is checking:** Whether you tie fees to placements and salary levels, and are careful about what you leave out.
**Say this in the interview:** "Placements by seniority tier times salary times fee percentage. I get about Rs 10,000 crore a year for permanent placements."

**Clarify first:** Permanent placement fees only, not temp staffing margins? (Yes.) Domestic hiring? (Yes.) A fee is a percentage of the annual cost to company (CTC, total yearly pay)? (Yes.)
**Approach:** Bottom-up by seniority tier.
**Assumptions (all assumed / approximate, unverified):**

| Tier | Share of 10 lakh placements | CTC | Fee |
|---|---|---|---|
| Junior | 70% | Rs 3.5 lakh | 8.33% (one month) |
| Mid | 25% | Rs 12 lakh | 15% |
| Senior | 5% | Rs 40 lakh | 20% |

Placements through agencies: 10 lakh a year, which I get from about 1.3 crore job changes ({{Q76}}) plus fresher hiring, with agencies handling only a small share.
**Calculation:**
1. Junior: 7 lakh x Rs 3.5 lakh x 8.33% = Rs 2,041 crore.
2. Mid: 2.5 lakh x Rs 12 lakh x 15% = Rs 4,500 crore.
3. Senior: 0.5 lakh x Rs 40 lakh x 20% = Rs 4,000 crore.
4. Total = Rs 10,541 crore.
**Result:** About Rs 10,500 crore (range Rs 7,400 to 14,800 crore, from 7 to 14 lakh placements).
**Sanity check:** Blended fee is about 14% of the average CTC of Rs 7.45 lakh, inside the 8 to 20% fee band assumed by tier. Note that 5% of placements (senior) gives 38% of revenue, which is why executive search is attractive.
**Sensitivity:** The number of placements moves the answer linearly; the mid and senior fee rates matter more than the junior rate.

**Likely follow-ups:** 1) *Temp staffing too?* That is a margin on payroll, a separate and larger pool; ask how to treat it. 2) *Who are the players?* Large listed staffing firms and many small boutique agencies.
**Common mistakes / traps:** Using one fee percentage for all levels; counting all hires as agency hires; mixing placement fees with payroll revenue.

### Q80 ⭐ 🟡 Estimate the number of tennis rackets, or any sports good of your choice, sold in India per year; justify your choice of product.
**Asked at:** commonly asked (no company-specific report found); sports-good and similar product questions appear in prep-site lists (unverified).
**What the interviewer is checking:** Whether you choose a product you can reason about, and justify it with usage logic.
**Say this in the interview:** "I will pick cricket bats, because cricket is played by far more people in India than tennis. I estimate about 7 million bats a year."

**Clarify first:** Wooden bats only, not plastic tennis-ball toys? (Wooden bats, from basic to professional.) New sales only? (Yes.)
**Approach:** Stock and replacement: owners divided by bat life.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value |
|---|---|
| People who play cricket regularly | 6 crore |
| Share owning a wooden bat | 30% |
| Bat life | 2.5 years |
| Average price | Rs 1,200 |

**Why cricket:** it has the biggest player base and widest price range, so the logic is easy to defend; tennis rackets would give a small number needing a thin owner base.
**Calculation:**
1. Bat owners = 6 crore x 30% = 1.8 crore.
2. Bats bought a year = 1.8 crore / 2.5 = 72 lakh = 7.2 million.
3. Value = 7.2 million x Rs 1,200 = Rs 864 crore.
**Result:** About 7 million bats (range 6 to 9 million for a life of 3 to 2 years), worth about Rs 850 crore.
**Sanity check:** 7.2 million over 140 crore people is one bat per 195 people a year. Think of a club or school buying one bat for every 6 or 7 players every few years.
**Sensitivity:** The owner share (20% to 40%) moves the answer by plus or minus a third.

**Likely follow-ups:** 1) *What if you picked tennis rackets?* Fewer players, perhaps 50 lakh regulars; bring a smaller number. 2) *Which season?* Before summer break.
**Common mistakes / traps:** Not justifying the choice; mixing toy and professional bats; ignoring replacement life.

### Q81 ⭐ 🟡 Estimate the number of hours Indians spend on mobile apps for food ordering in a month.
**Asked at:** commonly asked (no company-specific report found); food-delivery topics appear in the sources, but this wording is not traced.
**What the interviewer is checking:** Whether you move from users to time per user and cross-check with orders.
**Say this in the interview:** "Monthly users times minutes per user. I get about 3 crore hours a month, and I confirm it from the number of orders."

**Clarify first:** Time in the app (browsing, tracking), not eating time? (In-app time.) All food apps? (Yes.) Monthly active users, not downloads? (Active.)
**Approach:** Two routes: users x time; orders x time per order.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value |
|---|---|
| Smartphone users | 70 crore |
| Share using food apps monthly | 12% |
| Sessions per month | 6 |
| Minutes per session | 4 |
| Orders a day (all apps) | 40 lakh |
| In-app minutes per order (browse, track, pay) | 15 |

**Calculation:**
1. Active users = 70 crore x 12% = 8.4 crore.
2. Minutes each = 6 x 4 = 24, which is 0.4 hours.
3. Hours = 8.4 crore x 0.4 = 3.36 crore hours.
4. Orders route: 40 lakh x 30 = 12 crore orders; x 15 min = 180 crore minutes = 3 crore hours.
**Result:** About 3 crore hours a month (30 to 34 million; range 2 to 5 crore).
**Sanity check:** 12 crore orders over 8.4 crore users is 1.4 orders per user per month, low but plausible since many users order rarely.
**Sensitivity:** Minutes per session and the share of users, each about plus or minus 30%.

**Likely follow-ups:** 1) *Why only the active users?* Downloads do not mean use. 2) *Which numbers could the company give?* Session length and monthly active users.
**Common mistakes / traps:** Counting eating time; using app downloads; mixing daily and monthly figures.

### Q82 ⭐ 🟡 A shopkeeper says he sells 120 samosas on a weekday and 200 on a weekend day. Estimate his monthly samosa sales and state how you would extend this to the whole locality.
(These numbers are exercise inputs, not facts.)
**Asked at:** commonly asked (no company-specific report found); a basic exercise in the question set.
**What the interviewer is checking:** Whether you handle the weekday and weekend mix correctly and treat one shop as a sample, not the whole truth.
**Say this in the interview:** "A 30-day month has about 22 weekdays and 8 weekend days, giving about 4,240 samosas, roughly 4,300 on a long-run average. For the locality I would sample shops by size and scale up."

**Definition in plain words:** Monthly sales = weekday count x weekday sales + weekend-day count x weekend sales.
**Worked answer:**
1. A 30-day month has 22 weekdays and 8 weekend days (4 weekends).
2. Weekdays: 22 x 120 = 2,640.
3. Weekend days: 8 x 200 = 1,600.
4. Total = 4,240 samosas.
5. Long-run average: 4.345 weeks a month x (5 x 120 + 2 x 200 = 1,000 a week) = 4,345.
**Result:** About 4,300 samosas a month (4,240 for a 30-day month with 8 weekend days).
**Extending to the locality:** (a) Count samosa sellers, for example 30 (assumed). (b) Group them: 5 big shops at 7,000 a month, 15 medium at 4,300, 10 small at 2,000 (assumed). (c) Total = 35,000 + 64,500 + 20,000 = 1,19,500, about 1.2 lakh a month. (d) Check: for 50,000 residents that is 2.4 samosas per person per month, plausible. (e) Allow for visitors and office crowds nearby.
**Check:** 4,240 / 30 = 141 a day average, between 120 and 200 as it should be. Month length matters little (a 31-day month with 9 weekend days gives 4,440).
**Caveats:** One shop is not representative; a shopkeeper's claim is a self-report (ask to see supply records); festivals and rain shift sales.

**Likely follow-ups:** 1) *What if the shopkeeper is exaggerating?* Check the oil, flour and gas used. 2) *Which shops would you sample?* One from each size group.
**Common mistakes / traps:** Multiplying 120 x 30 or 200 x 30; extending one shop to the whole locality without segmenting; ignoring seasonal effects.

### Q83 ⭐ 🟡 How do you use a small real data sample, such as 50 shop surveys, to improve a market-size guesstimate?
**Asked at:** commonly asked (no company-specific report found); a method question.
**What the interviewer is checking:** Whether you can turn a small sample into a corrected assumption with a confidence range and fair weights.
**Say this in the interview:** "I would replace my guessed inputs with the sample average, show a range, and weight the shop types to match the real mix. That prevents bias."

**Explain simply:**
- Use the sample to replace one assumption (for example daily sales per shop), not the whole model.
- Report a range, not a single figure: the average plus or minus about two standard errors (a standard error is the spread of the sample divided by the square root of the sample size).
- Weight shop types by how common they are, because surveys over-visit big shops.
**Worked mini-example (made-up exercise inputs):** 50 surveyed shops sell an average of 80 units a day with a spread (standard deviation) of 40.
1. Standard error = 40 / square root of 50 = 5.66.
2. 95% range = 80 plus or minus 1.96 x 5.66 = about 69 to 91.
3. My earlier guess of 100 is outside this range, so I lower it.
4. Shop types: 30 small shops average 50, 15 medium 90, 5 large 230. Simple sample average = (1,500 + 1,350 + 1,150) / 50 = 80, matching step 1.
5. If the real mix is 70% small, 25% medium, 5% large, the weighted average = 0.7 x 50 + 0.25 x 90 + 0.05 x 230 = 69. The simple average of 80 overstates by about 16%.
**Practice step:** Take any guesstimate you made, pick one input, survey ten people or shops and see how far the answer moves.

**Likely follow-ups:** 1) *Is 50 enough?* For the average yes, if the shops are chosen fairly; with 200 shops the range halves from plus or minus 11 to plus or minus 5.5. 2) *What if the sample is biased?* Say so, and weight or re-sample.
**Common mistakes / traps:** Trusting a convenience sample; using a simple average when shop sizes differ; reporting one number with no range.

### Q84 ⭐ 🟡 What mistakes do candidates commonly make in market-size guesstimates, and how do you avoid them?
**Asked at:** commonly asked (no company-specific report found); a method question. Sources suggest Mu Sigma-style rounds grade structure and assumptions (prep-site claim, unverified).
**What the interviewer is checking:** Whether you know the habits that sink an estimate and have a routine to avoid them.
**Say this in the interview:** "The big mistakes are skipping clarification, mixing units, giving one unexplained number, and skipping the sanity check. I follow a fixed routine to avoid them."

**Explain simply:**
- No clarification: ask what is being sized, where, and for what year, before starting.
- Unit mix-ups: people versus households, units versus rupees, lakh versus crore. Households are about 31 crore if there are 4.5 people each, not 140 crore; mixing them is a 4.5 times error.
- Over-segmenting: ten tiny segments cost time; use three or four.
- Unexplained assumptions: say why each number is plausible.
- Not testing: always check from a second route or per-person scale.
- Defending a number blindly: if the interviewer challenges, revise calmly.
**Worked mini-example:** Estimating gym membership with total population 140 crore x 5% = 7 crore members is an error; most people are children or rural. Restricting to urban 18-to-45 (about 20 crore) x 5% = 1 crore members is more sensible. The scope error alone caused a seven-times overstatement.
**Practice step:** Take one guesstimate and list the units on every line. Then write the final answer in a sentence with its range.

**Likely follow-ups:** 1) *How do you manage the time?* Spend about 20% clarifying, 50% calculating, 30% on checks. 2) *Should the number be precise?* No, round and give a range.
**Common mistakes / traps:** Silent calculation (think aloud); false precision such as 3,87,421; ignoring the interviewer's hints.

### Q85 ⭐ 🟡 Estimate the market for corporate gifting during Diwali in India.
**Asked at:** commonly asked (no company-specific report found).
**What the interviewer is checking:** Whether you segment buyers (large, mid, small companies) and use budgets per tier.
**Say this in the interview:** "I will split companies by size, apply a gifting budget to each, and then sanity check per employee. I get about Rs 15,000 to 17,000 crore."

**Clarify first:** Gifts for employees, clients and vendors all? (Yes.) The Diwali season only? (Yes, one season.) Value at buyer's spend? (Yes.)
**Approach:** Bottom-up by company tier, cross-checked per employee.
**Assumptions (all assumed / approximate, unverified):**

| Tier | Companies | Budget each |
|---|---|---|
| Large | 4,000 | Rs 2 crore |
| Mid | 40,000 | Rs 12 lakh |
| Small (with gifting culture) | 4 lakh | Rs 1 lakh |

**Calculation:**
1. Large: 4,000 x Rs 2 crore = Rs 8,000 crore.
2. Mid: 40,000 x Rs 12 lakh = Rs 4,800 crore.
3. Small: 4 lakh x Rs 1 lakh = Rs 4,000 crore.
4. Total = Rs 16,800 crore.
**Result:** About Rs 17,000 crore (range Rs 10,000 to 20,000 crore).
**Sanity check:** Per employee: 6 crore organised-sector employees x Rs 1,500 gift = Rs 9,000 crore; add about 50% for client and vendor gifts to get Rs 13,500 crore, near the above.
**Sensitivity:** The large-tier budget is the biggest lever (moving it from Rs 2 crore down to Rs 1 crore, or up to Rs 3 crore, changes the total by Rs 4,000 crore either way).

**Likely follow-ups:** 1) *Which categories?* Sweets, dry fruits, hampers, vouchers; ask for a split. 2) *How do you size one gifting startup's share?* A fraction of mid-tier buyers who order online.
**Common mistakes / traps:** Counting only employee gifts; assuming every small firm gifts; double counting gifts bought by an HR team that also appear in the client budget.

### Q86 ⭐ 🟡 Estimate the number of sim cards sold in a city of 1 crore people in a year.
**Asked at:** commonly asked (no company-specific report found); telecom sizing is a common pattern, but this wording is not traced.
**What the interviewer is checking:** Whether you include replacement behaviour (dual SIMs, churn) and not just the number of people.
**Say this in the interview:** "SIM sales come from replacement, since people hold more than one SIM and change them. I get about 50 lakh a year and I confirm it from retailers."

**Clarify first:** New activations from retail, not upgrades of existing numbers? (New SIM cards.) All operators? (Yes.) Prepaid and postpaid? (All.)
**Approach:** Stock divided by life, plus new users; cross-check from shops.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value |
|---|---|
| Population | 1 crore |
| Mobile users (12 and over) | 80% = 80 lakh |
| SIMs held per user | 1.6 |
| Life of a SIM | 2.5 years |
| New users a year | 1.5% of population |
| SIM retailers | 4,000, selling 3.5 a day |

**Calculation:**
1. SIMs in use = 80 lakh x 1.6 = 128 lakh.
2. Replacement per year = 128 lakh / 2.5 = 51.2 lakh.
3. New users = 1 crore x 1.5% = 1.5 lakh; total = 52.7 lakh.
4. Retail route: 4,000 x 3.5 x 365 = 51.1 lakh.
**Result:** About 50 lakh SIMs a year (range 44 to 66 lakh for a life of 3 to 2 years, new users included).
**Sanity check:** 50 lakh for a population of 1 crore is half a SIM per person a year, consistent with a 2 to 3 year SIM life.
**Sensitivity:** SIM life is the key assumption: 3 years gives 44 lakh, 2 years gives 66 lakh.

**Likely follow-ups:** 1) *Does mobile number portability matter?* Switching networks while keeping the number still needs a new SIM; included. 2) *Do eSIMs change it?* Slowly; ignore for now.
**Common mistakes / traps:** Using population as the SIM count; ignoring dual SIM; forgetting replacement.

### Q87 ⭐ 🔴 Estimate the market size for cattle trading in India, as if Flipkart were considering entering it.
**Asked at:** Flipkart cattle-trading entry is mentioned in candidate reviews and prep-site summaries in the sources (snippet-level, unverified); the approach matters more than the number.
**What the interviewer is checking:** Whether you size the total market, narrow to what a platform could serve, and mention constraints such as regulation.
**Say this in the interview:** "I size total value traded in a year, then the part a platform can address, then its fee income. The market is about Rs 1 lakh crore traded, the platform can address perhaps 10%, and fee income might start near Rs 270 crore."

**Clarify first:** (A mandi is a wholesale market.) Cattle plus buffalo (live dairy and breeding animals)? (Yes, not slaughter or meat.) Gross trade value or commission? (Both.) Rules on cattle transport and sale vary by state, so I flag them as a risk to check.
**Approach:** Funnel: animals, turnover share, price, platform share, fee.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value |
|---|---|
| Cattle and buffalo stock | 30 crore |
| Milch animals | 12 crore (40%) |
| Share of milch animals sold per year | 12% at Rs 60,000 |
| Other animals (young, bulls) | 18 crore |
| Share sold per year | 8% at Rs 15,000 |
| Platform fee | 2.5% |
| Share that could move online | 10% |

**Calculation:**
1. Milch: 12 crore x 12% = 1.44 crore animals x Rs 60,000 = Rs 86,400 crore.
2. Others: 18 crore x 8% = 1.44 crore x Rs 15,000 = Rs 21,600 crore.
3. Animals traded = 2.88 crore; value = Rs 1,08,000 crore (about Rs 1.1 lakh crore).
4. Fee at 2.5% = Rs 2,700 crore; online share of 10% = Rs 270 crore.
**Result:** Total traded about Rs 1.1 lakh crore a year; fee pool if all of that trade moved onto platforms about Rs 2,700 crore; early online fee income about Rs 270 crore (all assumed).
**Sanity check:** 2.88 crore animals traded means about 10% of the herd changes hands each year, consistent with an average holding time of about 10 years for all animals but shorter for milch ones.
**Sensitivity:** Milch animal price and turnover dominate; the online share is a bold assumption.

**Likely follow-ups:** 1) *What would you need to know?* Trust (health, authenticity), transport logistics, mandi relationships. 2) *Which test would you run?* A pilot in one dairy district.
**Common mistakes / traps:** Counting all animals as tradable; no price difference between milch and young animals; ignoring regulation and logistics.

### Q88 ⭐ 🔴 Estimate the market size for a premium pet food brand in Indian metros.
**Asked at:** commonly asked (no company-specific report found); pet food is a gap-fill differentiator in the question set.
**What the interviewer is checking:** Whether you narrow carefully (metros, owners, premium) and quote a realistic spend per pet.
**Say this in the interview:** "Metro households, pet owners, the premium share, and annual spend. I get about Rs 300 crore, with a range of Rs 170 to 470 crore."

**Clarify first:** Which metros? (Eight large metro areas.) Dogs and cats only? (Yes.) Premium means the top price tier, not mass brands? (Yes.)
**Approach:** Funnel from households to premium buyers.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value |
|---|---|
| Metro population | 10 crore |
| Household size | 4, so 2.5 crore households |
| Dog-owning households | 5% = 12.5 lakh |
| Cat-owning households | 2% = 5 lakh |
| Buy packaged food | 50% |
| Of those, premium | 20% |
| Annual premium spend | Rs 18,000 per dog, Rs 15,000 per cat |

**Calculation:**
1. Premium dog owners = 12.5 lakh x 50% x 20% = 1.25 lakh; x Rs 18,000 = Rs 225 crore.
2. Premium cat owners = 5 lakh x 50% x 20% = 0.5 lakh; x Rs 15,000 = Rs 75 crore.
3. Total = Rs 300 crore.
**Result:** About Rs 300 crore a year (range Rs 170 to 470 crore, from 3% dogs and 1% cats to 8% dogs and 3% cats).
**Sanity check:** Rs 18,000 a year is Rs 1,500 a month, about 4 kg at Rs 375 a kg, believable for a small to medium dog.
**Sensitivity:** The pet ownership share matters most; the premium share is the second lever.

**Likely follow-ups:** 1) *What about treats and supplements?* Add as a separate line. 2) *Which channels?* Online and pet stores; ask for the channel split.
**Common mistakes / traps:** Counting all households; ignoring pets fed home food; mixing price of mass and premium brands.

### Q89 ⭐ 🔴 Estimate the market for in-company skilling programmes for data analysts in India per year.
HR flavour: L&D budgets for analytics upskilling.
**Asked at:** commonly asked (no company-specific report found); HR-flavoured gap-fill question.
**What the interviewer is checking:** Whether you size the training spend of firms (learning and development, L&D) and separate in-house from outsourced spend.
**Say this in the interview:** "Analysts in companies with formal L&D times training spend per head, then the share bought from vendors, plus reskilling of non-analysts. I get about Rs 830 crore."

**Clarify first:** Training for existing analysts, or also reskilling others into analysts? (Both.) Only spend paid to outside vendors? (Yes, in-house trainer time excluded.) Corporate budgets, not individual learners? (Corporate.)
**Approach:** Bottom-up from the people being trained.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value |
|---|---|
| Analysts employed | 5 lakh (from {{Q37}}) |
| In firms with formal L&D | 70% = 3.5 lakh |
| Training spend per analyst a year | Rs 20,000 |
| Share bought from vendors | 50% |
| Non-analysts reskilled a year | 8 lakh at Rs 12,000, 50% vendor |

**Calculation:**
1. Total analyst training = 3.5 lakh x Rs 20,000 = Rs 700 crore.
2. Vendor share = Rs 350 crore.
3. Reskilling vendor spend = 8 lakh x Rs 12,000 x 50% = Rs 480 crore.
4. Total = Rs 830 crore.
**Result:** About Rs 830 crore a year (range Rs 415 to 1,245 crore, plus or minus 50%).
**Sanity check:** Alternative (assumed): 5,000 companies x Rs 20 lakh each = Rs 1,000 crore; same order of magnitude.
**Sensitivity:** Spend per head (Rs 10,000 to Rs 30,000) moves the total from about Rs 655 to 1,005 crore; the reskilling line (Rs 480 crore) is then the larger piece.

**Likely follow-ups:** 1) *What would raise it?* A skills shortage or a push for AI tools. 2) *Who competes?* Online platforms and consulting firms; ask for a competitor list.
**Common mistakes / traps:** Including college students; counting total L&D spend rather than analytics only; double counting in-house and vendor spend.

### Q90 ⭐ 🔴 Estimate how many quick-commerce grocery dark stores Hyderabad can support.
**Asked at:** commonly asked (no company-specific report found); the sources mention Hyderabad data only as background, and quick-commerce is a gap-fill topic.
**What the interviewer is checking:** Whether you test both demand (orders) and supply (geography), and take the binding limit.
**Say this in the interview:** "A dark store is a small warehouse serving only delivery orders. Demand says about 100 stores across all platforms; covering the city takes about 100 stores for even one platform. So I say about 100 in total, which means several platforms would each run below break-even."

**Clarify first:** All platforms combined, or one? (All.) The city only, not the whole metro region? (The urban core, about 1 crore people.) Break-even throughput of a store? (Assume 1,000 orders a day.)
**Approach:** Demand-led count, checked by coverage area.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value |
|---|---|
| Households | 25 lakh |
| Addressable (income, app use) | 40% = 10 lakh |
| Active quick-commerce households | 5 lakh (half of addressable; the same 20% of households as {{Q46}}) |
| Orders per household per month | 6 |
| Orders per store per day to break even | 1,000 |
| Urban area covered | 400 sq km; one store covers 4 sq km |

**Calculation:**
1. Orders per month = 5 lakh x 6 = 30 lakh; per day = 1 lakh.
2. Stores supported = 1 lakh / 1,000 = 100.
3. Coverage: 400 / 4 = 100 stores for one platform to cover the city; three platforms = 300.
**Result:** About 100 dark stores in total (range 80 to 125), demand-limited; geography alone would allow up to about 300. ({{Q46}} used 150 stores at 658 orders a day each, which is below this break-even, so the city may already be over-supplied under these assumptions.)
**Sanity check:** 100 stores for 25 lakh households is one store per 25,000 households, about 4 sq km each over 400 sq km, which looks plausible. Brokerage estimates reported in 2026 put real throughput at roughly 1,100 to 2,100 orders a store a day (estimates, not company figures), so 1,000 to break even is a plausible scale.
**Sensitivity:** Break-even orders (800 gives 125 stores; 1,200 gives 83).

**Likely follow-ups:** 1) *What if delivery must be even faster?* Each store can serve a smaller area, so more stores are needed for the same city. 2) *What data would you request?* Real orders per store from a platform.
**Common mistakes / traps:** Counting only geography; ignoring that platforms overlap; unstated break-even.

### Q91 ⭐ 🔴 A client asks you to size the market for a new cold-chain startup for vegetables. How do you structure the estimate and what data would you request?
**Asked at:** commonly asked (no company-specific report found); a structure-first sizing case.
**What the interviewer is checking:** Whether you build a funnel from production to the startup's reachable revenue, and know the data to request.
**Say this in the interview:** "I walk from production to perishables to what cold chain can serve and the price per kg. Illustratively that gives about Rs 1,900 crore for the reachable market, and I list the data I need."

**Clarify first:** Which vegetables? (High-perishable: leafy greens, tomatoes.) Which stage: farm to market, or market to retail? (Farm to city market.) Revenue is a service fee per kg? (Yes.)
**Structure:** Production, marketed share, perishable share, cold-chain penetration today, startup's reachable share, price per kg.
**What I would check, in order:** (1) Production and marketing data by state. (2) Post-harvest loss by crop. (3) Current cold-chain capacity and use. (4) Price per kg that farmers and buyers will pay. (5) Competitor pricing.
**Numeric work (illustrative, all assumed, unverified):**
1. Production 200 million tonnes; marketed 80% = 160 million tonnes.
2. High-perishable 40% = 64 million tonnes.
3. Reachable in the next years 10% = 6.4 million tonnes.
4. Fee Rs 3 per kg: 6.4 million tonnes = 640 crore kg; x Rs 3 = Rs 1,920 crore.
5. Range: reachable 6% to 15% gives Rs 1,150 to 2,880 crore.
**If the data shows...:** Low current penetration but high loss means a strong need; buyers unwilling to pay Rs 3 a kg means the model needs a different payer (retailers or exporters).
**Recommendation:** Start with one cluster and one crop, test willingness to pay, and measure loss reduction and price per kg.

**Likely follow-ups:** 1) *Why start with a city cluster?* Density lowers cost per kg. 2) *Which metric proves success?* Wastage cut in percentage points and revenue per kg.
**Common mistakes / traps:** Sizing all agriculture; ignoring who pays; no data request.

### Q92 ⭐ 🔴 You estimated a market at 50,000 crore rupees and the client says the real figure is 10,000 crore. How do you respond and revise?
**Asked at:** commonly asked (no company-specific report found); a reconciliation scenario.
**What the interviewer is checking:** Whether you stay calm, find where the gap comes from, and revise with evidence rather than defend or cave in.
**Say this in the interview:** "A five times gap is large, so I would first align definitions, then compare my drivers with theirs one by one to find which accounts for the difference."

**Clarify first:** What does their number cover (revenue or gross value, which year, which segments)? How was it calculated and from which source? Is my scope the same?
**Structure:** Write both estimates as the same chain (users x share x price) and compare each link.
**What I would check, in order:**
1. Definitions: total potential market versus the part that can actually be served; retail value versus company revenue.
2. Units: a lakh versus crore slip would give 100 times, so it cannot explain a 5 times gap.
3. Drivers: for instance a 5 times gap could split as 2 times in users, 1.5 times in share and 1.67 times in price (2 x 1.5 x 1.67 = 5).
4. Source quality for each of their inputs.
**If the data shows...:** One driver explains most of the gap: adopt the better-evidenced value for it. Gap is only definitions: restate both under one definition. Both defensible: present a range, 10,000 to 50,000, with the conditions for each end.
**Numeric work:** 50,000 / 10,000 = 5 times; if the client's users and price are confirmed, I revise my user and price inputs, which brings the estimate to about 10,000 to 15,000 crore.
**Recommendation:** Revise openly, document what changed and why, and propose a data check (for example 20 customer calls) to settle the open driver.

**Likely follow-ups:** 1) *What if the client is wrong?* Ask for their source politely; the number could be a serviceable market only. 2) *Does it hurt credibility to revise?* No, revising on evidence builds it.
**Common mistakes / traps:** Defending a number; accepting theirs without questions; changing everything at once.

### Q93 ⭐ 🔴 Estimate the market size for an employee wellness app sold to Indian companies with more than 1,000 staff.
HR flavour.
**Asked at:** commonly asked (no company-specific report found); HR-flavoured gap-fill question.
**What the interviewer is checking:** Whether you size a B2B market from number of companies and employees, with price per employee and adoption.
**Say this in the interview:** "Eligible employees times price per employee per year times the share of companies who buy. I get about Rs 270 crore of actual spend and Rs 1,080 crore of full potential."

**Clarify first:** Annual subscription revenue from companies? (Yes.) Priced per employee per year? (Yes.) Which services: mental health, fitness, health checks? (An app bundle.)
**Approach:** Bottom-up B2B.
**Assumptions (all assumed / approximate, unverified):**

| Input | Value |
|---|---|
| Companies with over 1,000 staff | 6,000 |
| Average staff each | 3,000 |
| Price per employee per year | Rs 600 (Rs 50 a month) |
| Companies buying | 25% |

**Calculation:**
1. Employees = 6,000 x 3,000 = 1.8 crore.
2. Full potential = 1.8 crore x Rs 600 = Rs 1,080 crore.
3. With 25% adoption: 45 lakh employees x Rs 600 = Rs 270 crore.
**Result:** Potential Rs 1,080 crore; realistic spend about Rs 270 crore a year (range Rs 160 to 760 crore, from 15% adoption at Rs 600 to 35% at Rs 1,200).
**Sanity check:** Rs 600 a year is under Rs 2 a day, a plausible HR benefit cost.
**Sensitivity:** Adoption and price both matter; employee count is the most solid.

**Likely follow-ups:** 1) *What drives adoption?* Employee usage and visible results (for example, lower attrition). 2) *How would you reduce churn?* Show engagement data to the HR head.
**Common mistakes / traps:** Counting all employees as users; ignoring that only some companies buy; not stating the price basis.

### Q94 ⭐ 🔴 Estimate the annual market for background-verification checks on new hires in India.
HR flavour.
**Asked at:** commonly asked (no company-specific report found); HR-flavoured gap-fill question.
**What the interviewer is checking:** Whether you count joiners, the share verified, checks per person, and a blended price.
**Say this in the interview:** "New joiners times share verified times checks per person times price per check. I get about 3.6 crore checks and Rs 900 crore."

**Clarify first:** Verification by a vendor, not in-house? (Yes.) Which checks: identity, address, education, past employment, criminal records? (Yes.) Gig platform onboarding included? (Yes, under blue-collar.)
**Approach:** Two segments, with different check counts.
**Assumptions (all assumed / approximate, unverified):**

| Input | White-collar | Blue-collar and gig |
|---|---|---|
| New joiners a year | 90 lakh | 1.5 crore |
| Share verified | 70% | 35% |
| Checks each | 4 | 2 |

Average price per check: Rs 250 (low for identity checks, higher for criminal and education checks).
**Calculation:**
1. White-collar: 90 lakh x 70% = 63 lakh people x 4 = 2.52 crore checks.
2. Blue-collar: 1.5 crore x 35% = 52.5 lakh x 2 = 1.05 crore checks.
3. Total = 3.57 crore checks.
4. Value = 3.57 crore x Rs 250 = Rs 892 crore.
**Result:** About 3.6 crore checks, about Rs 900 crore a year (range Rs 535 to 1,250 crore, with a price of Rs 150 to 350).
**Sanity check:** 3.57 crore checks over 1.15 crore verified people is about 3.1 checks per person, consistent with the mix. The Rs 250 blended price is dominated by cheap checks.
**Sensitivity:** Price per check is the biggest lever (Rs 150 to Rs 350 gives Rs 535 to Rs 1,250 crore); share verified is the second.

**Likely follow-ups:** 1) *How would you use the HR data?* Hiring volume by role from HR systems. 2) *Does verification delay joining?* Yes; turnaround time is a key service metric.
**Common mistakes / traps:** Assuming all hires are verified; one price for all checks; ignoring blue-collar and gig volumes.

