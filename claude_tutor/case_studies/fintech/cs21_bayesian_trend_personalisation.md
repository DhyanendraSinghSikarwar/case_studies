# Choosing what to show on an app's home page

Source: case_studies/fintech/cs21_bayesian_trend_personalisation.ipynb, case_studies/fintech/data/generate_cs21.py, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 21)

## In 30 seconds
An app can highlight only a few services. A one line rule mixes what you usually like with what is popular right now. In our test it put 60 out of 100 next day clicks inside its top three tiles. That beat showing everyone the same trending list, and slightly beat using your habits alone. All data is simulated.

## The business problem
Paytm has hundreds of services and many millions of users. Each user should see the few they are likely to need. A person who pays electricity bills should see electricity. Before Diwali, many people look at flights and gold. The question is how to mix the two.

## The data
The data is simulated. There are 50 thousand users, 12 service types and eight weeks of clicks, with festival spikes. The middle user clicked only 15 times, so most histories are thin.

## How we solved it
1. Removed a bot account and duplicate rows, and noted a day when half the records were lost.
2. Built four rules. Show what is trending. Show your habits. The Bayesian rule, which is your habit multiplied by how much that service is up today. And a learned method that finds patterns across users, called matrix factorisation.
3. Softened thin histories by mixing in the overall average, so one click does not look like a strong taste.
4. Chose the two settings on a practice week, then tested on the next two weeks.
5. Checked against the true click chances, which we know only because the data is simulated.

## What we found
The Bayesian rule put 60.4 percent of clicks in its top three. Habits alone gave 60.1. Trending alone gave 47.4. The first version of matrix factorisation gave 51.2.

That first version was not tuned. When we tuned it, it reached 58.6 percent. So the simple rule still wins, but by about 2 points, not 9.

The gain over habits is small and comes mostly on festival days, such as the gold buying day before Diwali.

It reached 93 percent of the best possible result.

Under assumed traffic and fees, it is worth about 50 crore rupees a year compared with a trending only page. Compared with habits alone it is about 1 crore.

## What the business should do
Use the Bayesian rule as the starting home page. Look at only yesterday for what is trending. Keep a small random slot so new interests can show up. Ask any fancier model to beat it in a live test.

## Limits
The simulation was built in a way that suits this rule. The money figures are upper figures. A service missing from the top three can still be found in the menu. Showing trending items can also make them trend more.

## Likely questions
Q: Why not use a machine learning recommender?
A: We tried matrix factorisation. Even tuned, it was about 2 points behind, and it has no sense of today's date.

Q: Why does it multiply habit by trend?
A: That is Bayes' rule in plain form. Your taste is the starting belief, and today's popularity adjusts it.

Q: What about a brand new user?
A: With no history, the rule simply shows what is trending.

Q: What does smoothing do?
A: It adds about 10 pretend clicks spread like the average user. So one real click does not decide everything.

Q: How was that number 10 chosen?
A: It worked best on the practice week, and a second statistical method, empirical Bayes, gave about 11.

Q: Why a one day trend window?
A: Festival spikes are short. A two week window reacted too late.

Q: Why use a paired test across users?
A: Every rule was scored on the same users. Comparing each person with themselves removes differences between people.

Q: The p values are tiny. Is the effect big?
A: Not against habits. With many users, even a gain of 0.4 points looks certain.

## Words explained
Bayesian: starting with a belief and updating it with new information.

Hit rate at three: the share of clicks that landed in the top three tiles.

Matrix factorisation: a method that learns hidden patterns in who clicks what.

Cold start: a user with little or no history.
