# Case study 1. Did the new feature work?

- **You will learn:** choosing a main metric, guardrails, a metric tree, reading a launch, and the trap that catches most beginners.
- **Time:** 60 minutes.
- **You need:** paper and a calculator.
- **Note:** the company and all numbers are made up for teaching.

## The situation

DawaiCart is a medicine delivery app. 120,000 of its customers buy the same medicine every month, for blood pressure or sugar. Many of them order late and miss a few days.

The team builds a **refill reminder**: five days before the strip is empty, the app sends a message with a "Reorder" button.

The product manager asks you two questions:

1. Before the launch: "How will we know that it worked?"
2. After a 30-day test: "Here are the numbers. Do we launch?"

## Stop and try

Take ten minutes. Write down:

- one main metric, with an exact definition
- two guardrails, numbers that must not get worse
- one number that looks good but proves nothing

## The approach

**Step 1. Start from the customer, not from the feature.** What does the customer get when this works? They never run out of medicine. So the metric is about refills on time. It is not about messages or clicks.

**Step 2. Give every metric a job.**

| Job | Question | Metric here |
|---|---|---|
| **Main** | Did the customer get the benefit? | Share of regular buyers who refill on time |
| **Helper** | Did the parts work on the way there? | Reminder delivered, opened, "Reorder" pressed |
| **Guardrail** | Did we break something else? | People who switch off notifications, wrong medicines sent back, orders per customer |

**Step 3. Define it so exactly that two people get the same number.**

"Refill on time" = the customer places an order for the same medicine **no later than the day the last strip runs out**. Bottom of the fraction: all regular buyers whose strip runs out in the test period, **with or without the reminder switched on**.

**Step 4. Connect it to the company's number.** This is a metric tree. Read it from top to bottom.

- **North star: customers who get all their medicines on time each month**
  - Regular buyers
    - new regular buyers
    - regular buyers who stay
  - Share who refill on time, **the reminder works here**
    - knows it is time
    - can reorder in a few taps
    - the medicine is in stock
    - it arrives before the strip is empty

The tree also shows the limits. If the medicine is out of stock, no reminder can help.

**Step 5. Set the rules before you see the result.** Launch if refills on time go up by at least 2 points and the share who switch off notifications rises by no more than 1 point.

## The test result

Half of the 120,000 regular buyers got the feature. 30 days.

| | Without (60,000) | With (60,000) |
|---|---|---|
| Refilled on time | 24,000 (40.0%) | 26,100 (43.5%) |
| Switched off notifications | 1,200 (2.0%) | 1,860 (3.1%) |
| Sent a medicine back | 660 (1.1%) | 680 (1.1%) |

The feature team adds: "Look inside the group with the feature! 21,000 people switched the reminder on, and **71%** of them refilled on time. The others only 29%. The feature raises refills by 42 points!"

## The worked answer

**The main metric went up.** 43.5% - 40.0% = **3.5 points**. The 95% range:

error = 1.96 x square root of (0.40 x 0.60 / 60,000 + 0.435 x 0.565 / 60,000) = 0.56 points

So the true rise is somewhere between **2.9 and 4.1 points**. That is above our line of 2 points. For all 120,000 regular buyers it means about 4,200 more refills on time each month.

**The 42 points are not real.** People who switch on a reminder are the careful ones. They would have refilled more often anyway. The fair comparison is **everyone who was offered** the feature against everyone who was not: 3.5 points. This trap is called **selection bias**.

**A guardrail is broken.** Notifications off went from 2.0% to 3.1%, a rise of 1.1 points. Our limit was 1.0. This matters, because a person who switches off notifications is lost for every later message too.

**My recommendation:** do not launch to everyone yet. The idea works. The way we send it annoys too many people. Send at most two reminders per strip, let people pick the time, and test again for one strip cycle. If the main metric stays above +2 points and the guardrail is inside its limit, launch.

## Say it in an interview

"I started from what the customer gains, so my main metric was the share of regular buyers who refill on time, counted over everyone who was offered the feature. It rose 3.5 points, range 2.9 to 4.1. But 1.1 points more people switched off notifications, above the limit we had set. So I recommended one fix and a second test, and not a full launch."

## Practice questions

1. The manager suggests "number of reminders sent" as the main metric. What do you say?
2. Name a main metric and one guardrail for a "Pay in 3 parts" option in the same app.
3. The rise is 3.5 points after 30 days. After 90 days it is 1 point. Give two possible reasons.
4. The test had 60,000 people per group. With 6,000 per group and the same rates, how wide is the range?
5. What is wrong with "average orders per user" as the main metric here?

## Answers

1. The team controls it completely. We could send ten times more and help nobody. It is a helper number at best.
2. Main: share of people at checkout who complete the order. Guardrail: share of part payments that are not paid back in time.
3. The reminder was new and people stop noticing it (novelty effect). Or a part of the refills was only pulled forward, so the next ones are "on time" without help. Check by looking at each week since the start.
4. Ten times fewer people makes the range about 3.2 times wider (the square root of 10). 0.56 x 3.2 = 1.8 points, so 1.7 to 5.3 points.
5. It mixes regular buyers with people who bought a cough syrup once. The feature cannot change the second group, so its effect is watered down. A few very big buyers also move the average.
