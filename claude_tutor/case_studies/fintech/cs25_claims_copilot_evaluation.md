# Testing an AI helper for health insurance claims

Source: case_studies/fintech/cs25_claims_copilot_evaluation.ipynb, case_studies/fintech/data/generate_cs25.py, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 25)

## In 30 seconds
An AI helper reads claim papers and writes a summary for the person who decides. It cut handling time by about 44 percent. Decisions were about as accurate as before. But when the summary was wrong, people tended to follow it into mistakes. All data is simulated.

## The business problem
A claims officer reads 20 or more pages per claim. ICICI Lombard added a helper that reads the pages, pulls out key facts, checks the treatment against guidelines and writes a summary. A human still decides. The company reported twice the productivity. We ask if that holds, and whether decisions stay correct.

## The data
The data is simulated. There are three parts. First, 4,000 claims with 8 key facts each, to check reading accuracy. Second, 6,000 claims done by 60 officers, with a random half using the helper. Third, 1,500 claims where the helper's guideline warnings were compared with an expert.

## How we solved it
1. Removed duplicate rows and timers that were left at zero.
2. Measured reading accuracy by fact and by paper quality.
3. Checked whether the helper knows when it is unsure.
4. Compared time between the two random groups, allowing for some officers being faster than others.
5. Tested whether accuracy with the helper is no worse than without it, within 2 points.
6. Looked at what happens when the summary is wrong, comparing simple claims with simple, and complex with complex.

## What we found
The middle claim took 75 minutes by hand and 42 with the helper. That is 44 percent less time, or 1.8 times more claims per day.

Accuracy was about 85 percent in both groups. Using the full simulated truth, the helper was not worse. Using only the 10 percent audit that a real company would have, we could not prove it.

The helper read 92 percent of facts correctly, but only 57 percent of claims had all eight right. Handwriting had about 7.7 times the error odds of clean print. Scans had about 2.7 times.

If facts the helper is less than 70 percent sure of are marked "please check", 21 percent get marked and 84 percent of errors are caught.

The summary was wrong in about 9 percent of helped claims. On complex claims, accuracy fell from 79 to 65 percent when it was wrong. On simple claims it fell from 88 to 82. Allowing for claim difficulty, the gap is about 10 points.

The guideline check found 74 percent of real problems. About 28 percent of its warnings were false alarms.

At 2 lakh claims a month, the saving is about 10.6 crore rupees a month, mostly officer time.

## What the business should do
Use the helper, but keep humans deciding. Mark unsure facts. Link every summary fact to its page. Make officers confirm they checked the source on hard files. Audit at least 1,000 claims a quarter.

## Limits
The time saving, error rates and pull of a wrong summary were chosen by us. The wrong summaries were not randomly assigned, so that comparison is less certain than the time test. Freed hours save money only if the work or the team changes.

## Likely questions
Q: Why not compare before and after the launch?
A: The mix of claims changes over time. A random split at the same time is fair.

Q: What does non inferiority mean?
A: We are not asking if it is better. We ask if it is not worse by more than an agreed small amount, here 2 points.

Q: Why not just say "no significant difference, so it is safe"?
A: A small sample can fail to find a difference that is really there. On 546 audited claims the range was about 6 points either way.

Q: How big an audit would prove it?
A: About 4,000 audited claims in each group for a 2 point margin.

Q: Why use a mixed model for time?
A: Each officer handled many claims and has their own speed. The model allows for that.

Q: What is automation bias?
A: Trusting the machine even when it is wrong. That is what we see here.

Q: Why not let the helper decide by itself?
A: Too many claims have at least one fact wrong, and a human must be accountable.

Q: Did it reach "twice as fast"?
A: Close. It reached 1.8 times.

## Words explained
Adjudication: deciding whether and how much to pay a claim.

OCR: software that reads text from images.

Gold panel: senior officers whose majority view is taken as correct.

Odds ratio: how many times higher the odds of an error are in one group than in another.
