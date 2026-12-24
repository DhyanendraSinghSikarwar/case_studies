# Book02_Part02: review notes (2026-12-24)

Checked: SQL run in SQLite (dialect-only blocks in DuckDB 2.0.1) and pandas 3.0.6; outputs match.

## Fixed
- Q24, Q27, Q32, Q33, Q38: pandas blocks failed on `.dt` with text dates; added `pd.to_datetime`.
- Q48: STDDEV default differs (sample in PostgreSQL, population in MySQL); example wording was wrong.
- Q10, Q44, Q45, Q48, Q49, Q50, Q53, Q57: "not run here" labels updated where DuckDB runs matched.
- Q3, Q7, Q26: added follow-up chains.
- Cross-references wrapped in double braces.

## Added
- Q58 (⭐⭐): department report totals less than the company total, how to find why.

## Unresolved
- Company "asked at" attributions were not re-verified.
