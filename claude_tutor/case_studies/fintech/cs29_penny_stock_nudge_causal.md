# Did the warning really cut penny stock trading?

Source: case_studies/fintech/cs29_penny_stock_nudge_causal.ipynb, case_studies/fintech/data/generate_cs29.py, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 29)

## In 30 seconds
A broker showed a warning before people bought risky cheap shares. Trading then fell by more than half. But the whole market was cooling at the same time. Fair methods show the warning cut trading by about 30 percent, not 60. That is still very useful. All data is simulated.

## The business problem
Zerodha warns first time investors when they try to buy penny stocks. These are very cheap, risky shares. Zerodha said trading in them on its app fell by more than 50 percent. It compared before with after. The question is how much of that fall the warning caused.

## The data
The data is simulated. It has daily penny stock trades for the broker's website, Android app and iPhone app, and for other brokers with no warning. The warning started on the website first, then Android, then iPhone. There is also a test with 120 thousand users where 5 percent, chosen at random, never saw the warning. We set the true effect at a 30 percent cut, so we can see which method gets close.

## How we solved it
1. Removed duplicate days and treated missing files as missing, not as zero trades.
2. Compared before and after, the way it was reported.
3. Tested for a break in the trend at launch, with and without other brokers as a guide to the market.
4. Used difference in differences. This compares the change for the broker with the change for other brokers over the same days.
5. Tried fake launch dates, to see whether the method finds effects where none exist.
6. Compared users who saw the warning with the random group who did not.

## What we found
Before and after showed a fall of 62 percent. But other brokers, with no warning, fell 47 percent in the same period.

The trend break method gave a 72 percent fall on its own, and 20 percent once other brokers were included.

Difference in differences gave 28 percent. The random holdout group gave 32 percent. Both are close to the true 30.

With fake launch dates, eight of nine tests found almost nothing. One found a false effect of about 10 percent.

Weekly checks before each launch stayed within about 6 percent. A formal test still found those small wobbles real for Android and iPhone.

Users who saw the warning lost about 280 rupees less per quarter on average. For a broker with 20 lakh first time investors, that is about 220 crore rupees of investor losses avoided a year.

## What the business should do
Keep the warning. Report a 30 percent effect, not more than 50. For future launches, roll out in stages and keep a small random group without the change, about 2 percent. Also check whether people move their risky trading somewhere else.

## Limits
The market cycle and the true effect were chosen by us. In real life, daily data from other brokers is usually not public, so a random holdout is the practical choice. The three platform comparisons all use the same comparison group, so the combined uncertainty range is narrower than it should be. A holdout also means some users go without protection.

## Likely questions
Q: Why not compare before and after?
A: The market was falling anyway. Before and after gives the warning credit for the whole market's fall.

Q: What is difference in differences in simple words?
A: Take the change in the group with the warning. Take away the change in a similar group without it. What is left is the likely effect.

Q: What must be true for it to work?
A: Without the warning, both groups would have moved in the same way. We check this by looking at the weeks before launch.

Q: Why did the single trend method do so badly?
A: It carried the rising boom trend forward. So it expected far more trading than would really have happened.

Q: Why is the random holdout the best evidence?
A: Chance decides who sees the warning. So the two groups differ only by the warning, whatever the market does.

Q: Is a small p value in the before and after test proof?
A: No. It shows the fall is not random noise. It says nothing about what caused the fall.

Q: Why not use machine learning?
A: The question is what caused a change, not what will happen. The warning itself is a simple rule.

Q: Did the broker earn 220 crore rupees?
A: No. That is money investors did not lose. The broker may even earn a little less.

## Words explained
Penny stock: a very cheap share that is often risky.

Nudge: a warning that guides a choice without blocking it.

Confounder: something else that changed at the same time.

Holdout: a random group that does not get the change.

Placebo test: running the method where no effect should exist.
