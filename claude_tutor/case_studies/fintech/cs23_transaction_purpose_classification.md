# Working out what each bank payment was for

Source: case_studies/fintech/cs23_transaction_purpose_classification.ipynb, case_studies/fintech/data/generate_cs23.py, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 23)

## In 30 seconds
A bank statement line is short and messy. We taught a model to read it and say what the payment was for, such as rent or school fees. A simple model was right about 94 times in 100. Simple keyword rules were right only 55 times in 100. Knowing about rent payments also helped pick out likely home loan customers. All the data is simulated.

## The business problem
YES Bank wanted to understand every customer from their payments. If someone pays rent, they may want a home loan. If someone pays school fees, they may want an education loan. So the bank has two questions. How well can a computer read the purpose of a payment? And does that actually help sell the right product?

## The data
The data is simulated. No real bank data is used. There are 8 thousand customers and about 240 thousand payments over six months. There are 14 purposes. The text mixes Hindi and English words, has typing mistakes, is cut short, and sometimes just says "ok" or "payment".

About 29 thousand payments were labelled by hand, with some labelling mistakes. About 9,600 were carefully checked and kept only for testing.

## How we solved it
1. Cleaned the data. We removed duplicate rows and marked blank lines as unknown, so the model never guesses on nothing.
2. Built keyword rules first. This is what many banks start with, so it is the bar to beat.
3. Trained a logistic regression on small pieces of text, two to five letters long. Small pieces still match when a word is misspelled or cut off.
4. Trained a small neural network on the same input, because the bank had used a neural network.
5. Tested all three on the carefully checked set. We compared them payment by payment with McNemar's test, which looks at cases where only one of the two models was right.
6. Let the model say "unknown" when it was not sure.
7. Checked whether the predicted purposes help to predict who takes a loan.

## What we found
The simple model scored a macro F1 of 0.935. The neural network scored 0.918. Keyword rules scored 0.52. So the simple model beat the neural network.

Every purpose scored between 0.90 and 0.96. The main mix ups were between everyday spending, such as fuel and groceries, or dining and online shopping.

More labels help less and less. With 1,000 labels the score was 0.84. With 5,000 it was 0.91. With all 29 thousand it was 0.935.

If the model only answers when it is at least 60 percent sure, it covers 90 percent of payments and is right 99 percent of the time.

For home loans, adding rent and loan instalment information raised the ranking score, called AUC, from 0.54 to 0.68. The share of loan takers found in the top tenth of customers went from 12 percent to 23 percent.

For education loans it did not work. The ranking score stayed below the coin toss level of 0.5. The top tenth caught slightly fewer takers. There were only 64 takers in the test group.

## What the business should do
Use the simple model. Answer only when it is fairly sure. Use rent and instalment information to choose who sees home loan offers, and test that with a random control group. Spend on about 5 to 10 thousand labels, then on regular checks. Do not use medical or family payments for marketing without clear consent.

## Limits
The text was generated from fixed word lists, so real text will be harder. The renter result is very clean partly because, in this simulation, only renters pay rent. The home loan money estimate is about 18 crore rupees of margin for 10 lakh customers. That is an upper figure. It counts people who were likely to take a loan anyway, not only extra loans the campaign causes.

## Likely questions
Q: Why not a neural network?
A: We tried one. It scored 0.918 against 0.935 for the simple model. The simple model also trains faster and is easier to explain.

Q: Why not just keyword rules?
A: They scored only 55 percent accuracy. They miss typing mistakes, Hindi words and short forms like "rnt" for rent.

Q: What is macro F1 and why use it instead of accuracy?
A: It scores each purpose separately and then takes a plain average. So a rare purpose like school fees counts as much as a common one like groceries.

Q: Why use pieces of letters and not whole words?
A: Words get cut off or misspelled on bank statements. Short letter pieces still match.

Q: Did wrong labels hurt?
A: A little. Training on perfect labels would give 0.941 instead of 0.935.

Q: Why keep a separate checked test set?
A: If you score against labels that contain mistakes, the number is distorted. A small, carefully checked set gives a fair score.

Q: Is the 18 crore rupees real extra profit?
A: No, treat it as an upper limit. Only a randomised campaign can show how many loans happen because of the offer.

Q: Is this safe for privacy?
A: Guessing life events from payments is sensitive. Under India's data protection law, the bank needs a clear purpose and consent. The main duties under the 2025 rules phase in by May 2027.

Q: Why did education loans fail?
A: There were very few takers, so there was not enough evidence. It is not proof that the idea never works.

## Words explained
Narration: the short text on a bank statement line.

Logistic regression: a simple model that adds up weighted clues to give a probability.

Neural network: a more complex model with layers of simple units.

F1: one score that balances how many you find against how often you are right.

AUC: how well a model ranks takers above non takers. 0.5 is a coin toss and 1 is perfect.

Abstention: the model saying "I don't know".
