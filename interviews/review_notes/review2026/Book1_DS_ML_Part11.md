# Book 1 Part 11 — 2026 review (2026-12-24)

## Fixed
- Header: removed "(Question List)" and dedupe line; counts and date updated.
- Q18 code still leaked (used labels not yet matured); now uses matured labels only, with a brute-force check.
- Q49 text was wrong (new policy really was worse than the logged one); new candidate policy, shows the naive matched-rows bias.
- Q7 window claim, Q8 wording, Q9 order quantile (now consistent with Q52), Q11 over-prediction effect, Q35 latency arithmetic (9 ms), Q37 audit-sample arithmetic, Q21 price derivation, Q32 current-transaction wording.
- Dated: Q38 (EU AI Act Annex III now 2 Dec 2027, RBI model risk guidance 3 Dec 2026, SCHUFA), Q46 (DPDP timeline, children), Q23 (IT Rules 2026 amendment), Q4 (authorised-payment scams, RBI April 2026 paper), Q21 (NY disclosure law, India surge cap), Q29, Q32, Q42, Q44.
- Stars: Q39 and Q40 to 3.
- All Python blocks executed; printed outputs match.

## Added
- Q53 LLM support assistant as an ML system design (refs Book 2 Part 12).
- Q54 GBM fraud score plus LLM evidence agent: where the LLM must not decide.

## Unresolved / not verified
- Regulatory items rest on search snippets (law-firm and news summaries), not the primary texts.
- "Asked at" company tags not re-verified.
- checks.py "stars not sorted" expected until renumber.py runs.
