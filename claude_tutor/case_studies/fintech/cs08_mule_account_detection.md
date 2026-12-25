# Finding mule bank accounts

Source: case_studies/fintech/cs08_mule_account_detection.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 8, Paytm), case_studies/fintech/data/generate_cs08.py

## In 30 seconds
Mule accounts pass stolen money onward. They are fewer than one in a hundred. A random forest model catches far more of them than rules, with far fewer innocent people flagged. Scores then drive three actions: block, investigate or watch. The data is simulated.

## The business problem
Honest small traders, gig workers and students also receive many payments and spend fast. Rules flag too many of them. The bank wants to catch more mules with fewer false alarms, using a small set of signals that can be computed live.

## The data
Simulated: 220,000 accounts, 150,000 for training and 70,000 for checking, with a mule rate around 0.8 percent and three mule styles. Some honest users are made to look similar on purpose.

## How we solved it
1. We judged by precision and recall, not accuracy, because a model that flags nobody is 99.2 percent accurate.
2. We tested which signals differ between mules and honest accounts.
3. We cut the signals from 45 to 17 for speed.
4. We compared algorithms, and gave each mule the weight of five honest accounts.
5. We set score bands for block, investigate and watch.
6. We priced the results and checked investigator capacity.

## What we found
Rules catch 42 percent of mules, and 87 percent of their alerts are innocent. The model reaches 62 percent precision and 65 percent recall. Paytm reports 65 and 74 in production.

The one to five weighting beat the other choices tested. Cutting to 17 signals cost about 2 percent of ranking quality.

The block band is 92 percent correct, 234 of 255 accounts. The investigate band is 41 percent correct.

Per 10 lakh accounts a month, rules create about 26,100 investigations, more than twice the team's capacity of about 11,000. The model blocks about 3,700 and sends about 5,100 to investigators. It catches about 5,500 mules, 57 percent more than rules, and acts against about 3,300 honest customers instead of 22,600.

The money gain over rules is about 11 crore rupees a month, with a range of 6 to 16 crore. That depends on our assumption that half of a mule's next month of inflow is stolen money.

## What the business should do
Use the model with block, investigate and watch bands. Keep the old rules as a low priority safety net for one quarter. Calibrate scores monthly for planning. Give blocked customers a notice and a 48 hour review path. Next, add network signals, because rented and cash out mules are the hardest, caught only 57 and 56 percent of the time.

## Limits
Mule styles were designed by us. Real labels come from investigations, so they favour patterns already known. Students and small traders are more likely to be wrongly flagged.

## Likely questions
Q: Why not use accuracy?
A: With so few mules, doing nothing looks almost perfect. Precision and recall show what matters.

Q: What does class weighting do?
A: It makes a missed mule count more during training, so the model pays attention to the rare group.

Q: Why random forest and not gradient boosting?
A: In this test it gave a better precision and recall trade-off, and the difference was statistically clear.

Q: Why prune to 17 features?
A: Real time systems must compute signals quickly and reliably. The loss was tiny.

Q: Why three tiers?
A: Sure cases can be blocked at once. Doubtful ones need a person, so honest people are not frozen on a guess.

Q: Why check investigator capacity?
A: Alerts nobody reads have no value. The model keeps the workload inside what the team can do.

Q: Can the score be read as a probability?
A: Only after calibration. The raw score is for ranking.

Q: How do you avoid harming honest users?
A: Freeze only the very sure cases, offer quick review, and track wrong freezes by occupation and region.

## Words explained
Mule account: an account used to receive and pass on stolen money.
Precision: how many flagged accounts are truly mules.
Recall: how many mules are found.
Random forest: many decision trees voting together.
Calibration: making scores match real chances.
