# Case study 2. Orders fell by 11%. Find out why

- **You will learn:** a fixed order of steps for any "the number dropped" question, cutting a funnel, and measuring how much a cause explains.
- **Time:** 90 minutes.
- **You need:** SQL or Excel, and `practice_data/case_2_orders_fell.csv`.
- **Note:** the app and all numbers are made up for teaching. The fault is planted, so that you can find it.

## The situation

It is Monday, 16 November. The food app QuickThali had 145,861 orders in the week of 2 November and 129,328 in the week of 9 November. The head of product writes: "Orders are down 11%. The Pune team says it is the rain. Is it?"

The file has one row per day, city, app version and customer type, with five counts: app opens, menu viewed, added to cart, started payment, order placed.

## Stop and try

Open the file. Before you calculate anything, write down five possible reasons. Then find the real one. Give yourself 45 minutes.

## The approach

Use the same six steps every time. In an interview, say them aloud before you start.

1. **Is it real?** Same definition, all data loaded, whole weeks compared with whole weeks?
2. **How big, and since when?** One bad day, or a slow slide?
3. **Which part of the number?** Orders = app opens x the rate of each step.
4. **Who?** Cut the broken part by city, app version, customer.
5. **What happened then?** Releases, prices, campaigns, weather, holidays, competitors.
6. **How much does it explain?** A cause that explains 5% of the fall is not the answer.

## The worked answer

The queries are in `solutions/case_2_orders_fell.sql`.

**1 and 2. Real, and it slides.** Both weeks have seven days and the same weekdays. Orders per 100 app opens fell from 21.5 to 19.3. Day by day, the payment step gets worse every day: 90% on Monday, 79% on Sunday. Rain does not get worse in such a straight line.

**3. Which part?**

| Step | Week 1 | Week 2 |
|---|---|---|
| Open to menu | 66.4% | 66.3% |
| Menu to cart | 43.5% | 43.3% |
| Cart to payment | 80.0% | 80.1% |
| **Payment to order** | **93.0%** | **83.6%** |

Three steps did not move. People want food as much as before. They press "Pay", and the order does not happen.

**4. Who?** Cut only the broken step.

| Cut | Week 1 | Week 2 |
|---|---|---|
| Hyderabad | 93.1% | 83.6% |
| Bengaluru | 92.9% | 83.6% |
| Pune | 93.0% | 83.3% |
| New customers | 92.8% | 83.8% |
| Returning customers | 93.0% | 83.5% |
| iOS | 93.1% | 93.0% |
| Android 8.1 | 92.9% | 92.8% |
| **Android 8.2** | not out yet | **65.9%** |

All cities and customer types fell alike, so the cause is not a city or a kind of customer. One app version stands out. When a cut shows the same fall everywhere, it is the wrong cut. Move on.

**5. What happened?** Version 8.2 came out on 9 November and reached more phones each day. That fits the slide.

**6. How much?** Suppose people on 8.2 had paid as well as people on 8.1 in the same week. Then there would have been 14,365 more orders. The whole fall is 16,533. So version 8.2 explains **87%**.

**And the rain?** App opens in Pune fell 4.7%. In the other cities they did not move. So the Pune team saw something real, but it is a small part of the story. Say this kindly: they were not wrong, only not complete.

**What I would do in the next hour**

1. Ask the Android team to stop the rollout of 8.2 and go back to 8.1.
2. Ask for the payment error codes of 8.2, by payment method.
3. Tell the head of product: the cause, the size, what is being done, and when I will report again.
4. Next week: propose an alarm on payment success **by app version**, and a rollout to 5% of phones first.

## Say it in an interview

"First I check that the drop is real. Then I split the number into steps. Here only one step broke, payment to order. I cut that step by city, customer and version. Only Android 8.2 was different, 66% against 93%. That version explains 87% of the fall. I would stop the rollout first and look for the exact bug second."

## Practice questions

1. Do it in Excel: build the version table with a pivot table. Which calculation must you **not** use for the rate column?
2. Orders are down 11%, but every step has the same rate as last week. What do you look at?
3. Overall payment success fell, but it went **up** on both Android and iOS. How can that be?
4. Yesterday's orders are down 30%. It is 10 AM. What is your first question?
5. Revenue is down 8%, orders are the same. Name two causes.

## Answers

1. Do not take the average of the rates in each row. Sum the orders and sum the payments, then divide. In a pivot table, use a calculated field.
2. App opens. Then ask what brings people in: campaigns, notifications, app store ranking, season, tracking of the open event.
3. The mix changed. If Android has a lower rate and its share grew, the total can fall while both parts rise. This is Simpson's paradox.
4. "Is the data complete?" Late loading is the most common reason for a sudden drop in the newest day.
5. People buy cheaper dishes, or discounts are larger. Both lower the money per order.
