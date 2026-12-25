# One credit model or many

Source: case_studies/fintech/cs14_segmented_underwriting.ipynb, case_studies/fintech/data/cs14, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 14)

## In 30 seconds

A lender called Kissht reportedly uses 39 separate risk models. We asked whether that is worth it. In our simulation, customer types really do behave differently, but one good flexible model captures almost all of it. Too many small models get worse.

## The business problem

Salaried people, shopkeepers, first time borrowers and repeat customers carry different risks. Should the lender build one model, a few, or dozens?

## The data

The data is simulated, based on Kissht's published design. The source figures come from write-ups of a share sale document and do not agree with each other. There are 120,000 loans, and about 7 percent went badly late within six months. We trained on the first nine months and tested on the last three.

## How we solved it

1. We tested whether risk drivers differ between groups, using a likelihood ratio test.
2. We compared the bureau score, one global logistic model, one global boosting model, and segmented models.
3. We split the book into 1, 2, 3, 6, 12, 24 and 72 segments, to find where splitting stops helping.
4. We checked a claim that one lender's score separates best and worst customers 5.17 times.
5. We checked calibration, meaning whether predicted risk matches real risk in each group.
6. We turned the results into approvals and rupees at a 3 percent bad rate.

## What we found

Drivers do differ. The bureau score matters twice as much for people with long histories. Bounced payments matter a lot for new borrowers. Income swings matter more for the self-employed.

Ranking power, called AUC, was 0.68 for the bureau alone, 0.847 for one logistic model, 0.854 for one boosting model, and 0.857 for twelve logistic models. With 72 segments it fell back to 0.847.

At a 3 percent bad rate, the bureau alone could approve about 41 percent of applicants. One logistic model approved about 85 percent. The boosting model and the twelve models each approved about 86 percent.

The top to bottom bad rate ratio changes hugely with how you cut the groups. For the same model it was about 36 times with five groups, 70 times with ten, and about 250 times with twenty. So a figure like 5.17 times means nothing without its definition.

## What the business should do

Use one flexible model with group information inside it. A separate model for repeat customers is worth testing, but we did not test it. If simple scorecards are required, use about six segments. Check each segment for enough defaults and for correct risk levels.

## Limits

We built the group differences into the simulated data, so finding them is expected. We only see loans that were approved. The approval cut off was picked using the test results, which is a little optimistic. On average calibration was good, but a few small repeat groups were off by more than one percentage point.

## Likely questions

Q: Why not build 39 models, one for every kind of customer?
A: Each model needs enough defaults to learn from. With 72 segments, the smallest had only 3 defaults. Also every model needs its own checks and reviews.

Q: What is the events per variable rule?
A: A common rule says you need at least ten bad cases for each thing the model learns. With twelve segments, six of them already broke this rule.

Q: Why is one model enough?
A: A boosting model can learn that a factor matters differently for different people. It does the splitting inside itself, while sharing all the data.

Q: Why did segmented boosting do worst among the big models?
A: Boosting needs a lot of data. Cutting the data into pieces starves each model.

Q: What is the value of 3.2 crore rupees?
A: It is the extra yearly profit of the two best models over one logistic model, for one lakh applicants a month. It depends on an assumed profit per good loan and loss per bad loan.

Q: Why care about the bureau only figure?
A: The bureau cannot score many new borrowers. Relying on it alone would give up about 115 crore rupees a year in this simulation.

Q: Why not just report the top to bottom ratio?
A: It depends on the number of groups and on who is included. Report it with ranking power and approval rate at a fixed loss level.

Q: What is calibration?
A: If the model says 5 percent risk, about 5 in 100 such people should default.

## Words explained

Segment: a group of similar customers with its own model.
New to credit: a person with no credit record.
Gradient boosting: many small decision trees that correct each other.
Bad rate: the share of loans that went badly late.
Rank ordering: riskier scores really do default more.
