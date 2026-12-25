# Sorting bank transactions into categories
Source: ml_industry_case_studies/finance/21_finance_transaction_categorisation.md

## In 30 seconds
A money app shows where spending goes, but only 71 percent of transactions are correctly labelled. Better shop matching and a text model aim for 93 percent. The direct gain is about 1 crore rupees a year.

## The business problem
The company is RupeeLens, which is made up. It handles about 20 crore transactions a month. Messages are messy and the same shop appears in many spellings. Wrong labels annoy users and can unfairly hurt a loan applicant.

## The data
This is a written case study with teaching numbers, not real data.
Humans label about 8 lakh transactions carefully. About 2.5 crore more are labelled roughly by rules and merchant codes, and never used for final testing.

## How we solved it
1. Clean the text and remove long reference numbers.
2. Match known shops first, approving each group of spellings once.
3. For new shops, classify from letter patterns and words.
4. Say unsure, or give a broader category, when confidence is low.
5. Set a strict cut-off for categories the lender relies on.
6. Label the most useful uncertain cases first, plus some random ones.
7. Test on shops never seen in training.

## What we found
These are targets. Fewer support tickets save about 0.13 crore, less premium churn about 0.24 crore, and better lending about 1.2 crore. Costs are about 0.62 crore, so net about 1 crore a year.

## What the business should do
Keep a small fast model for live scoring. Use a large language model only to suggest labels offline. Let users see and fix categories.

## Limits
The lending gain is an estimate shared with the lender. Even two human labellers disagree sometimes. All figures are teaching numbers.

## Likely questions
Q: Why not use a large language model for everything?
A: At this volume it is too slow and costly.

Q: Why not just more rules?
A: Rules miss new spellings and new shops.

Q: Why letter pieces instead of whole words?
A: They cope with typos and joined up names.

Q: Why test on unseen shops?
A: Otherwise the model looks good by remembering shops.

Q: What is macro F1?
A: An average score that gives small categories the same weight as big ones.

Q: Why abstain at all?
A: A wrong gambling label can wrongly reject a good borrower.

Q: Are user corrections trusted?
A: They count, with less weight than trained labellers.

Q: Can we reach 100 percent?
A: No. Some messages simply do not say what the payment was for.

## Words explained
Narration: the short text on a bank entry.
Entity matching: linking different spellings to one shop.
Active learning: asking humans about the most useful cases.
Taxonomy: the agreed list of categories.
