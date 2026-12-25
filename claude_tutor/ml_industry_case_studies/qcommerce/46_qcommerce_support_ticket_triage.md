# Sorting support complaints and refunding the clear ones
Source: ml_industry_case_studies/qcommerce/46_qcommerce_support_ticket_triage.md

## In 30 seconds
Every complaint now waits for a person. The plan reads the message, checks the order records, and refunds at once when the claim is very likely true. The case expects about 12 crore rupees a year at full effect.

## The business problem
Jhatpat is a made up company with about 18,000 tickets a day. Handling costs about 25 crore a year and refunds about 28 crore. The usual wait to finish a ticket is 5.5 hours.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use chat text, often Hindi written in English letters, plus picker scans, bag weight, rider location and the customer's past refunds. Only about 15,000 tickets are checked by an audit team.

## How we solved it
1. Find what the customer is asking, using a small language model that handles mixed Hindi and English.
2. Separately judge whether the claim is true, using order records. Text alone cannot tell this.
3. Apply a policy with limits, such as a cap on automatic refunds per customer.
4. Refund automatically on small orders only above 83 percent chance of being true. That number comes from comparing costs.
5. Fill replies from fixed templates. The language model may change tone only, never the amount.
6. Keep some customers handled only by people, to see if claims rise.

## What we found
These are targets and assumptions.
If 55 percent of tickets close without a person, handling saves about 12.3 crore. Fewer wrong refunds add about 0.8 crore and more repeat orders 0.7 crore. Running costs are about 1.8 crore. Net is about 12 crore, and about 9 crore in year one.

## What the business should do
Start with simple rules, then run silently for 3 weeks. Always keep a one tap path to a person.

## Limits
Past agent decisions can be too generous. Picker scans do not prove the item went in the bag. Customers may learn to claim more.

## Likely questions
Q: Why not refund every small claim?
A: False claims would be paid in full, and they would grow once people noticed.

Q: Why not use one large language model for everything?
A: It costs more, can be unstable and can leak private data. It must not decide money.

Q: Why 83 percent and not 50?
A: A wrong instant refund also teaches bad behaviour, so the case counts it three times.

Q: Why not use accuracy?
A: Common issues dominate, so accuracy can look high while safety complaints are missed.

Q: What if the records disagree with the customer?
A: Ask for a photo or send it to a person. Never accuse.

Q: What about a serious safety complaint?
A: It always goes to a person.

Q: How do we know CSAT is not misleading?
A: Refunded people are happy even if the bot was too generous. So read refunds beside it.

Q: What happens if a model times out?
A: A person takes the ticket. It never refunds everything.

## Words explained
Intent: what the customer wants.
Macro F1: a score that gives rare problem types the same weight as common ones.
CSAT: customer satisfaction score from 1 to 5.
Guardrail: a limit that protects against harm.
Holdout: a group left on the old process.
PII masking: hiding personal details before processing.
