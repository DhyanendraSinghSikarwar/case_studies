# Cleaning the product catalogue
Source: ml_industry_case_studies/qcommerce/44_qcommerce_catalogue_matching_attribute_extraction.md

## In 30 seconds
Suppliers describe the same product in many ways, which creates duplicates and wrong details. The plan reads titles and pack photos, standardises sizes, finds likely matches and merges only when almost certain. The case expects about 7 crore rupees a year.

## The business problem
Jhatpat is a made up company with about 28,000 products. About 6 percent are duplicates and 22 percent have a missing or wrong key detail. A team of 80 checks about 14,000 new or changed items a month, and listing takes about 6 days.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use supplier titles, pack photos, barcodes, the current catalogue, past merge decisions and complaints.

## How we solved it
1. Read the details and convert sizes to standard units. Count and pack size are kept separately.
2. Narrow each new item to about 60 likely matches, called blocking.
3. Score each pair with a boosted classifier.
4. Merge automatically only above 99 percent chance. Send the middle to people.
5. Use a language model only for messy cases, and check risky fields such as the vegetarian mark against the photo.
6. Watch merged items for 14 days, and split them if complaints rise.

## What we found
These are targets and assumptions.
The aim is merge precision of at least 99.5 percent. Benefits are about 1.9 crore from fewer duplicates, 2.1 crore from better details, 2 crore of staff time and 1 crore of fewer errors. Total is about 7 crore. The review reduced it from 7.6, which had counted all duplicate losses as recovered.

## What the business should do
Start with rules and fuzzy matching. Run the model silently for 4 weeks. Keep a test set checked by two people.

## Limits
Past merges can be wrong, so labels are noisy. Barcodes get reused. A small weekly sample cannot prove 99.5 percent precisely.

## Likely questions
Q: Why not merge at 90 percent?
A: A wrong merge ships the wrong item. A missed merge costs little.

Q: Why not let a language model do everything?
A: It can invent details and costs more. Rules handle units better.

Q: Why not compare every pair?
A: That is about 39 crore pairs a month.

Q: Why is F1 not enough?
A: It treats both mistakes as equal, and they are not.

Q: Why not use accuracy?
A: With one true match in 60, always saying no is about 98 percent accurate.

Q: What if sizes are written differently?
A: Parse them into the same unit first. Half a kilo equals 500 grams.

Q: What about multi packs?
A: Four packs of 70 grams is not one 280 gram pack. Unclear cases go to review.

Q: What is blocking recall?
A: How often the true match is among the candidates. If it is not, no model can find it.

## Words explained
Entity matching: deciding if two records are the same thing.
Attribute extraction: pulling details like brand and size from text or photos.
OCR: reading text from an image.
Precision: share of merges that are correct.
Hard negative: a near match that is actually different.
Shadow mode: running without acting.
