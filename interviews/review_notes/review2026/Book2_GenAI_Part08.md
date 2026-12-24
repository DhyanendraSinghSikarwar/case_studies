# Book 2 Part 08: 2026 refresh (2026-12-24)

## Fixed
- MCP rewritten for the 2026-07-28 spec (stateless core, no initialize handshake or session id, `_meta`, server/discover,
  input_required): Q9, Q25, Q26 and Q29 replaced; Q10, Q27, Q28, Q30, Q45, Q50 updated. New code re-run.
- Q31: A2A v1.0, code and output redone. Q32: CrewAI consensual process is only planned; vendor agent SDKs noted.
- Q35 count word, Q42 arithmetic, Q52 lethal trifecta and Rule of Two, cross-reference forms.
- Stars: Q17, Q18, Q43 to 1; Q46, Q48, Q51, Q52 to 2.

## Added
- Q53 (MCP went stateless), Q54 (Agent Skills), Q55 (AGENTS.md / CLAUDE.md), Q56 (code execution instead of many tool calls).

## Checked
- checks.py --run: 56 code blocks, 0 failures; printed outputs match. Only remark: stars not sorted (intended).

## Unresolved
- All MCP 2026-07-28 facts come from search snippets; no spec page was opened. Verify against the official spec.
- Whether the 2026 spec still requires a 403 for a bad Origin header is not confirmed.
- A2A moving to the Agentic AI Foundation rests on a single source.
