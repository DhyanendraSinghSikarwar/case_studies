# Designing and reading a one-tap checkout test
Source: stats_case_study/case_studies/04_checkout_ab_test/notebooks/01_analysis.ipynb, stats_case_study/case_studies/04_checkout_ab_test/README.md, data in stats_case_study/case_studies/04_checkout_ab_test/data/

## In 30 seconds
A payments app tested a one-tap checkout. For newer app users, completion rose by about one percentage point, from 70.3 to 71.4 percent. The new screen crashed on old Android apps. Leadership wanted at least one point, and we cannot be sure it reaches that.

## The business problem
Product wanted to know how long to test, whether to stop early when day 3 looked good, whether the result could be trusted, and whether to ship to everyone.

## The data
The data is simulated. There is a 28 day history for planning, and a 14 day experiment with about 66,000 users, split half and half.

## How we solved it
1. We chose one main measure, checkout completion per user, and a safety measure, payment errors.
2. We worked out the sample size needed to detect a one point gain: about 32,000 users in each group, so two full weeks.
3. We simulated tests with no real difference, to show what daily peeking does.
4. Before reading the result, we checked the group sizes matched the plan. They did not.
5. We traced the missing users to the old Android app, and analysed newer apps separately. App version was fixed before the test, so this keeps the comparison fair.
6. We compared the likely range of the gain with zero and with the one point target.

## What we found
One week would have had only about a 50 percent chance of spotting a real one point gain.
Peeking daily and stopping at the first good p value gave false wins about 22 percent of the time instead of 5 percent.
About 1,270 old app users in the new design group went missing, because the screen crashed. Those who got through had about three times more payment errors.
For newer apps, the gain was 1.04 points, with a likely range of about 0.3 to 1.8. Payment errors did not rise.
The gain looked like 1.8 points on day 3 and settled at about 1.0.
It is worth about 17 lakh rupees a year, with a likely range of 5 to 28 lakh.

## What the business should do
Do not ship to the old Android app until the crash is fixed. The recommendation is to ship to newer apps while keeping 5 percent of users on the old flow to watch the long term effect. The other option is to test two more weeks. Always fix the test length in advance.

## Limits
Two weeks may not show the long term effect. The result covers newer apps only. We measured the first checkout only. The revenue figure depends on assumptions.

## Likely questions
Q: Why could we not stop on day 3, when p was 0.03?
A: Looking many times gives luck many chances. With 14 looks you need a much stricter threshold, about 0.008 each time.

Q: What is a sample ratio mismatch and why does it matter?
A: The split was 48.9 percent instead of 50, far more than chance allows. It means users were lost, so the groups were no longer comparable.

Q: Why not simply drop the users who had trouble?
A: You may only filter on things fixed before the test, like app version. Filtering on what happened afterwards can bias the result.

Q: The all user result was also plus one point. Why not use it?
A: That was luck. Two errors caused by the bug happened to cancel. With a different bug it could have been badly wrong.

Q: The result is significant. Is it good enough?
A: It shows the gain is real. It does not show the gain is at least one point, because the range goes down to 0.3.

Q: Why randomise users and not sessions?
A: A user would see different screens on different visits. Also one user's sessions are alike, which would make the results look more certain than they are.

Q: Why were early results too high?
A: New things get extra attention at first. Also, stopping when things look good means stopping on a lucky high.

Q: Why not use a sequential test?
A: It is a fine choice when early stopping is needed, but it must be set up before the test starts.

Q: Would testing two more weeks halve the uncertainty?
A: No. It would shrink it by about 30 percent, because precision grows with the square root of the sample.

## Words explained
Power: the chance of detecting an effect that is really there.
Minimum detectable effect: the smallest gain worth being able to see.
Guardrail: a safety measure that must not get worse.
Peeking: checking results repeatedly and stopping when they look good.
Novelty effect: a short boost because something is new.
