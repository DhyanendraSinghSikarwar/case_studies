# Case study 5. What should we build next?

- **You will learn:** sizing an idea, RICE, unit economics, reading user interviews, looking at competitors, and writing user stories that developers can build from. Three of the five Hyderabad ads I read ask for user stories, a backlog or requirements.
- **Time:** 2 hours.
- **You need:** Excel or paper.
- **Note:** the company and all numbers are made up for teaching.

## The situation

ChaloBus sells bus tickets. The team has room for **one** project this quarter and three ideas on the table:

- **A. Full price from the start.** Today, taxes and fees appear only on the last page.
- **B. Live bus location.** Show where the bus is.
- **C. Seat photos.** Show real pictures of the seats.

The founder loves B. You are asked: "Which one, and why?"

What you know, per month:

| Fact | Number |
|---|---|
| People who search | 1,200,000 |
| People who choose a seat | 420,000 (35%) |
| People who pay | 147,000 (35% of those) |
| What ChaloBus earns per booking | ₹60 |
| Calls "Where is my bus?" | 22,000, at ₹35 each |
| Survey of people who left after choosing a seat | 28% say "the price changed at the end" |
| 12 user interviews | 9 speak about the price at the end, 5 about waiting for the bus, 2 about seat photos |

Work needed: A takes 1 person-month, B takes 4, C takes 1.5.

## Stop and try

Work out what each idea is worth in a month. Write down every guess you make. Then rank them. 30 minutes.

## The approach

1. **Whom does it reach?** Count the people who meet the problem, not all users.
2. **What changes for them?** Write the guess in plain sight.
3. **What is it worth?** People x change x money.
4. **What does it cost?**
5. **How sure are we?** What people do counts more than what they say. A survey counts more than an opinion.

## The worked answer

### Size each idea

**A. Full price from the start**

- 420,000 - 147,000 = 273,000 people leave after choosing a seat.
- 28% blame the price at the end: 76,440 people.
- **Guess:** 15% of them would book if they saw the full price earlier: 11,466 bookings.
- 11,466 x ₹60 = **₹6.9 lakh a month**.

**B. Live bus location**

- 22,000 calls x ₹35 = ₹7.7 lakh a month for calls.
- **Guess:** half of the calls go away: **₹3.9 lakh a month**.
- It may also bring people back. We have no number for that, so we say so and do not add it.

**C. Seat photos**

- 780,000 people search and leave before choosing a seat.
- **Guess:** 1% more choose a seat: 7,800. Of those, 35% pay: 2,730 bookings.
- 2,730 x ₹60 = **₹1.6 lakh a month**.

### Rank with RICE

RICE = Reach x Impact x Confidence / Effort. Impact uses fixed steps: 3 massive, 2 high, 1 medium, 0.5 low, 0.25 very small. Confidence: 100%, 80% or 50%.

| Idea | Reach a month | Impact | Confidence | Effort (person-months) | RICE |
|---|---|---|---|---|---|
| **A** | 273,000 | 1 | 80% | 1 | **218,400** |
| B | 147,000 | 1 | 50% | 4 | 18,375 |
| C | 780,000 | 0.25 | 50% | 1.5 | 65,000 |

By money, the order is A, B, C. By RICE, it is A, C, B. When two methods disagree about second place, that is fine. **Both put A first.** RICE is a way to talk about guesses in the open. It is not a machine that decides.

### Shake the guesses

What if only 5% of the 76,440 people book, and not 15%? Then A brings 3,822 bookings, ₹2.3 lakh a month. It still beats C, and it costs a quarter of B. The choice is safe even if my guess is three times too high.

### Unit economics: do we even earn on a customer?

| | |
|---|---|
| Earned per booking | ₹60 |
| Payment and SMS cost per booking | ₹12 |
| Left per booking | ₹48 |
| Bookings per customer in a year | 2.5 |
| Left per customer in year 1 | ₹120 |
| Share who stay for year 2 | 45%, so ₹54 more |
| **Value of a customer over two years (LTV)** | **₹174** |
| **Cost to win a customer (CAC)** | **₹180** |

