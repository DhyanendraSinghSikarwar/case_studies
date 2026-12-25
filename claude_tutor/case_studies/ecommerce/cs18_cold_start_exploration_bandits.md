# Showing new users and new widgets something useful

Source: case_studies/ecommerce/cs18_cold_start_exploration_bandits.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 18). Data folder: case_studies/ecommerce/data/cs18.

## In 30 seconds
A new user has almost no history, and a new home page block has no clicks. We compare ways to handle both. A simple model won for new users, and a method that samples its own doubt won for new blocks.

## The business problem
Meesho wants a good first feed for new users. Myntra wants new widgets to get a fair chance. Showing only what already works means never learning about new things.

## The data
The data is simulated. There are about 40,000 new users and 80 widgets with a hidden truth. About a fifth of users have no early clicks. Neither company releases its data.

## How we solved it
1. For users, we compare bestsellers, a group based on demographics, one model on demographics plus early clicks, and a blend with a gate that trusts clicks more as they grow.
2. We judge how many of a user's next three clicks fall in the three categories shown.
3. For widgets, we simulate 60 days where each policy picks blocks and learns from clicks.
4. We compare a greedy ranker, random exploration, and methods called LinUCB and Thompson sampling.
5. We add a step that makes the page more varied.
6. We size live tests and estimate money.

## What we found
For new users the share of next clicks found was 37.8 percent for bestsellers, 45.4 for the group method, 47.6 for the single model, and 47.0 for the blend. The perfect answer would reach 59.2. The simpler model beat the blend.

For widgets, clicks per page were 0.41 for greedy, 0.55 for 5 percent random exploration, and 0.60 for Thompson sampling, against 0.65 for the ideal. Greedy gave new widgets very little space.

A 5 percent rise in clicks can be detected with about 10,400 users per arm. A rise of a quarter of a percent needs about 44 lakh.

Assumed value: about 1 crore rupees a year for new users and about 23 crore for widgets, with a very wide range.

## What the business should do
Use one model on demographics and behaviour for new users. Use Thompson sampling for new widgets with a cap on exploration. Prove both with live tests.

## Limits
Tastes, clicks and the value of variety are invented. The link from better categories to more activation is assumed. Beating a greedy ranker is partly easy by construction.

## Likely questions
Q: What is a bandit?
A: A method that must both show what looks best and try new things to learn. It balances the two over time.

Q: Why not just explore at random 5 percent?
A: It works, but Thompson sampling did 8.5 percent better, because it explores where it is unsure.

Q: Why did the blend lose?
A: One expert sees only demographics and the other only clicks. The single model sees both together.

Q: Why not LinUCB with a large exploration setting?
A: It explored too much. Only the small setting clearly beat random exploration.

Q: Why not wait and collect data first?
A: Without showing new widgets we never get data about them.

Q: Is this how Meesho built it?
A: No. Meesho uses neural networks and more steps. Our version is a small stand in, so our loss for the blend says nothing about theirs.

Q: What is the rupee range for widgets?
A: From under 1 crore to about 95 crore a year. The wide range shows how much depends on the baseline.

Q: What would you watch live?
A: Clicks, orders, revenue per user and page load, so exploration does no harm.

## Words explained
Cold start: too little history.
Gate: a small model that decides which expert to trust.
Regret: clicks lost compared with always picking the best.
Exploration: trying options to learn about them.
Activation: a new user doing something valuable.
