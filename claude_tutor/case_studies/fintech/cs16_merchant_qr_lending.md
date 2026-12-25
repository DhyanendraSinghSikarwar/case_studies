# How much can a small shopkeeper borrow

Source: case_studies/fintech/cs16_merchant_qr_lending.ipynb, case_studies/fintech/data/cs16, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 16)

## In 30 seconds

A company like BharatPe sees a shop's QR payments and lends against them. The loan is repaid with a small daily amount. We showed, on simulated data, that the daily instalment as a share of daily sales is what matters. We also showed how to check names on documents automatically.

## The business problem

How much should each merchant be offered? And can the decision happen in seconds, including the name check?

## The data

The data is simulated, inspired by a Google Cloud customer story about BharatPe. There are 40,000 merchants with 15 months of payments, and 12,000 past loans. It also has pairs of names, some the same person and some not. The hidden truth about default is known only because it is a simulation.

## How we solved it

1. We cleaned the data. Missing months from file gaps were filled, not treated as zero sales.
2. We forecast next quarter's sales, and also a cautious low estimate, because the loan is repaid from future money.
3. We measured how default rises with the daily burden.
4. We built a default risk model.
5. We compared loan limit rules on every test merchant, using the simulation's true default behaviour.
6. We compared four ways of matching names, and chose thresholds for automatic accept, review or reject.

## What we found

Default was about 3.6 percent when the daily instalment was under 6 percent of daily sales. It was about 31 percent when it was over 30 percent.

A boosting model forecast sales a little better than the average of the last three months. The typical error was 9.3 percent against 10.8 percent.

The risk model scored 0.71 against 0.67 for using the burden alone.

The best limit rule uses a cautious forecast, caps the burden, and gives risk tiers. Its default rate was about 6 percent, against about 14 percent for the old turnover based rule. It earned about 1,593 rupees more per merchant, which is about 16 crore rupees per lakh merchants in one six month cycle.

For names, exact matching auto approved only about 54 percent of genuine pairs. A hybrid method approved about 83 percent with very few false accepts. One popular fuzzy method gave a perfect score to 35 pairs of different people, so it must not be used to auto approve.

About 67 percent of merchants could be decided with no human step. About 28 percent needed a name review, and 5 percent got no offer.

## What the business should do

Cap the instalment at about 10 to 12 percent of forecast daily sales, with tighter caps for unstable businesses. Use the hybrid name matcher and send doubtful cases to people. Watch daily payments and restructure when sales fall. Run a live random limit test before full roll out.

## Limits

The data is simulated, and the policy comparison uses the true default rule, which no real lender has. The name thresholds were tuned and tested on the same pairs, so they look better than they would live. The method struggles with dropped middle names and typos. Some businesses suffer shocks nobody can forecast. Merchants could fake sales by paying themselves.

## Likely questions

Q: Why not lend a multiple of monthly sales?
A: It ignores how heavy the daily repayment is. That old style rule had about 14 percent default in the simulation.

Q: Why use a low forecast instead of the average?
A: Half the time real sales are below a middle forecast. A cautious estimate protects the borrower and the lender in bad months.

Q: Is there a safe burden level with a sharp cliff?
A: No. Risk rose smoothly. The cap is a business choice, not a natural limit.

Q: Why not use one fuzzy matching score for names?
A: Some scores are fooled when one name sits inside another. Combining rules and keeping a review zone is safer.

Q: Why the Diebold Mariano test?
A: It checks whether one forecast's errors are really smaller than another's on the same cases.

Q: Can the five second decision really happen?
A: In this simulation, for about two thirds of merchants. The rest need a short review.

Q: Why not reject a merchant if the name does not match?
A: A mismatch is often a spelling issue. It should go to a person, with a clear reason.

Q: How would you check this in real life?
A: Give random groups different burden caps, such as 8, 10 and 12 percent, and compare defaults and profit.

## Words explained

QR payment: paying by scanning a code.
EDI: equated daily instalment, a fixed amount repaid every day.
Burden: the daily instalment divided by daily sales.
Quantile forecast: a forecast of a low or high level, not just the middle.
Fuzzy matching: judging how similar two spellings are.
Digital twin: a simulated copy used to test rules.
