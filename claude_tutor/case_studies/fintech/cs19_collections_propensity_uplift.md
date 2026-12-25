# Who should get a call, the likely payer or the persuadable one

Source: case_studies/fintech/cs19_collections_propensity_uplift.ipynb, case_studies/fintech/data/cs19, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 19)

## In 30 seconds

A collections team has few human agents. Many firms call the people most likely to pay. In our simulation that wastes agents on people who would pay anyway. Choosing by the money a contact adds works much better. Surprisingly, simply calling the largest balances did about as well as the clever model.

## The business problem

With about 20 percent of accounts getting a human call and 4 percent a field visit, which customer gets which channel: text message, voice bot, call or visit?

## The data

The data is simulated, built around what Credgenics, a collections software company, describes. The vendor's improvement claims are not evidence. There are about 80,000 late customers, assigned to channels at random.

## How we solved it

1. We checked that the random split was fair. It showed a small mismatch and about 600 lost records, which we noted.
2. We measured what each channel adds compared with a text message.
3. We built a propensity model, the chance a person pays without extra help.
4. We checked which customer traits change the effect of each channel.
5. We built uplift models, which estimate the extra chance caused by each channel.
6. We assigned channels under capacity limits and compared rules on a held out group.

## What we found

With a text message only, about 38 percent resolve. A voice bot adds about 3 points, a phone call 10, and a field visit about 14. After costs, that is about 270, 840 and 1,829 rupees more per account.

Field visits help most with hard to reach customers. Phone calls work best with easy to reach ones.

The propensity rule earned about 680 rupees less per account than calling the largest balances, about 15 percent less. The uplift rule beat propensity by about 583 rupees per account. It did not beat the largest balance rule, which was slightly ahead but not significantly.

For one lakh late accounts a month, net recovery was about 46.6 crore for balance first, 45.7 crore for uplift, 39.9 crore for propensity and 39.4 crore for voice bot only. An ideal rule that knows the truth would add only about 1.6 crore a month over balance first.

## What the business should do

Do not send scarce human agents by propensity to pay. Keep routing by value: balance times expected effect. Use the voice bot widely, since it is cheap. Keep a random slice of about 10 percent so models can improve. Follow fair collection rules.

## Limits

The data is simulated. The uplift models had limited data for the rare field visit channel. The uplift estimates for some channels were weak. Costs and capacity are assumptions. We could not check the vendor's claim of 40 percent lower cost.

## Likely questions

Q: Why not call the people most likely to pay?
A: Many of them pay anyway. The call adds little for them.

Q: What is uplift modelling?
A: It estimates how much an action changes the outcome for each person, compared with not doing it.

Q: Why did the simple balance rule do so well?
A: Recovered money depends heavily on the balance. A rule that targets big balances already captures most of the gain.

Q: So was the uplift model useless?
A: No. It clearly beat the common propensity approach. It just did not beat the balance rule on this data.

Q: Why do we need random assignment?
A: Otherwise agents choose who to call, and the effect of calling cannot be separated from the choice.

Q: What is inverse probability weighting used for here?
A: It lets us estimate how a new rule would have done, using data from the random experiment.

Q: What is a sample ratio mismatch?
A: The share of people in each group differs from what was planned. It can be a sign of lost or biased data.

Q: Why is contactability important if it does not predict paying?
A: It changes which channel works, not who pays by themselves.

## Words explained

Propensity: the chance of paying.
Uplift: the extra chance caused by contact.
Qini: a score for how well a model ranks people by uplift.
Resolution: the account is brought up to date or settled.
Capacity: how many accounts the agents can handle.
