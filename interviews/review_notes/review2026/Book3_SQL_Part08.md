# Book 3 Part 08 review (2026-12-24)

## Fixed
- Removed "opened / not opened" page claims, "from memory of a mirror" wording, build "Wave" remarks and an internal "coordinator" remark (Q42); header and evidence note rewritten.
- Q39: text said the three revenue metrics move in different directions; in its own run all three fall. Title and explanation corrected.
- Q16: "six flips" is five. Q5: title said the MIN-vs-MIN comparison is wrong; the answer shows when it goes wrong.
- Q26: Apple Mail Privacy Protection note now states what vendors document. Q31/Q33/Q42: rolling().nunique wording (added in pandas 3.0.0 per docstring).
- Q34, Q43 cross-reference forms; Q38 note on the %s placeholders; Q17 pronoun.
- Stars: Q19, Q33 to 3; Q36, Q38 to 2; Q5, Q6, Q8, Q11, Q14, Q18 to 2; Q26 to 1.

## Added
- Q46: LLM feature cost per successful task and p95 latency with a price-validity table (retries, unpriced calls, overlap check).

## Checks
- All 46 full Code blocks run (pandas 3.0.5 / SQLite 3.45.1) and match their Output blocks.
- "stars not sorted" is expected until the reorder script runs.

## Unresolved
- PostgreSQL, MySQL, BigQuery, Snowflake behaviour not executed (hedged).
- LeetCode statements (262, 1174, 1633) are from public mirrors and search results.
- "Asked at" tags are source types or judgement; Q46 is editor judgement, not a reported question.
