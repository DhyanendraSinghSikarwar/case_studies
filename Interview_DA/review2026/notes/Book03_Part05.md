# Book03_Part05 review
Run: 123 Python blocks on pandas 3.0 (no pyarrow), with the Q1/Q5 sample tables loaded first. 3 differences left, all expected (Q16, Q47 shortened errors; Q29 memory address).

## Fixed
- Output column spacing corrected in Q48, Q65, Q79, Q82, Q83.
- Q15: tie-keeping alternative was wrong without method="min"; now a working filter.
- Q11, Q58, Q76, Q78: removed "unverified" hedges (web search and local runs).
- Q21, Q50, Q55, Q63, Q70, Q74: wording fixed (mixed-type keys, margins, np.select default, duplicate phrase, loop order).
- Cross-references wrapped. Stars: Q70, Q74, Q81, Q83 from 1 to 2.

## Added
- Follow-ups only: fill missing salary with group average (Q14); duplicate keys in SQL (Q16). No new questions.

## Unresolved
- pandas 2.x behaviour not run. Timings in Q20, Q73, Q74 depend on the machine.
- "Asked at" company mentions are search-snippet level.
