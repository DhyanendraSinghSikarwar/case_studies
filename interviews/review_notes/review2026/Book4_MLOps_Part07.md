# Book 4 Part 7: 2026 review (2026-12-24). Dated facts checked with search snippets only.

## Fixed
- Real bugs: Q29 `ci-ok` did not list `changes` (broken PR could pass); Q37 `all-green` passed when `plan` failed. Both fixed and re-run/linted.
- Q38 ran gate/staging/production on hosted runners although "data cannot leave"; "two reviewers" was wrong (one approval unlocks).
- Q1 stage map ran full training on PRs. Q30 nightly run also ran lint/unit; model now matches `paths-ignore` (2559 min, 75%).
- Irreproducible: Q32 tampered the real model file; Q36 `repeat.sh` and Q40 `golden.jsonl` were missing; Q39 diagnoses had no code.
- Hard-coded sandbox paths removed (Q5, Q8, Q24, Q29); broken tables (Q9, Q10); authoring notes in "Code:" lines (Q11-Q20); vague cross-references.
- Q14 `trivy-action@0.28.0` no longer resolves (March 2026 compromise); action majors updated (checkout v7, setup-python v7, etc.).
- 2026 changes added: schedule `timezone`, `pull_request_target` block, checkout v7 fork refusal, immutable OIDC `sub`, concurrency `queue: max`, cache limits/read-only token, reusable-workflow limits, RBI model-risk guidance, Python 3.10 EOL (Q17 matrix).
- Q33 git identity in CI; Q22 command line and Jenkins `input` note; Q20 missing file argument.

## Added
- Q41 (2 stars): prompt, model snapshot and tool definitions as one release; code, tests and workflow run/linted.
- Stars: Q8, Q15 3->2; Q25 2->1; Q31, Q33, Q40 1->2.

## Unresolved / not verified
- Action majors and `trivy-action@v0.36.0` come from search snippets (mostly third-party); check releases and pin SHAs.
- Pinned SHAs in Q31 are older releases recalled, not verified (labelled).
- Nothing ran on a real GitHub runner, cloud or cluster.
- checks.py: "stars not sorted" is expected (script reorders); 27 block "failures" are multi-file or argv/fixture blocks. Extracted test files pass, except Q36's deliberate flaky test; Q20's GPU test skips; Q40 needs its inline `golden.jsonl`.
