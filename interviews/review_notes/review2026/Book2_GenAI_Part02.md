# Review 2026: Book2_GenAI_Part02 (2026-12-24)

## Fixed
- Q28: "Common mistakes" line had the next question's heading glued onto it.
- Q19: sampler-order claim was wrong for llama.cpp (its default applies temperature last).
- Q11: MMLU figure now attributed to the paper (67.6 vs 60); vague "explainer page" wording removed.
- Q9, Q44 and header cross-refs; Book 1 refs rewritten as "Book 1 Part N Qx".
- Dated: Q4 and Q44 (some models reject temperature/top-p), Q23 (logprobs not always available), Q26 (Muon).

## Added
- Q45: Muon optimiser (code executed, teaching version).

## Stars
- Q9, Q11 to 2; Q16, Q21 to 3; Q24 to 1; Q43 to 2.

## Unresolved
- Parameter support by model and Muon adoption/efficiency figures are from search snippets or vendor docs; authors' claims are labelled as such.
- checks.py: "stars not sorted" is expected (reorder script).
