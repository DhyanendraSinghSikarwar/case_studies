# Book02_Part07 (60 -> 60 questions)
Fixed:
- Out-of-date SQL Server claims: native REGEXP_LIKE (2025, compatibility level 170), CURRENT_DATE and || (2025) in Q7, Q9, Q22, Q23, Q51.
- Broken pandas: Q47 (sd.d) and Q54 (lg.t) used columns that do not exist; Q23 turned a NULL email into 0.
- Q33, Q51, Q59 queries marked "not run" now run in DuckDB 2.0.1 (outputs match).
- Q32 deprecated LIKE BINARY advice replaced; Q46 printf/NULL wording clarified.
- All cross-refs wrapped (quarter names left alone). Follow-up chains on Q8, Q10, Q13.
- Stars: Q4, Q6, Q7, Q9 -> 2; Q41 -> 3; Q54, Q56 -> 2.
Added: none (NOT IN and ON vs WHERE traps are already in Parts 1, 3, 4).
Unresolved:
- MySQL, PostgreSQL, SQL Server, Oracle syntax not run (labelled in the text).
