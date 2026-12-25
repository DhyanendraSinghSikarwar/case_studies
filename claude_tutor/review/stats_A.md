# Review: stats_case_study cases 01 to 09 (task stats_A, 2026-12-25)

## Fixed
- 01, 02: no errors found. No changes.
- 03: removed a notebook output that printed a local Windows user path (public repo). Deck label "chance of a fluke" misread the p value; reworded.
- 04: "two more weeks would halve the uncertainty" was wrong (about 30 percent). Fixed in notebook and deck. Deck "fluke" wording fixed.
- 05: the corporate-card filter (limit over 12 lakh) also removed one genuine Super-premium card (13 flagged, 12 exist). Now over 15 lakh. Re-run; notebook, tables, figures, deck updated. Headline conclusions unchanged.
- 06: recommended the rule up to 4 lakh a month, but data almost stop at 2.5 lakh. Limit lowered; "offer the cap" replaced by referral (notebook, README, deck). Also row count 2,249 and a coverage claim.
- 07: notebook crashed on current pandas/statsmodels (index mismatch in pi_coverage). Fixed; outputs identical.
- 08, 09: removed references to "scenario F/D of the README", which do not exist.
- Tutor cards and _list.md written for all nine cases.

## Unresolved / notes
- Re-running with the venv versions changes simulation numbers slightly in 04 (peeking 22.7 vs 22.4 percent, threshold 0.0085 vs 0.0082). Original outputs kept. Versions are not pinned in requirements.txt.
- 05 re-run used Linux fonts, so its figures look slightly different from the other cases.
- A search also matched Windows user paths or "OneDrive" text in files under isb_ampba/ and Interview_DA/ (outside this task; not inspected). Worth checking before pushing to the public repo.
- tools/check_book.py passes for all cases after the edits.
