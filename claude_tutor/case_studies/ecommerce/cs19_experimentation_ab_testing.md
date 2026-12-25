# Trusting experiments, and when a normal A B test misleads

Source: case_studies/ecommerce/cs19_experimentation_ab_testing.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 19). Data folder: case_studies/ecommerce/data/cs19.

## In 30 seconds
An experiment must be checked before we believe it. We found a broken split, saw that peeking gives false wins, and showed that splitting users can overstate effects in a marketplace. Switching whole time slots works better there.

## The business problem
A team wants to ship a new homepage and a new driver message. Wrong experiment readings cost money. In a marketplace, treated users take drivers from untreated users, so the groups affect each other.

## The data
The data is simulated experiments with a known true effect. The design follows Cabify's switchback posts and Flipkart's early testing framework. Public sources give no test numbers.

## How we solved it
1. First we check the split is 50 50. A mismatch means something is broken.
2. We test conversion and revenue, and guardrails such as speed and support contacts.
3. We use data from before the test to reduce noise.
4. We show what happens when people peek at results again and again.
5. For the marketplace, we compare a user split with switchbacks, where the whole city flips between versions over time.
6. We repeat many times to measure bias, then estimate money.

## What we found
The split was wrong: web users on two days were mostly in control. After removing them it was balanced.

Conversion rose from 7.31 to 7.94 percent, which is real. Revenue per user was not clearly higher. A big raw revenue gap came from just 25 very large spenders.

Peeking five times gave false wins 14 percent of the time, instead of 5. A stricter rule kept it near 5.

The user split showed 7.2 percent more trips, while the truth for a full rollout was 4.1. About 1.2 points of that was luck. A switchback with a ten minute gap between slots gave 3.1 percent.

Money: the naive reading says about 78 crore rupees a year, the truth is 44 and the switchback says 33.

## What the business should do
Ramp the new homepage on the conversion win and keep 5 percent back to watch revenue. Fix the logging fault. Use random 53 minute switchbacks with a gap of 10 to 20 minutes for marketplace changes.

## Limits
Effects and marketplace behaviour are invented. Our switchbacks still understate the true lift a little. No company result is reproduced.

## Likely questions
Q: What is a sample ratio mismatch?
A: The groups are not the size we planned. It usually means a bug, so the results cannot be trusted.

Q: Why not peek and stop when significant?
A: Each look is another chance to be fooled. Use a plan such as O'Brien Fleming that demands stronger proof early.

Q: Why not A B test users in a marketplace?
A: Treated users use up drivers that control users would have got. The difference then looks bigger than it really is.

Q: Why a gap between slots?
A: The effect of the last version carries into the next slot. Dropping the first minutes removes that carry over.

Q: Why not alternate every hour?
A: It can line up with daily patterns. In our runs it was badly biased.

Q: What is CUPED?
A: It uses each user's earlier behaviour to remove noise. Here it helped only a little.

Q: Why winsorise revenue?
A: A few huge orders swing the average. Capping them gives a steadier reading, shown next to the raw one.

Q: When do you ship?
A: When the main measure is clearly better, guardrails hold, the split is healthy and the held back group does not show a revenue loss.

## Words explained
Switchback: the whole market alternates between versions in time slots.
Guardrail: a measure that must not get worse.
Power: the chance of detecting a real effect.
Washout: ignoring the first minutes after a switch.
Interference: one group's treatment changes the other group's result.
