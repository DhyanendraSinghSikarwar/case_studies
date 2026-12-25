# Do discounts really pay for themselves

Source: case_studies/ecommerce/cs08_price_elasticity_discounts.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 8). Data folder: case_studies/ecommerce/data/cs08.

## In 30 seconds
We asked how much sales rise when price falls, whether a "percent off" badge is a real sale, and whether discounts earn money. A naive method said price hardly matters, which was badly wrong. Better methods got close to the truth. With our assumed costs, platform funded promotions lost money.

## The business problem
Marketplaces discount all year. Sellers change price when demand changes, so simple comparisons mislead. Some "off" badges are against an inflated list price.

## The data
The data is simulated, with 600 products in 8 categories over a year. Evidence for this case is weak: the only public source is an outside study of Flipkart prices with no sales data. It is not any company's system.

## How we solved it
1. We showed how a simple price against sales regression fails.
2. We used fixed effects, then an instrument: supplier cost changes that move price but not demand.
3. We checked with a random price test.
4. We estimated each category's sensitivity.
5. We measured the sale week lift and the dip after it.
6. We tested the badge against a product's own usual price.
7. We turned it into profit under assumed costs.

## What we found
Elasticity is the percent change in units for a one percent change in price. The truth here averaged about minus 2. The naive method said minus 0.24. The instrument said minus 1.94 and the random test minus 2.00.

All categories respond strongly. Mobiles least, about minus 1.4, and mobile accessories most, about minus 2.7.

A sale week lifted units by about 64 percent, then they fell about 16 and 8 percent in the next two weeks. Net over three weeks was about plus 14 percent, while the simulated truth was plus 18.

Only about a quarter of big "off" badges were real price cuts.

With a 17 percent take rate and the platform paying part of the cut, every category lost money. Stopping those promotions is worth about 136 crore rupees a year, range 106 to 160, on 30,000 crore of sales.

## What the business should do
Stop using naive regressions for pricing. Stop platform funded promotions that cannot break even, or have sellers fund them. Test prices in sale weeks. Judge a sale against the item's usual price, not the list price.

## Limits
Take rate, funding share and sales volume are assumptions. The benefit of winning new customers and ad income are left out, which favours discounts in real life. The net lift was underestimated.

## Likely questions
Q: Why is the simple regression wrong?
A: Sellers set price in response to demand. So price and sales move together for other reasons.

Q: What is an instrument?
A: Something that changes price but does not affect demand in any other way. Here it is supplier cost.

Q: Why not just run experiments everywhere?
A: Experiments are clean but slow and costly. Use them to check the cheaper methods.

Q: Why did the fixed effects model look right?
A: Two errors seemed to cancel in this data. I would not trust that in real data.

Q: What about the dip after a sale?
A: Some buying is pulled forward. So judge a promotion over several weeks, not one.

Q: How big should a price test be?
A: About 90 products for eight weeks in a category, to pin the elasticity within 0.3.

Q: Would you stop all discounts?
A: No. Seller funded discounts are about break even here, and new customers matter. I would test before stopping.

## Words explained
Elasticity: how strongly demand reacts to price.
MRP: the printed maximum retail price.
Take rate: the platform's share of each sale.
Break even: the point where gain equals cost.
