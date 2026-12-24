# Book 6 Part 7 review (2026-12-24)

## Fixed
- Q1: example said a reranker rescues "most of the 33" and also 60% of 55 (=33); wording now matches the code.
- Q2: garbled severity weights. Q4: "the first number" was ambiguous. Q35: garbled cost follow-up. Q42: "1,090.x" to 1,090.99.
- Q18: argued from one interval against a point estimate; now tests the 3.5-point shortfall with both noises (z 2.05, borderline). Code and output re-run.
- Q20: "58% of 400, not decisive at +-4.9" was wrong (58% is decisive); now 53%.
- Q29: "660 to 720" ms for two combined cuts; correct figure is about 630.
- Q12, Q19: added follow-up on newer models that reject temperature (search snippets only; hedged, no model named).
- Stars: Q33, Q40 up to 3; Q5, Q11, Q12, Q14, Q16, Q17 down to 2. Header counts updated (61: 16/33/12).

## Added (all code run)
- Q56 data exfiltration incident through injected document; Q57 agent versus fixed pipeline; Q58 reasoning-model cost and latency;
  Q59 token-per-minute 429 at peak; Q60 coding agent pass rate versus reverts; Q61 MCP stateless upgrade breaks a multi-call flow.

## Checks
- checks.py --run: 61 blocks, 0 failures; pasted outputs match re-runs. "stars not sorted" is expected until renumbering.
- scratch/B6_check.py uses system python3, which lacks scipy, so 8 older blocks fail there only.

## Unresolved
- Asked-at lines remain snippet-only evidence; star ratings are editorial.
- MCP 2026-07-28 and sampling-parameter facts come from search snippets; no page opened.
