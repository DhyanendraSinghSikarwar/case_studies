# Book 6 Part 10: 2026 review (2026-12-24)

## Fixed
- Q9: the "random 0.5% slice always reviewed" was 10,000 items and would swallow the 12,000 review capacity; now 500 a day with the queue floor (62.6%) computed.
- Q29: 8.7% spoof share was quoted for the 50% catch case (it is the 95% case; 4.8% at 50%). Q30: "about twice per 100" follow-up was wrong for 149 audits (about 3 expected a day).
- Q12 (84-day launch reasoning), Q17 (downward-step follow-up), Q19 (code comment; 50 kB case), Q20 (garbled pilot sentence), Q16 (field vs invoice error rate), Q25 (queue remark).
- Q8, Q10, Q39: duplicated clarifying questions replaced. Q6, Q11, Q15 wording.
- Cross-references changed to `Part N Qn`; vague "see its question on" references now carry numbers.

## Added
- Q41: cashback budget allocation with uplift, abuse and holdout (2-star, editor-designed, code run).
- Current points: India IT Rules 2026 takedown (Q9), DPDP phases (Q14), EU AI Act date (Q15), aggregator surge cap (Q17), prompt caching (Q4, Q28), multimodal extraction (Q16), edited/AI photos (Q25), injected video (Q29), MuleHunter.ai (Q39).

## Stars
- 2 -> 3: Q28, Q31. 3 -> 2: Q8, Q14. 2 -> 1: Q19, Q27.

## Checks
- 41 python blocks run; all pasted outputs match a fresh run; checks.py and B6_check.py (venv python on PATH) pass apart from any star-order message.

## Unresolved
- "Asked at" lines rest on the original build's search snippets; not re-verified.
- Regulatory and product points are from search snippets only; no page opened. They need a check against official text.
