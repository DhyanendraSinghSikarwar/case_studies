# Book02_Part09 (46 -> 47 questions)
Verified: all SQL and pandas blocks run on the sample data (SQLite 3.55.0, pandas 3.0.6); SQL results match the shown tables.

Fixed:
- Wrong edge cases: Q29 (claimed a missing Jan month 2 that exists), Q43 (month-end subscribers), Q19, Q35, Q42.
- Wrong Q37 follow-up (Sunday week start) and unclear Q44 example.
- Output tables now show numbers as SQL returns them (e.g. 25.0, and Q24/Q32 integers).
- Added check/"why" follow-ups to Q1, Q2, Q6, Q7, Q9, Q11; Q13 re-rated to 2 stars; references wrapped.

Added:
- Q47 A/B test: conversion and revenue per variant (2 stars).

Unresolved:
- Non-SQLite dialect lines stay labelled "not run / from memory".
