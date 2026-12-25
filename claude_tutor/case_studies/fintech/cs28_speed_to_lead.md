# How much does a slow call back cost?

Source: case_studies/fintech/cs28_speed_to_lead.ipynb, case_studies/fintech/data/generate_cs28.py, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 28)

## In 30 seconds
When someone asks for an insurance quote, a quick call matters. Raw data says a very fast call would roughly quadruple sales. That is wrong. A random test shows an AI call within a minute lifts sales by 28 percent. It also takes a lot of work off the sales team. All data is simulated.

## The business problem
Policybazaar's sales agents took 8 to 12 minutes to call a new lead. A lead is a person who asked for a quote. An AI voice call within 60 seconds could ask a few questions and send each person to the right next step. Is it worth it?

## The data
The data is simulated. There are about 148 thousand leads over six weeks. For two of those weeks, a random 30 percent got the AI call within about a minute. The rest waited in the normal queue.

## How we solved it
1. Removed duplicates and impossible time stamps.
2. Looked at sales by waiting time in the normal queue.
3. Showed that this view is unfair, because keen customers were called first.
4. Compared the random AI group with the random normal group.
5. Checked who gains most, using facts known before the call, such as the hour.
6. Simulated the agents' queue to see how busy they are.

## What we found
In the normal queue, sales were 8.2 percent when called in 1 to 3 minutes, and 0.7 percent after 30 to 60 minutes.

That raw curve predicts that calling within a minute would lift sales by 298 percent.

The random test showed 28 percent. Sales went from 4.12 to 5.28 percent. The share of people who picked up went from 64 to 77 percent. Peak hours gained the most.

About 6 percent of those who picked up qualified, and the mix of next steps matched what the company reported. We set the simulation that way, so this is not a finding.

Today 40 agents are about 83 percent busy in our queue model. If they only take hand offs, they are about 4 percent busy. If they also make the scheduled callbacks, about 21 percent.

At 4.5 lakh leads a month, the lift is about 5,200 extra policies and about 0.9 crore rupees of margin a month.

## What the business should do
Give every new lead an AI call within a minute. Move agents to hand offs and callbacks. Always keep a small random group without the AI, to measure the effect. Work on the people who do not pick up.

## Limits
The effects were chosen by us. The test compares a fast AI with a slower human, so it cannot separate speed from the AI voice. The queue model is simple and assumes agents work all 14 hours. With only 80 calls per agent a day, 40 agents could not even call all 3,500 daily leads.

## Likely questions
Q: Why not trust the delay curve? It has lots of data.
A: More data does not remove unfairness. Keen customers were called first and would have bought more anyway.

Q: Why not adjust for hour and product in a model?
A: We did, and it barely changed the answer. The missing factor is how keen the person is, which nobody records.

Q: What does intention to treat mean?
A: We compare people by the group chance put them in, even if they did not pick up. That keeps the test fair.

Q: How could we separate speed from the AI?
A: Add a third random group where a human calls within a minute.

Q: Is the AI worse than a human for the customers it handles?
A: This test cannot tell. Customers handed to agents bought more often, but they were picked because they looked keener.

Q: Why is the money smaller than the headline percent suggests?
A: The starting rate is only about 4 percent, so 28 percent more is about one extra sale in every hundred leads.

Q: Any risks?
A: Late evening calls and repeated retries can annoy people. Consent and calling rules must be followed.

## Words explained
Lead: a person who has shown interest.

Confounding: another factor that mixes up cause and effect.

Randomised test: chance decides who gets the new treatment.

Utilisation: the share of working time that is busy.
