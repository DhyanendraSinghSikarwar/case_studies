# Finding the right dish even when it is spelled wrong

Source: case_studies/ecommerce/cs16_dish_search_ranking.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 16). Data folder: case_studies/ecommerce/data/cs16.

## In 30 seconds
Food app users type dish names in many spellings. Matching letter pieces and learning what a query means fixes most of these. A ranker trained on clicks was best on simulated data.

## The business problem
A search that returns nothing, or the wrong dish, loses an order. Spelling varies, some queries are vague, and some dishes are not available near the user.

## The data
The data is simulated search sessions with a hidden true relevance and a hidden clicking behaviour. The design follows Swiggy's dish search posts. Swiggy publishes no data and no live lift.

## How we solved it
1. We start with exact and fuzzy word matching, like a basic production system.
2. We add character trigrams. These are three letter pieces, so a wrong spelling still shares many pieces.
3. We train a classifier that guesses which dish a query means.
4. We blend these scores, then train a ranker on clicks on top.
5. We judge with NDCG against true relevance, separately for misspelled, vague and unavailable queries.
6. We check whether replaying old clicks gives the same answer. It did not.

## What we found
On the test week of 5,548 sessions, the score was 0.776 for fuzzy matching and 0.900 for the click trained ranker. The simple blend got 0.893, so understanding the query mattered more than extra ranking features.

Fuzzy matching returned nothing for 10.8 percent of searches. The blend and ranker removed that.

For misspelled queries, fuzzy got 0.698, trigrams 0.790 and the classifier 0.890. When the dish was not available, 21 percent of dish searches, fuzzy got 0.505 and the classifier 0.975.

Replaying old clicks ranked the methods in the wrong order, because it favours the system that produced the logs.

The assumed value is about 55 crore rupees a year for the ranker.

## What the business should do
Ship character level search with the query classifier first. Then test the ranker live, keeping some traffic for exploration. Do not use click replay to decide. Go live if clicks rise by at least 2 percent and orders do not fall.

## Limits
Queries and spellings are simulated. The classifier's spelling list uses the same rules that created the errors, so it looks better than it would on real data. No company result is reproduced.

## Likely questions
Q: Why not just fuzzy matching?
A: It counts edits to words. With three or more wrong letters it dropped to 0.458, while the classifier held at 0.863.

Q: Why not use a large language model?
A: It may help for vague queries. It is slower and costlier, so it should be tested against this simpler blend.

Q: Why is click data biased?
A: People click items near the top. A click at position ten was far less likely than at position one, for the same relevance.

Q: What is the exploration arm for?
A: It shows some items the old ranker would hide, so the new ranker can learn about them.

Q: Why NDCG and not accuracy?
A: Order matters. NDCG rewards putting the most relevant dish near the top.

Q: How many judged sessions are needed?
A: About 8,850 to detect a difference of 0.01 in NDCG.

Q: What about vague queries?
A: They stayed hard, with a score of about 0.6. That is the next thing to work on.

Q: What should be watched live?
A: Sessions with a click, orders per search, the share of empty results and response time.

## Words explained
Trigram: a group of three letters in a row.
NDCG: a ranking score that rewards good results near the top.
Learning to rank: a model that learns the best order.
Position bias: higher places get more clicks.
Zero result rate: the share of searches that show nothing.
