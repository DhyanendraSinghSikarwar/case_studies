# Does chat really double insurance sales?

Source: case_studies/fintech/cs26_chat_conversion_causal.ipynb, case_studies/fintech/data/generate_cs26.py, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 26)

## In 30 seconds
People who chat buy car insurance about twice as often. But they were already keener to buy. A random chat pop up shows chat does help, by much less than it looks. A chat bot also made replies much faster, which matters. All data is simulated.

## The business problem
Policybazaar saw that chat users bought about twice as often, yet few people chatted. It seemed obvious to push everyone into chat and use a bot to handle them. Before doing that, we need to know whether chat causes the sale.

## The data
The data is simulated. There are 300 thousand visitors over eight weeks. From week three, a random half saw a pop up inviting them to chat. From week five, a bot answered most chats.

## How we solved it
1. Removed duplicate visits and marked unknown policy expiry dates.
2. Compared chatters with others, as the company did.
3. Showed that chatters were closer to expiry and had viewed more quotes.
4. Matched and reweighted visitors so the two groups looked alike on what we can see.
5. Asked how strong a hidden factor would need to be to explain away the rest.
6. Used the random pop up. It changes who chats without depending on how keen they are.

## What we found
Chatters bought at 8.9 percent against 4.1 percent. After adjusting for visible differences, the gap fell from 4.8 points to about 3.6.

The pop up raised chat use from 6 to 15 percent, and purchases from 4.39 to 4.72 percent.

From this, chatting adds about 3.5 points for people the pop up persuaded. The range is wide, from 1.2 to 5.2. The simulated truth is about 1.6, inside that range.

The share of slow replies, over five minutes, fell from 45 percent to 6 percent as the bot took over. Each extra minute of delay went with lower odds of buying.

Raising chat use to 30 percent of 30 lakh monthly visitors would add about 21 thousand policies by the experiment, with a range of 7,500 to 32 thousand. The simulated truth is about 9,600.

## What the business should do
Keep growing the bot for speed and lower agent load. Forecast sales from the experiment, not the raw doubling, and plan near the low end. Run a bigger test, about 2 lakh visitors in each group.

## Limits
The hidden keenness and true effect were chosen by us. Jumping to 30 percent chat goes well beyond what the pop up tested. The delay result comes from observation, not a random test. The pop up itself might reassure people, which would inflate the estimate.

## Likely questions
Q: Why not just match on more data?
A: Matching can only use what we record. Keenness is partly hidden, and the adjusted answer stayed too high.

Q: What is an encouragement design?
A: You cannot force people to chat. So you randomly invite some, and study the effect of the invitation.

Q: How do you get the effect of chatting from the invitation?
A: The pop up added about 9 chatters per 100 visitors and about 0.32 sales. Dividing gives about 3.5 sales per 100 new chatters.

Q: Why is the range so wide?
A: Only the people who changed their behaviour carry information, and they are few.

Q: Who does the answer apply to?
A: People who chat only because they were invited. It may not apply to keen people who would chat anyway.

Q: What is the E value?
A: It says how strong a hidden factor would have to be, on both chatting and buying, to explain the whole result. Here about 2.8 times.

Q: Why not use a simple before and after with the bot?
A: Season and demand change over time, and the bot and pop up overlapped.

## Words explained
Self selection: people choose the channel, so users differ from non users.

Propensity score: the chance a person would chat, given what we know.

Instrument: something random that changes behaviour but has no other path to the result.

Compliers: people who act only when encouraged.
