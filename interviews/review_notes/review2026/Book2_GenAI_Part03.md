# Review 2026: Book2_GenAI_Part03 (2026-12-24)

## Fixed
- Removed "docs I opened on 2026-10-21" and "article I read / my source" wording.
- Dated API content: prefill removed on newer models (Q2); structured-output parameters (Q7, Q23); API scope of field names (Q8);
  forced tool_choice rejected on newest Anthropic models (Q25); disable_parallel_tool_use placement (Q26); other stop reasons (Q21).
- Q18: long-loop context handling and how to test a context strategy.
- Cross-ref forms (Q14/Q22/Q36/Q39/Q41/Q43 and header); Book 1 refs rewritten.

## Added
- Q45: moving to a newer model: API-level breakage and an adapter (mock provider, code executed).

## Stars
- Q18, Q34 to 3; Q43, Q44 to 2.

## Unresolved
- OpenAI details come from search snippets (no page opened); Anthropic details from the bundled API reference. Q30's "about 20 functions" guidance not re-verified.
- Gemini structured-output parameters are not covered.
- checks.py: "stars not sorted" is expected (reorder script).
