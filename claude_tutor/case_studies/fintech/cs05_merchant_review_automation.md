# Can an AI agent review new merchants

Source: case_studies/fintech/cs05_merchant_review_automation.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 5, Razorpay), case_studies/fintech/data/generate_cs05.py

## In 30 seconds
Razorpay reports an AI reviewer that is 99 percent accurate, up from 88. We show how to check such a claim. Against a panel of three senior reviewers the agent agrees 98.8 percent of the time. Letting it decide only when confident is safe in this data. All reviews are simulated.

## The business problem
Each new merchant is checked before taking payments: the website, policies, domain age and fraud lists. About 12,000 reviews a month took over 20 minutes each, and analysts often disagreed. We want speed without letting more risky merchants in.

## The data
Simulated reviews, analyst decisions, agent decisions, a senior panel and results six months later. We did not rebuild the AI agents. We only judge their decisions.

## How we solved it
1. We defined the yardstick, because accuracy means nothing without saying compared with what.
2. We built a gold panel: three seniors, majority vote.
3. We measured how often risky merchants are stopped, not just overall agreement.
4. We chose a confidence level above which the agent decides alone.
5. We checked what happened six months later.
6. We priced the policies in rupees.

## What we found
Against the panel, the agent agrees 98.8 percent and single analysts 88.7 percent. Against one analyst, the same agent looks only 88 percent accurate, because analysts disagree. Their rejection rates range from 1.5 to 31.6 percent.

Approving everyone would already score 92.8 percent. So look at risky merchants. The agent stops 91 percent of them, analysts 64 percent.

Six months later, the senior panel had stopped only 48 percent of merchants that went bad, and the agent 52 percent. Much fraud is not visible at sign-up.

At a confidence of 0.3 or more, the agent decides 96 percent of cases with an error rate of 0.35 percent. The safe upper limit is about 0.6 percent, inside the 1 percent target.

It takes about 10 seconds instead of 22 minutes, using 60 percent fewer tokens than the older design. It frees about 4,500 analyst hours a month.

Estimated saving is about 2.3 crore rupees a month, mostly from not rejecting good merchants.

## What the business should do
Let the agent decide the confident cases, and send low confidence cases, timeouts and new high risk types to analysts. Keep a fixed gold set and report how many risky merchants are caught. Audit about 170 automatic decisions a month. Move freed time to watching merchants after sign-up.

## Limits
The agent is simulated and may look more reliable than a real one, which can invent evidence or be tricked by text on a website. The confidence level was chosen and tested on the same panel, so it must be checked on fresh cases.

## Likely questions
Q: Why is 99 percent accuracy not enough?
A: Most merchants are fine, so saying yes to all scores high. You must know how many risky ones are caught.

Q: Why a panel and not one analyst?
A: One analyst is a noisy judge. Three seniors voting give a steadier answer.

Q: Why not let the agent decide everything?
A: The total cost is similar in our numbers, but the hard cases carry more risk and need a human who is accountable.

Q: What is kappa?
A: A measure of agreement that removes agreement expected by luck. The agent scored 0.91 and analysts 0.39.

Q: Where does most fraud loss remain?
A: In merchants that look clean at sign-up. About 8.3 crore rupees a month is not touched by any sign-up review.

Q: What are the risks of an LLM reviewer?
A: Made up evidence, failed page loads, and hidden instructions on a website. Test for each.

Q: What does the rule about 1 percent mean?
A: We want to be 95 percent sure the error rate on automatic decisions is below 1 percent.

Q: What about fairness?
A: New or small merchants may be rejected more often, so watch rejection rates by type.

## Words explained
Gold panel: expert reviewers whose majority vote is the reference.
Sensitivity: the share of risky merchants that are stopped.
Selective automation: the machine decides only when confident.
Escalation: passing a case to a person.
Token: a small piece of text that a language model reads or writes.
