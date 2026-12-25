# Sending fewer and better phone notifications
Source: ml_industry_case_studies/qcommerce/47_qcommerce_push_notification_optimisation.md

## In 30 seconds
Most people get the same offers at the same time, and many would have ordered anyway. The plan decides whether to send, when and what. The case expects about 3 crore rupees a year.

## The business problem
Jhatpat is a made up company sending about 3.2 offer messages per user per day. It counts 11,600 orders a day from them, but a test group shows only about 4,400 are truly extra. About 2.85 crore a year goes on coupons for people who would have ordered anyway, and 0.9 percent of users switch messages off each month.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use send and open history, order habits, app visits, consent settings, weather and past test groups.

## How we solved it
1. Apply hard rules first. No consent means no message, and no offers late at night.
2. Keep 5 percent of users who never get offers, as an honest comparison.
3. Estimate the extra orders each message creates. This is uplift.
4. Use a bandit that picks content and time, with do not send as one choice.
5. Count the coupon cost, tiredness and the risk of switching off.
6. Test for 4 weeks, because tiredness shows slowly.

## What we found
These are targets and assumptions.
About a third fewer messages. Better timing adds about 0.6 crore, less coupon waste 1.7 crore and fewer opt outs 0.7 crore. Total about 3 crore.

## What the business should do
Try simple caps first. Then add the model, roll out slowly and watch opt outs.

## Limits
Old logs were not random. Some phones drop messages. The prize is modest and a bad policy can lose more than it earns.

## Likely questions
Q: Why not predict who clicks?
A: People who click often would have ordered anyway.

Q: Why not full reinforcement learning?
A: It is hard to test and risky. A bandit comes first.

Q: Why not trust last click orders?
A: They count orders the message did not cause.

Q: Why keep a group with no offers?
A: Without it we cannot prove anything works.

Q: What is a sleeping dog?
A: A person who reacts badly to a message and might not order or might leave.

Q: How do we handle late opt outs?
A: Learn quickly from orders, and add a separate penalty for the risk of switching off.

Q: Can marketing still send campaigns?
A: Yes, within the shared limits.

Q: Can the model override consent?
A: No. The sending system enforces it.

## Words explained
Uplift: the extra result caused by an action.
Bandit: a method that tries options and learns which work, while serving.
Thompson sampling: a way of choosing that balances trying and using.
Opt out: switching notifications off.
Qini curve: a chart of how well uplift ranking works.
Exploration: a few random sends to keep learning.