ChaloBus pays ₹180 to win ₹174. So buying more traffic loses money. Ideas that turn **existing** visitors into bookings, like A, are the right kind. This one line often impresses an interviewer more than the ranking.

### Look at competitors, in one hour

Take three apps that sell the same thing. Do the same task in each, with a clock, and write down only what you see.

| Question | App 1 | App 2 | App 3 |
|---|---|---|---|
| On which screen does the full price appear? | | | |
| How many taps from search to pay? | | | |
| Is the cancellation cost shown before paying? | | | |
| What do the last 50 store reviews complain about most? | | | |

Fill it in yourself with real apps, with the date. This is your own work to show.

### Write it down so that developers can build it

**One page, in this order**

1. **Problem.** 273,000 people a month choose a seat and do not pay. 28% say the price changed at the end.
2. **Who.** People on the seat page, on the app and the website.
3. **Idea.** Show the full price, with fees and tax, from the search results on.
4. **Main metric.** Share of people who choose a seat and then pay. Now 35%.
5. **Guardrails.** Share who choose a seat, because higher prices in the list may scare people. Calls about price.
6. **Not in this version.** Coupons, seat photos.
7. **How we will know.** A/B test, 50/50 by person, two weeks.

**User stories**

> As a traveller, I want to see the full price in the search results, so that nothing surprises me when I pay.

Done when:

- Given a bus with a base price of ₹800 and fees of ₹65, when I see it in the list, then it shows ₹865 and "includes all fees".
- Given that I open the price, when I tap it, then I see base price, fee and tax on separate lines.
- Given that I reach the payment page, then the amount is the same as in the list, for the same seat and no coupon.
- Given that the fee service does not answer, then the list shows the base price with "+ fees", and the event `Full Price Missing` is sent.

> As an analyst, I want an event when the price is shown, so that I can measure the change.

Done when `Bus Listed` carries `price_shown`, `fees_included` and `test_group`, and I have checked it with a test booking on Android, iOS and web.

**The backlog in Jira**

| Order | Item | Type | Size |
|---|---|---|---|
| 1 | Events with `test_group` and `fees_included` | Task | 2 |
| 2 | Full price in search results | Story | 5 |
| 3 | Price split on tap | Story | 3 |
| 4 | Message when fees are missing | Story | 2 |
| 5 | Dashboard for the test | Task | 2 |

The events come first. If they come last, the first week of data is lost.

**User acceptance test (UAT).** Before the launch, go through each "Done when" line on a real phone, write down pass or fail, and attach a picture. A line that nobody can check was written badly.

## Say it in an interview

"I sized each idea from the funnel: how many people meet the problem, what might change, and what a booking earns. Showing the full price early came first, about ₹6.9 lakh a month for one person-month of work, and it stays first even if my guess is three times too high. I also saw that a new customer costs more than they bring, so work on existing visitors beats buying traffic. Then I wrote the story, the checks and the events, and planned a two-week test."

## Practice questions

1. The founder still wants B. What do you say?
2. In the interviews, 9 of 12 people spoke about the price. Can you write "75% of our users"?
3. Give one more line under "Done when" for the case that a coupon is used.
4. CAC is ₹180 and LTV is ₹174. Name two ways to repair it that need no new feature.
5. Estimate how many bus tickets are sold online in Hyderabad on a normal day. Show your steps.

## Answers

1. Agree on what would change your mind. "B may bring people back, and we do not know how much. Let us send the live location by SMS to 1% of travellers for a month. If they book again more often, B moves up."
2. No. Twelve people cannot give a percentage. Interviews tell you **why**. The survey and the funnel tell you **how many**.
3. "Given that I use a coupon, then the list keeps the full price, and the payment page shows the coupon on its own line and the lower total."
4. Stop the ads that bring the most expensive customers. Bring old customers back with a message instead of an ad. Or agree on a lower payment fee.
5. There is no single right answer. One way: people who travel between cities by bus on a day x share who book online x tickets per booking. Write each guess, then check the result from another side, for example buses leaving per day x seats x how full they are x share sold online. If the two ways are within a factor of two, say so and stop.
