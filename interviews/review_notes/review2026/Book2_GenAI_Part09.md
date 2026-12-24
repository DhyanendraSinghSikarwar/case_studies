# Book 2 Part 09: 2026 refresh (2026-12-24)

## Fixed
- Dated: Q35 (OpenAI hosted Evals read-only 31 Oct and shutdown 30 Nov 2026; Promptfoo and Langfuse ownership changes),
  Q22 and Q10 (OpenAI stopped reporting SWE-bench Verified), Q10 and Q20 (Arena renaming), Q27 (temperature 0 causes).
- Q13 contradicted Q12 on the Codex paper. Q8 had stale authoring meta. Q30 had an unfinished "verify later" pointer.
- Cross-references: bare `Qn` in the scope note pointed at the wrong part; same-part "Part 9 Qn" (47) now `Qn`.
- Q15 retitled to the "100 traces, no eval set" framing, with a day-one bullet.
- Stars: Q17 to 3; Q3, Q10, Q12 to 2; Q13, Q19, Q23, Q25 to 1; Q42, Q43, Q45, Q46 to 2.

## Added
- Q47 (is the agent gaming the eval, and an ungameable grader), Q48 (would you ship this change).

## Checked
- checks.py --run: 48 code blocks, 0 failures; printed outputs match. Only remark: stars not sorted (intended).

## Unresolved
- Dated facts come from search snippets only; no page was opened. That the Evals shutdown actually happened is not confirmed.
- The SWE-bench Pro audit (about 30% broken tasks) and the NIST CAISI examples should be checked at source.
- Paper numbers from the earlier wave (MT-Bench, PoLL, G-Eval, MMLU-Pro) were not re-verified.
