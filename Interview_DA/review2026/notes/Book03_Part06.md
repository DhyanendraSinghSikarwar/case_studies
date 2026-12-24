# Book03_Part06 review
Run: 63 Python blocks on pandas 3.0 (no pyarrow). 1 difference, expected: Q54 prints a ChainedAssignmentError warning, which the text mentions.

## Fixed
- Q28 "common mistakes" line was wrong (isna().sum()/len(df) is valid).
- Q38 memory figures marked as without PyArrow; Q48 array type wording.
- Q54, Q60, Q62: removed "unverified" hedges (web search and local run).
- Q52, Q63: "see the ... question" replaced with numbered refs; references wrapped.
- Stars: Q29 to 3; Q54, Q60 to 2; Q2 to 2.

## Added
- Follow-ups only (Q29): group mean instead of median; same fill in SQL with a window AVG. No new questions.

## Unresolved
- "Asked at" company mentions (Q8, Q12) are snippet-level, not verified.
- Q51 rapidfuzz and Q62 pandera / Great Expectations not run; pandas 2.x behaviour not run.
