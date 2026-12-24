# Book02_Part05 (71 -> 72 questions)
Fixed:
- Q1-Q18 pandas prints now use to_string(index=False), so they match the shown output.
- "SQL Server has no named WINDOW clause" corrected in 5 places (2022+, compatibility level 160).
- Undefined pandas names fixed (Q38-Q54; Q46 NameError).
- Q53, Q70 outputs verified in DuckDB 2.0.1; leftover author notes removed.
- Q60 seed claim corrected; confusing or wrong tips fixed (Q22, Q38, Q61); Q48 notes MySQL 8.0 end of life.
- All cross-refs wrapped. Stars: Q23, Q24 raised to 3.
Added:
- Q72 (check an AI-written top-earner query); follow-up chains on Q10, Q12.
Unresolved:
- Dialect claims for engines other than SQLite/DuckDB are not run (from memory, as labelled).
- Q48 shows the SQLite version of the original run; Q60 output is random by design.
