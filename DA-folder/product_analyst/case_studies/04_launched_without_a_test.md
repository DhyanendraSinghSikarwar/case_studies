# Case study 4. It was launched without a test. Did it work?

- **You will learn:** difference in differences, how to check that a comparison is fair, and how to speak about cause when there was no A/B test.
- **Time:** 90 minutes.
- **You need:** Python or Excel, and `practice_data/case_4_instant_refund.csv`.
- **Note:** the company and all numbers are made up for teaching. The true effect is planted, so that you can check yourself.

## The situation

SabziCart delivers vegetables in four cities. If something is bad, customers used to wait five days for the refund. In week 9, **Hyderabad** switched to **instant refunds**. The other cities did not. Nobody planned a test.

Now the head of Hyderabad says: "The share of customers who order again within 30 days rose from 30.9% to 34.3%. That is 3.4 points. Roll it out everywhere!"

Instant refunds cost money, because some people will claim without a reason. The company asks you: how much of the 3.4 points did the refund really bring?

The file has 16 weeks for four cities: customers, and how many of them ordered again within 30 days.

## Stop and try

1. Work out before and after for all four cities.
2. Write down why "before against after" in Hyderabad alone is not enough.
3. Give your best guess of the true effect. 30 minutes.

## The approach

**Before against after is weak**, because many things change with time: the season, a festival, a new app version, prices.

**City against city is weak too**, because the cities were different from the start.

Put the two together: compare **how much Hyderabad changed** with **how much the others changed**. This is called **difference in differences**. The others tell us what would have happened in Hyderabad without the instant refund.

It rests on one big assumption: without the change, Hyderabad would have **moved like the others**. Not the same level, but the same movement. So the most important work is to check that.

## The worked answer

The code is in `solutions/case_4_instant_refund.py`.

**1. How much did each city change?**

| City | Before (weeks 1 to 8) | After (weeks 9 to 16) | Change |
|---|---|---|---|
| **Hyderabad** | 30.9% | 34.3% | **+3.41** |
| Chennai | 29.5% | 31.3% | +1.81 |
| Kolkata | 27.1% | 29.1% | +2.01 |
| Pune | 32.0% | 33.8% | +1.84 |

Every city went up. Something else is lifting all of them.

**2. The estimate.** The usual change is the average of the other three: +1.88 points. So the effect is 3.41 - 1.88 = **+1.5 points**. Less than half of what the head of Hyderabad said.

**3. Is the comparison fair?** Three checks.

- **Same movement before.** In weeks 1 to 8, the gap between Hyderabad and the others stayed between 1.0 and 2.0 points, with almost no trend. Good.
- **Fake launch.** Pretend that the launch was in week 5 and use only weeks 1 to 8. The answer should be zero. It is +0.14. Good.
- **Fake cities.** Do the same sum for each other city, as if it had launched. The answers are -0.11, +0.18 and -0.07. So the usual noise is about 0.2, and 1.5 stands far above it. Good.

**4. What could still fool us?** Something that happened **only in Hyderabad** from week 9: a price cut, a new warehouse, a competitor that closed. No calculation can find that. Ask the city team.

**5. Is it worth it?** 1.5 points of about 42,000 customers a week is about 640 more returning customers a week. Compare what they bring with what the wrong refunds cost. Ask finance for both numbers before you recommend anything.

**My recommendation:** a careful yes. The effect looks real and useful, but it is half of the claimed size. Roll out to **two more cities and keep one back** for eight weeks. Then we learn more, and we still have a comparison.

## Say it in an interview

"There was no A/B test, so I compared the change in the launch city with the change in three others. Hyderabad rose 3.4 points, but the others rose 1.9 on their own, so I give the refund about 1.5. I checked that the cities moved alike before, and I ran the same sum on a fake date and on fake cities. Both gave almost zero. I would still ask the city team whether anything else happened there that week."

## Practice questions

1. Do it in Excel with a pivot table and one formula.
2. Before the launch, Hyderabad had already been growing faster than the others. What happens to your estimate?
3. Members of a loyalty plan spend twice as much as others. Does the plan double the spend?
4. The worst ten delivery areas got training. Next month they are better. Why may the training have done nothing?
5. When is an A/B test better than this method, and when is it not possible?

## Answers

1. City in rows, period in columns, sums of both number columns, then rate = sum / sum. Effect = (Hyderabad after - before) - average of (others after - before).
2. It is too high. A part of the growth would have come anyway. Look for cities with the same trend, or take the earlier trend out first.
3. No. People who already spend a lot are the ones who join. Compare people who were offered the plan with people who were not, or look at the same person before and after joining together with similar people who did not join.
4. The worst areas are partly just unlucky in that month. Next month they move back towards their usual level by themselves. This is regression to the mean. Keep some bad areas without training as a comparison.
5. A test is better whenever you can split people by chance. It is not possible when the change is for a whole city, when people would see both versions and get angry, or when it has already happened.
