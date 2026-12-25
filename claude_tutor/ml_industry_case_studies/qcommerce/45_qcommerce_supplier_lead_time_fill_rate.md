# Predicting when suppliers deliver and how much
Source: ml_industry_case_studies/qcommerce/45_qcommerce_supplier_lead_time_fill_rate.md

## In 30 seconds
Planning uses one average delivery time per supplier, but deliveries are often late or short. The plan predicts a range of arrival time and the share delivered for each order, and warns buyers. The case expects about 6.4 crore rupees a year.

## The business problem
Jhatpat is a made up company with about 420 suppliers. Promised delivery is 2 days, actual is 2.6. Only 86 percent of ordered units arrive. Short supply loses about 109 crore rupees of sales.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use purchase orders, receipts, supplier history, order size, season, routes and dispatch updates. Many suppliers have very few orders.

## How we solved it
1. Keep orders not yet received. We know they have taken at least this long, and dropping them hides the worst delays.
2. Blend each small supplier's record with similar suppliers. This is partial pooling.
3. Predict the middle and the 90th percentile of arrival time.
4. Use survival models to update open orders daily.
5. Predict the delivered share and flag late or short risk.
6. Match each risk to an action: order earlier, order more, or split between suppliers.
7. Test in 2 hubs for 8 weeks.

## What we found
These are targets and assumptions.
Three more points of fill rate are worth about 4.7 crore. Ten percent less safety stock saves about 1.1 crore. Less spoilage adds about 0.6 crore. Total is about 6.4 crore.

## What the business should do
Run silently for 4 weeks first. Use scores for planning before any penalty, and record reasons for supplier changes.

## Limits
Promised dates are often optimistic. Receipt dates can be entered late. Floods and strikes cannot be learned well.

## Likely questions
Q: Why not just the average per supplier?
A: It hides product, season and order size, and gives no spread.

Q: Why not one model per supplier?
A: Small suppliers have too little data.

Q: Why does spread matter?
A: Safety stock protects against late arrivals, so it depends on how much times vary.

Q: Why not deep sequence models?
A: There is too little data for each supplier.

Q: What is censoring?
A: An order still on the way. We only know it has taken at least this long.

Q: When should we use two suppliers?
A: Only when the expected lost margin is above the extra price. In the case's own example it is not worth it.

Q: Could suppliers game the score?
A: Yes, by promising later dates. So keep a standard promise and an appeals route.

Q: How is this different from demand forecasting?
A: That predicts what customers buy. This predicts whether stock arrives.

## Words explained
Lead time: days from order to receipt.
Fill rate: share of ordered units delivered.
Safety stock: extra stock for surprises.
Partial pooling: borrowing information from similar cases.
Survival model: a model for time until an event, even unfinished ones.
Calibration: 90 percent of orders really arrive within the 90 percent estimate.
