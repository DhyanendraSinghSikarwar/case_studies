# Can phone photos replace a car surveyor?

Source: case_studies/fintech/cs24_motor_inspection_cv_validation.ipynb, case_studies/fintech/data/generate_cs24.py, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 24)

## In 30 seconds
An insurer lets customers upload car photos, and a computer spots the damage. It is good at cracks and at clean parts, but weak on dents. So only a small slice of claims can be paid without a surveyor, and even that needs more testing. For renewals, it records old damage well. All data is simulated.

## The business problem
When a car policy lapses, or a customer claims for small damage, a surveyor usually visits. That takes days and costs money. ICICI Lombard lets customers send phone photos instead. The question is which cases a computer can safely decide alone.

## The data
The data is simulated. We did not train an image model. We simulated its answers for 24 thousand inspections, with ten car parts each. A surveyor rechecked 20 percent of cases. A claim is called complex if repairs cost more than 25 thousand rupees, or a main body part is dented.

## How we solved it
1. Removed repeated photo frames, and sent cases with missing photo details to a human.
2. Compared the model with the surveyor for each damage type.
3. Tested whether poor photos cause more mistakes.
4. Compared the model's repair cost with the surveyor's cost, claim by claim.
5. Set the pass marks first. Then we searched for a rule that pays claims automatically while letting through at most 2 percent complex claims.
6. Used a cautious upper limit, not just the observed rate, to judge that 2 percent.

## What we found
The model found 92 percent of cracks and passed 96 percent of clean parts. It found 73 percent of scratches and only 59 percent of dents. Overall agreement with surveyors, beyond luck, was 0.70, which is called substantial.

Better photos meant fewer mistakes. Night photos were not a problem.

Only 55 percent of cost estimates were within 3 thousand rupees of the surveyor.

The best rule covers 5.4 percent of claims. It saw no complex claims in 147 checked cases. But with so few checks, the true rate could be as high as 2.02 percent. The limit was 2. So it is not yet certified.

For renewals with old damage, the model flagged damage in 94 percent of cars. It passed only 71 percent of clean cars, so some get extra checks.

At 80 thousand claims a month, the rule would settle about 4,300 claims and save about 0.65 crore rupees in surveyor visits.

## What the business should do
Start with renewals. Test the automatic rule on at least 600 fresh checked claims before using it. Ask for a second angle photo when a dent is possible. Improve dent detection. Keep checking a random sample with surveyors.

## Limits
The error patterns were chosen by us. The rule was picked after trying many rules on the same checked claims, so it must be confirmed on new ones. The model tends to estimate a little low on the automatic claims, so some customers would need a top up. The company's goal of 80 thousand automatic claims a month is far out of reach at this accuracy.

## Likely questions
Q: Why not just use overall accuracy?
A: Most parts have no damage. A model that says "no damage" every time would look accurate and miss everything that matters.

Q: Why not use correlation to compare the cost estimates?
A: Two estimates can move together and still be far apart. The Bland Altman method looks at the actual gap for each claim.

Q: What is the rule of three?
A: If you check cases and find no errors, the true rate could still be about 3 divided by the number checked. So to prove under 2 percent you need about 150 clean checks.

Q: Why not loosen the rule to cover more claims?
A: Looser rules covered up to a third of claims. But the loosest ones let through 5 to 6 percent complex claims.

Q: Why is a dent so hard?
A: A shallow dent often looks like a scratch or glare in a photo. Here 29 percent of dents were called scratches.

Q: How many checks are needed if a few errors exist?
A: About 250 if the true rate is half a percent, and about 600 if it is 1 percent.

Q: Is the surveyor always right?
A: Not perfectly. In this simulation the surveyor matched the truth 99.9 percent of the time.

Q: What about fraud?
A: Check photo time and place, look for reused photos, and visit some cases at random.

## Words explained
Sensitivity: of the real damage, how much was found.

Precision: of the damage claimed by the model, how much was real.

Kappa: agreement between two judges after removing agreement by luck.

Upper bound: the highest rate that is still reasonably possible given the sample.

Break in renewal: renewing a policy after it had lapsed.
