# Support bots: tickets kept is not problems solved

Source: case_studies/ecommerce/cs29_support_automation_resolution.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 29). Data folder: case_studies/ecommerce/data/cs29.

## In 30 seconds
A bot can keep many support chats, but not all of those problems get solved. Adding fixed safety rules around the language model made it steadier and safer. Human first support still solved a few more.

## The business problem
Food delivery apps get many complaints. Bots are fast and cheap. But chasing the share kept by the bot, called containment, can hurt customers.

## The data
The data is simulated: about 1.77 lakh tickets over 56 days with a hidden truth about what was really solved, and a random 5 percent sent to humans first. It follows vendor descriptions of Zomato's bot. Vendor claims are not audited.

## How we solved it
1. We measure containment three ways: what the bot kept, a proxy from repeat contact, and true resolution.
2. We compare the old menu tree, a language model alone, and the model with policy rules.
3. We measure customer scores, allowing for few people answering surveys.
4. We use the random human group as the fair comparison.
5. We check safety, refund abuse and a model that predicts bot failure.
6. We estimate money.

## What we found
With rules, the bot kept 69 percent but truly solved 61 percent. The daily swing fell from about 13 points to 2.

Satisfaction rose from 53 to 59 percent, not double.

Against human first, true resolution was 89.6 against 92.6 percent, worst for payment problems. The bot replied in about 8 seconds against more than 5 minutes, and customers rated it higher, mostly due to speed.

Safety tickets wrongly kept by the bot fell from 38 to 4.5 percent. Abusive refunds approved fell from 75 to 43 percent.

Assumed saving is about 148 crore rupees a year.

## What the business should do
Keep the rules around the model. Make true resolution the main number. Keep a 5 percent human first group. Send safety and payment issues to humans.

## Limits
Tickets and behaviour are invented. Only about 13 percent answer surveys. Money rests on assumed cost per contact.

## Likely questions
Q: What is containment?
A: The share of chats the bot finishes without a human. It does not prove the problem was solved.

Q: Why not use before and after?
A: Many things change over time. A random human first group gives a fair comparison.

Q: Why policy rules on top of a model?
A: Rules are predictable for safety and money. They also cut the day to day swings.

Q: Why did customers like the bot if it solved less?
A: It was far faster. Each extra minute of waiting lowered the chance of a good rating.

Q: Is the failure model useful?
A: It is weak, but sending its riskiest 5 percent to humans beat choosing at random.

Q: Why not automate everything?
A: Some cases, like safety and payment, need judgment. Keeping them cost resolution.

Q: When would you roll back?
A: If daily containment swings too much, the resolution gap passes 5 points, safety misses rise, or abusive refunds pass 50 percent.

Q: Did the vendor claims hold?
A: We did not reproduce them. They are unaudited.

## Words explained
Containment: share handled by the bot alone.
Resolution: the problem is really solved.
Holdout: random group kept on the old way.
Top two box: share giving the two best ratings.
Policy layer: fixed rules that decide what the model may do.
