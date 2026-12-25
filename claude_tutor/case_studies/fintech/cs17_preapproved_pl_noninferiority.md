# Are ten second loans as safe as branch loans

Source: case_studies/fintech/cs17_preapproved_pl_noninferiority.ipynb, case_studies/fintech/data/cs17, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 17)

## In 30 seconds

A bank gives some existing customers a personal loan in ten seconds. It wants to know that these loans are not meaningfully riskier than branch loans. A random pilot in our simulation shows they are within the agreed limit. Old data alone could not show that.

## The business problem

Instant loans are faster and cheaper. The bank does not need them to be better. It only needs them to be not much worse.

## The data

The data is simulated, built on what HDFC Bank told a newspaper in 2019. There are past instant and branch loans, about 9,000 in all, and a random pilot of 16,000 eligible applicants split between the two ways.

## How we solved it

1. We checked how much each scoring layer adds: ability to pay, bureau, behaviour, and a so called social score from internet use.
2. We looked at the raw comparison of past loans, to show its trap.
3. We adjusted for differences between borrower groups.
4. We ran the non inferiority test on the random pilot, with a margin of one percentage point agreed in advance.
5. We also checked how soon loans went late, using survival analysis.
6. We worked out sample size and the money value.

## What we found

In the random pilot, 30 days late within a year happened to 3.90 percent of instant loans and 3.69 percent of branch loans. The difference was 0.22 points. The range went from minus 0.38 to plus 0.81. The top of the range is below one point, so the instant loans pass.

The raw past data showed a gap of about 0.6 points, with a range reaching 1.4, so it could not pass. After adjusting, the gap grew to 2 points. That is misleading, because branch officers use information the data does not have.

Bureau and behaviour layers carry most of the value. The social layer added almost nothing.

At about 2,000 crore rupees of instant loans a month, savings are about 6.7 crore. Extra losses are about 1.5 crore. The net gain is about 5.2 crore a month, or about 1.1 crore in the pessimistic case. Break even is about 0.96 points of extra lateness.

## What the business should do

Keep instant loans for eligible customers. Before widening eligibility, run a new random pilot with about 16,000 loans in each group. Check again after two years. Consider dropping the social score, which also raises privacy concerns.

## Limits

The data is simulated. The pilot was somewhat lucky: with the true small gap it had only about a 50 percent chance of passing. Instant loans in the past went to better customers, so past comparisons are unfair. The margin must be chosen before seeing results.

## Likely questions

Q: Why not just test whether the two rates are different?
A: Finding no significant difference does not prove they are equal. A small sample can miss a real gap. Non inferiority asks whether the gap is smaller than an agreed margin.

Q: How do you choose the margin?
A: From business value, before seeing data. Here one point is about where the savings and the extra losses cancel.

Q: Why not rely on matching or weighting past data?
A: These only correct for things we recorded. The officers' judgement was not recorded, so the adjusted answer was badly wrong.

Q: What is inverse probability weighting?
A: It gives more weight to under represented types of borrowers, so the two groups look alike.

Q: What is an E value?
A: It says how strong a hidden factor would need to be to explain away a result. Here it was about 3.

Q: Why use a hazard ratio too?
A: It looks at how quickly loans go late, not only whether they do. It was 1.06, with a range up to 1.24, under the limit of 1.25.

Q: Why is a small pilot risky?
A: If instant loans are slightly worse, a small pilot often fails even when the gap is acceptable.

Q: What should be done about the social score?
A: Drop it unless a new test shows it helps. It adds little and uses sensitive data.

## Words explained

Non inferiority: showing something new is not worse by more than an agreed amount.
Margin: that agreed amount.
30 days past due: a payment at least 30 days late.
Randomised pilot: people are assigned by chance to each process.
Confounding: hidden differences that distort a comparison.
