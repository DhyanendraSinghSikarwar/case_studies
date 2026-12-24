# Review 2026: Book4_MLOps_Part01 (2026-12-24)

## Fixed
- Dated: pylock.toml (PEP 751, Q11); checkout/setup-python v7 (Q12); GitHub sensitive-data removal note (Q32); required-reviewer rulesets and CODEOWNERS "either one satisfies" (Q34).
- Numbers/text: Q35 standard-error figures made consistent; Q17 length claim; Q18 garbled example; Q37 wording; header.
- Q24: removed a leaked absolute path.

## Added
- Q41: malicious PyPI release (LiteLLM, March 2026), hashes, .pth, cooldowns (code executed).
- Q42: guardrails for AI coding agents in a repo (guard script executed).

## Stars
- Q35, Q40 to 2; Q18, Q23 to 1.

## Unresolved
- actions/checkout v7 is reported to block fork-PR checkout under pull_request_target: check for the CI/CD part owner.
- Incident facts rest on search snippets; no page opened.
- checks.py: 14 of 29 python blocks fail by design (multi-file, intentional non-zero exit, a "before" example with a fixed path); "stars not sorted" expected.
