# The same funnel on Google Analytics 4 data (your own step)

Five of the 12 job ads name a cloud warehouse such as BigQuery or Snowflake, and several name GA4. This short extra covers both.

**Status:** I checked the logic of both queries on a small made-up table. They have **not been run in BigQuery**, because that needs your own Google account.

## Steps (about 30 minutes)

1. Open the BigQuery console, sign in with your Google account and create a project. The sandbox is free and asks for no card.
2. Paste **Query 1** from `ga4_funnel.sql` and run it. Compare it with the table below.
3. Run **Query 2**. The numbers will be smaller, because the steps must happen in order and inside one visit.
4. Write down in two sentences where most people stop, and whether phones do worse than computers.

## What Query 1 should show

These counts come from a public export of the same table by another analyst (`Sneha-hub04` on GitHub). A second public project on the same data reports the same total of 270,154 people.

| Device | People | Viewed a product | Added to cart | Started checkout | Bought |
|---|---|---|---|---|---|
| desktop | 156,930 | 35,686 | 7,248 | 5,591 | 2,511 |
| mobile | 107,154 | 24,169 | 5,025 | 3,913 | 1,813 |
| tablet | 6,070 | 1,397 | 272 | 211 | 95 |
| **All** | **270,154** | **61,252** | **12,545** | **9,715** | **4,419** |

## Say this if asked

"GA4 sends one row per event, and details such as the visit number sit in a nested list. I used UNNEST to take out the visit number, then built the funnel the same way as in my main project."

The data is obfuscated by Google: some values are hidden, so use it for practice and not for claims about the real shop.
