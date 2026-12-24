# Book 2 Part 11: 2026 review (2026-12-24)

## Fixed
- OWASP LLM Top 10 moved from 2025 to the 2026 edition (released 4 August 2026), read from the OWASP GenAI project's GitHub repository (raw files fetched). Q7, Q8, Q12, Q16, Q23, Q24, Q25, Q26, Q29, Q31 renumbered or renamed.
- Q8: list, top-four argument, code and output redone on the 2026 names (ties broken by impact).
- Q17: "dated id = pinned" rule was wrong (Anthropic 4.6+ ids are undated snapshots, per search snippet); now an approved-snapshot list, code rerun.
- Q2: OpenTelemetry GenAI conventions status (separate repo, still Development).
- Q13, Q14, Q19: Helicone and Langfuse ownership changes; Langfuse masking and sampling support.
- Q30: NIST SI RMF 2.0 draft, EU Digital Omnibus dates, DPDP timing, RBI December 2026 guidance.
- Q24 re-rated from 2 to 3 stars. Cross-references rewritten to `Part N Qm` form.

## Added
- Q46 (3 stars): what changed in the 2026 list and how it relates to the Agentic Top 10 (ASI01 to ASI10); code run.

## Checks
- checks.py --run: 46 Python blocks, 0 failed; outputs identical for 46 of 46.
- "stars not sorted" is expected (re-rating and appended Q46; reorder script handles it).

## Unresolved
- Q30 legal, standards and RBI facts, tool ownership and OTel status are from search snippets only; not primary text.
- Book 2 Parts 5 and 6 also mention OWASP ids (they already name both editions where seen); their owners should confirm.
