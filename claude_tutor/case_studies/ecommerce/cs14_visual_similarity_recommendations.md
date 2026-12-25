# Showing similar clothes for every item in a model photo

Source: case_studies/ecommerce/cs14_visual_similarity_recommendations.ipynb and case_studies/ecommerce/indian_ecommerce_data_science_case_studies.md (case 14). Data folder: case_studies/ecommerce/data/cs14.

## In 30 seconds
A shopper sees a model wearing a shirt, jeans and a bag. We want to show similar products for each of those items. A trained image model did this far better than a ready made one. The work is on simulated data and follows the design Myntra published.

## The business problem
Fashion shoppers often want a look, not one product. If the site can find each garment in a photo and show close matches, shoppers may click and add more to the cart.

## The data
The data is simulated. We did not use real images. Each item has a numeric fingerprint of its picture, with a hidden true look that we control. There are 6,000 catalogue items and 7,201 garments in 2,500 outfits. Myntra's images and test results are not public.

## How we solved it
1. A detector finds each garment and its type. Without this, we cannot search for the right kind of item.
2. We turn each garment into a numeric fingerprint called an embedding.
3. We train a simple projection with triplets. It pulls the same product together and pushes different ones apart. This removes noise such as lighting and pose.
4. We search within the same garment type for the closest fingerprints.
5. We measure ranking quality offline, then check clicks in a simulated shopper.
6. We size the live test and put a rupee value on the gain.

## What we found
The main ranking score was 0.563 for the trained model, against 0.351 for the ready made one and 0.134 for showing bestsellers. Under a strict label match, 45 percent of the top three were right. Under a looser rule, 80 percent were relevant.

Cleaning the ready made fingerprints without labels made them worse. Better garment detection helped a lot: for skirts, the share with a relevant suggestion rose from 51 to 68 percent.

In the simulated shopper, click rate was 6.3 percent for the trained model and 5.6 percent for bestsellers. The offline score and the click order did not agree well for the other methods.

The assumed value is about 98 crore rupees a year, with a range of 27 to 141 crore.

## What the business should do
Ship the trained embedding, not a frozen one. Keep improving the detector for skirts and bags. Run a live test, because offline ranking alone is a weak guide.

## Limits
Everything is simulated, including the images. The money figure assumes traffic, order value and margin, and assumes a suggestion block is shown for every garment on every page view. Treat it as an order of magnitude only.

## Likely questions
Q: What is a triplet loss?
A: It trains on three pictures at a time. Two show the same product and one shows a different one. The model learns to keep the first two closer than the third.

Q: Why not just use a pretrained image model?
A: It was not trained to ignore lighting, pose or background. In our test it scored much lower than the trained version.

Q: Why not use whitening, which needs no labels?
A: We tried it. It made results worse, because it does not know which differences are noise.

Q: Why search within the garment type?
A: A shirt should be matched with shirts. It also makes the search smaller and faster.

Q: Why is strict precision so much lower than lenient?
A: Strict counts only an exact label match. A shopper would accept many close items that the labels call wrong.

Q: How big should the live test be?
A: About 1,700 users per arm can detect a 25 percent rise in clicks. A 4 percent rise in add to cart needs about 4.7 lakh users per arm.

Q: Did we reproduce Myntra's results?
A: No. Myntra reports about 95 percent relevant in expert review. Our simulated reviewer found 77 percent, using our own rule, so the two cannot be compared.

Q: What would you monitor after launch?
A: Clicks and add to cart, the share of outfits fully covered, detection rate by garment type, speed and returns.

## Words explained
Embedding: a list of numbers that stands for a picture.
Detector: a model that finds objects in an image.
Cosine: a measure of how alike two lists of numbers are.
NDCG: a ranking score that rewards good items near the top.
Active learning: people correct the model's weakest cases, then it is retrained.
