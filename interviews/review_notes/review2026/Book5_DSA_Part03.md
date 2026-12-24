# Book5_DSA_Part03 (strings), 2026-12-24 refresh

## Fixed
- Python 3.15 added `unicodedata.iter_graphemes`: Q29 prompt and answer and Q31 updated (behaviour run on 3.15.0b4, a beta, not the final release).
- Q33: added possessive quantifiers / atomic groups (3.11+), run on 3.13.
- Wrong claims: Q40 (non-overlap answer for 'abcabcabc' is 3, not 4), Q36 (`p + '\uffff'` is not a safe upper bound), Q2 (horizontal-shrink complexity), Q9 (count is sum of (r+1)//2, not sum of radii).
- Q6: `join_prepend` returned '' for ['', '']; fixed, assert added, output re-run.
- Q31 raw look-alike characters replaced by escapes; Q4, Q5, Q10, Q14, Q17, Q18, Q19 wording.
- Cross-refs: header, Q4, Q8, Q11, Q16, Q25, Q26, Q29, Q34.
- Stars: Q5, Q11, Q12 to 2; Q22, Q25, Q26, Q27 to 1; Q33 to 2. Header updated.

## Added
- Q41 parse one CSV record with quoted fields (run, 20000 random cases against `csv` strict mode).

## Unresolved / intentional
- checks.py "stars not sorted" is intentional.
- Q41 "Asked at" is editorial judgement. "Asked at" tags elsewhere are search-snippet based as the header states; not re-researched.
- The Python 3.15.0b4 interpreter used for Q29/Q31 lives only in the session scratchpad.
- Sandbox timings (Q4, Q6, Q33) vary by machine and are labelled so.
