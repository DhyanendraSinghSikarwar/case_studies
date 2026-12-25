# Stopping UPI person to person fraud before money leaves

Source: case_studies/fintech/cs06_upi_p2p_fraud.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 6, PhonePe), case_studies/fintech/data/generate_cs06.py

## In 30 seconds
UPI transfers cannot be pulled back, so fraud must be stopped before it completes. Most complaints are not fraud, so we first cleaned the labels. A model trained on clean labels stops 52 percent of fraud, against 11 percent for blanket rules. The data is simulated.

## The business problem
A person approves a transfer to a scammer and the money is gone in seconds. The only fraud signal is complaints, and many are disputes, such as a seller who did not deliver. Blocking too much upsets honest customers.

## The data
Simulated: 600,000 transfers over about eight weeks, with 0.2 percent true fraud and 0.37 percent disputes. It has a hidden true label and a noisy complaint label. Real teams never see the true label for every payment.

## How we solved it
1. We audited 2,000 complaints to see which kinds are really fraud.
2. We kept only the complaint groups that are mostly fraud as fraud labels.
3. We trained models on sender, receiver and payment facts known at that moment.
4. We compared them while blocking the same share, 0.25 percent of transfers.
5. We held back a random group from protection to measure the real effect.
6. We studied when to blacklist a receiver.

## What we found
Only 37 percent of complaints were fraud. About a quarter of frauds are never reported. After cleaning, the share of true fraud among labels rose from 37 to 80 percent, keeping 86 percent of the frauds that were complained about.

At the same number of blocks, the clean label model stops 52 percent of fraud. The same model on raw complaints stops 36 percent, and blanket rules 11 percent. A more complex boosting model got 56 percent, which is not clearly better.

In the random held back test, protected users had 63 percent less completed fraud, with a range of 43 to 76 percent. High value fraud fell 77 percent, with a very wide range.

Scaled to 10 crore transfers, about 80 crore rupees of fraud is prevented, about 77 crore after friction, with a range of 68 to 84 crore. Catching it the next day would recover only about 15 crore. Honest users see 1.2 blocks and about 17 warnings per 1,000 transfers. These money figures depend on our assumed fraud rate, which is higher than real UPI.

A simple rule that blacklists a receiver after two flagged transfers would be wrong 92 percent of the time, banning honest sellers. Stricter rules catch very few mules.

## What the business should do
Block the riskiest 0.25 percent and warn the riskiest 2 percent. Refresh the complaint audit every month. Keep 2 to 5 percent of senders in a random held back group. Blacklist only with strong evidence or after investigation. Precompute features so decisions take milliseconds.

## Limits
Real fraudsters change tactics within weeks. Silent victims are still missing from the labels. The test treats each transfer as independent, so ranges are a bit too narrow.

## Likely questions
Q: Why not train on complaints directly?
A: Many complaints are disputes, so the model learns to block small online sellers instead of scammers.

Q: Why not use boosting instead of the simple model?
A: The gain was small and not statistically clear. The simple model is easier to explain.

Q: What is a warn tier?
A: The user sees a warning and can still continue. We assume 40 percent of fraud value in warnings is saved.

Q: Why keep a group unprotected?
A: It is the only clean way to show how much fraud the system really prevents. Keep the group small.

Q: Why is prevention better than detection?
A: Once money leaves a mule account, little comes back. We assume only 15 percent is recoverable next day.

Q: What is a reinstatement rate?
A: The share of blacklisted users who are later restored. It is a cheap sign of false blocks.

Q: Is this fair to older users?
A: Age raises the score because they are more often victims. Warnings should be respectful and blocks reversible, and false blocks watched by group.

Q: How fast must it be?
A: Within tens of milliseconds, so receiver totals are computed ahead using only past data.

## Words explained
Peer to peer: money sent from one person to another.
Label: the answer the model learns from.
Mule account: an account used to receive and move stolen money.
Hold-out: a random group left without the change for comparison.
Precision: the share of flagged cases that are truly fraud.
