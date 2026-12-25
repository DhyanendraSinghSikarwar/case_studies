# Checking fruit and vegetable quality with phone photos
Source: ml_industry_case_studies/qcommerce/37_qcommerce_fresh_produce_quality_grading.md

## In 30 seconds
Bad fruit and vegetables reach customers because people check only about 1 crate in 12. The plan takes phone photos and grades each crate as fresh, sell fast or reject. When unsure, a person decides. The case expects about 5.7 crore rupees a year after costs.

## The business problem
Jhatpat is a made up company. About 2.4 percent of produce order lines get a quality complaint, about 25 lakh a year. Each costs about 102 rupees, about 25 crore in total. Target is 1.7 percent, plus more credit from suppliers.

## The data
This is a written case study with teaching numbers. No images or model are run.
It assumes about 1.2 lakh labelled images of 14 produce types. About 4 percent are rejects. Human graders agree well on rejects, but only about 75 percent on fresh against sell fast.

## How we solved it
1. Guide the photo and refuse blurry or dark ones.
2. Fine tune a small pre trained image network that runs on a phone.
3. Predict the grade, the kind of defect and the ripeness, so ripe is not read as rotten.
4. Set action limits from costs. A bad item costs about 102 rupees, a good one pulled costs about 14.
5. Send unsure images to a bigger cloud model, then to a person.
6. Split test data by crate and supplier, never by single photo.
7. Run it silently first, then test by hub and store.

## What we found
These are targets and assumptions.
The aim is to catch at least 92 percent of rejects. Fewer complaints are worth about 7.4 crore and supplier credit about 2.3 crore. At 70 percent of that, less 1.1 crore running cost, net is about 5.7 crore.

## What the business should do
Fix the photo process first. Start in two hubs and 20 stores in shadow mode. Keep blind grading of 3 percent of images to check the graders and the model.

## Limits
A camera cannot see rot inside. New packaging, new phones and new seasons shift the images. The model cannot be better than the labels it learns from.

## Likely questions
Q: Why not report accuracy?
A: Only 4 percent are rejects, so never rejecting anything is 96 percent accurate and useless.

Q: Why not object detection for every item?
A: Box labels are expensive. A small classifier comes first, and detection only helps explain the top types.

Q: Why a threshold well below one half?
A: Missing a bad item costs about seven times more than pulling a good one, so we act at about 12 percent chance of bad.

Q: Why split by crate?
A: Photos of one crate look alike. If they fall in both train and test, the score is inflated.

Q: What if graders disagree?
A: Use several graders on a test set, train on their vote shares, and do not expect to beat their agreement.

Q: Will it replace graders?
A: No. It handles clear cases and sends unclear ones to them.

Q: What about mango season?
A: Retrain before the season with new labels, and review more images in the first two weeks.

Q: Why run on the phone?
A: It is fast and works without network. Uncertain images go to the cloud later.

## Words explained
Recall: share of bad items that are caught.
Precision: share of flagged items that really are bad.
Calibration: a 30 percent score is right about 30 percent of the time.
Transfer learning: starting from a network already trained on other images.
Kappa: agreement between people beyond chance.
Automation bias: people accepting whatever the machine suggests.
