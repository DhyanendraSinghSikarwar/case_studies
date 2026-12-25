# Understanding what a bank customer wants
Source: ml_industry_case_studies/finance/22_finance_support_intent_routing.md

## In 30 seconds
A bank gets 45,000 contacts a day. A model works out the purpose of each one, answers safe simple ones, and sends others to the right team. The expected net benefit is about 25 crore rupees a year.

## The business problem
The company is Navbharat Bank, which is made up. Human handling costs about 136 crore a year. About 18 percent of contacts go to the wrong place. Many messages mix Hindi and English.

## The data
This is a written case study with teaching numbers, not real data.
There are about 1.2 lakh noisy agent tags and 20,000 carefully audited contacts, across about 62 purposes.

## How we solved it
1. Write a clear list of purposes and clean the noisy tags.
2. Mask account numbers and other private details first.
3. Compare keyword rules and a simple text model with a small multilingual transformer.
4. Make confidence scores honest.
5. Set the automation cut-off separately for each purpose, based on the cost of a mistake.
6. Keep fixed safety rules for fraud and complaint words.
7. Send only hard cases to a large language model.
8. Run silently first, then switch on the safest purposes.

## What we found
These are targets. Cutting wrong routing from 18 to 8 percent saves about 7.4 crore. Automating 20 percent of contacts saves about 25 crore. Mistakes cost about 1.5 crore and the platform about 6 crore. Net is about 25 crore.

## What the business should do
Start with balance, statement and branch timing requests. Always let customers reach a person. Audit 500 automated replies weekly.

## Limits
Regional languages are not covered yet. Agent tags are noisy. All figures are teaching numbers.

## Likely questions
Q: Why not use a large chatbot for everything?
A: It costs more, is slower and sends text outside the bank.

Q: Why not only keywords?
A: They cannot handle mixed language and rewording.

Q: Why a cut-off per purpose?
A: A wrong balance answer is a small annoyance. A wrong card block is serious.

Q: What about fraud messages?
A: They are never closed automatically and go to a person quickly.

Q: Why not an end to end speech model?
A: There is little mixed language speech data and it is heavy to build.

Q: What is calibration?
A: When the model says 90 percent sure, it should be right about 90 percent of the time.

Q: How do you add a new purpose?
A: Start with a few examples and route it to humans until recall is proven.

Q: How do you measure real success?
A: Watch repeat contacts within 48 hours, and keep a small group on old routing.

## Words explained
Intent: what the customer wants.
Routing: sending to the right team.
Code mixing: using two languages in one message.
Transformer: a type of language model.
