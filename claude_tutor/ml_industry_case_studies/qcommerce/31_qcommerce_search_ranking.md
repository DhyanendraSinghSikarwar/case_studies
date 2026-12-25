# Ranking search results so the right product comes first
Source: ml_industry_case_studies/qcommerce/31_qcommerce_search_ranking.md

## In 30 seconds
A customer types a word like "paner" or "dhaniya" and wants the right item at the top, in stock. Today search matches words and pushes best sellers. The plan fixes spelling and Hindi English words, hides dead ends, and learns a better order from orders and cart adds. The case expects about 11 to 15 crore rupees a year.

## The business problem
Jhatpat is a made up company. About 9 lakh search sessions happen each day and about 13.3 percent end in an order. About 6 percent show no results at all. About 7 percent of result pages show an out of stock item in the top 5. The goal is 13.7 percent conversion and only 3.5 percent empty results.

## The data
This is a written case study with teaching numbers. No data or real experiment is run.
It would use search logs, what was shown and at which position, clicks, cart adds and orders, product text, store stock, price and past purchases. A set of 20,000 pairs rated by people gives a clean test.

## How we solved it
1. Grade each shown product: 3 if ordered, 2 if added to cart, 1 if clicked, 0 if ignored.
2. Fix retrieval first. Rewrite misspelt and mixed language queries, so "paner" finds paneer.
3. Put in stock products first. Do not train out of stock items as "not relevant".
4. Correct position bias. People click the first item more just because it is first. A small random shuffle measures this, and the clicked items are then reweighted.
5. Train a LambdaMART ranker, which learns the order of a list rather than each item alone.
6. Keep paid slots separate and clearly marked.
7. Test by mixing old and new results in one list, called interleaving, then run a full A B test.
8. If the ranker is too slow, fall back to simple word matching plus popularity.

## What we found
These are targets and assumptions, not measured results.
A 3 percent relative lift in conversion adds about 63 crore of sales, about 11.3 crore of margin. Recovering empty searches is put at about 4.3 crore, giving 15.6 in total.
The review added a caution. Those recovered orders are most of the planned conversion lift. So the two may be counted twice. If so, the safe figure is about 11 crore.

## What the business should do
Fix spelling and stock filtering first and measure that alone. Then add the ranker. Watch revenue per search and repeat buying, not only conversion.

## Limits
We only get feedback on products we chose to show. Stock data can be wrong. New products need a deliberate boost or they never get seen. Ranking scores on old clicks tend to reward copying the old system.

## Likely questions
Q: Why not just rank by best sellers?
A: They sell partly because we showed them first. Better or new products would never get a chance.

Q: Why not predict order probability for each item?
A: That ignores the rest of the list and soaks up position bias. We care about which item sits above which.

Q: Why not a big neural ranker?
A: It is slow at checkout speed. Use its embeddings as inputs, and use a heavy model only on the top 10 if time allows.

Q: What is NDCG?
A: A score from 0 to 1 that is high when the best items are near the top.

Q: Why is click rate misleading?
A: It rises with attractive but poor items, and it depends heavily on position.

Q: What if ranking improves but revenue falls?
A: Check whether cheap small packs moved up. Revenue per search is a guardrail for exactly this.

Q: What is the benefit of interleaving?
A: It shows which ranker people prefer with far fewer sessions. It cannot measure basket value, so an A B test still follows.

Q: How are new products handled?
A: They get some extra exposure for their first thousand views, guided by similar products.

## Words explained
Learning to rank: training a model to order a list.
BM25: a standard word matching score.
Position bias: more clicks just for being higher.
Propensity: the chance the customer looked at that position.
Embedding: a list of numbers that captures meaning.
Zero result: a search that returns nothing.
