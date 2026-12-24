# Trend brief: Book 2 (GenAI / LLM / RAG / agents) — 2026-12-24
All evidence is WebSearch snippets; no page was opened. Stars are editor judgement.

## (a) Rising now (ranked)
1. **MCP 2026-07-28 spec: stateless core** (Part 8; urgent fix). https://blog.modelcontextprotocol.io/posts/2026-07-28/ ; https://claude.com/blog/bringing-mcp-2026-07-28-to-claude ; https://workos.com/blog/mcp-stateless-spec-2026-07-28 — `initialize`/`initialized` handshake and `Mcp-Session-Id` removed; each request carries version and capabilities in `_meta`; `Mcp-Method`/`Mcp-Name` headers required on Streamable HTTP; ping, logging/setLevel and stream resumability gone; Tasks moved to an extension; older clients may not interoperate. High.
2. **Evals and error analysis; "would you ship this change?"; retrieval vs generation; trajectory vs outcome** (Parts 9, 8). https://www.techinterview.org/post/3233476824/ai-engineer-interview-rag-agents-evals/?format=md ; https://www.kdnuggets.com/the-data-science-interview-in-2026-whats-changed-and-how-to-prepare. Medium.
3. **Context engineering** (Parts 3, 8). https://interviewstack.io/blog/context-engineering-interview-questions — how to tell a context strategy works. Low-medium.
4. **Agent design: when NOT to build an agent, loops, tool design, debugging a looping agent** (Parts 8, 12). https://dev.to/truongpx396/the-ai-engineer-interview-playbook-45pb ; https://www.ayautomate.com/blog/ai-engineer-interview-questions. Medium-low.
5. **Coding-agent harness design** (Parts 8, 12). https://outcomeschool.com/blog/harness-engineer-interview ; https://www.besthub.dev/articles/agent-harness-interview-30-questions-on-context-tools-validation-multi-agent-design-04d5335427c7 — tool timeouts, loop detection, tests after edits. Low-medium.
6. **OWASP LLM Top 10 2026 edition and Agentic Top 10** (Parts 11, 5). https://www.helpnetsecurity.com/2026/08/06/owasp-2026-llm-top-10-released/ (Aug 2026); https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-for-2026/ (Dec 2025; ids ASI01…). High that both exist.
7. **Agent Skills (SKILL.md, progressive disclosure), AGENTS.md, A2A v1.0** (Part 8). https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation ; https://opensource.googleblog.com/2026/04/a-year-of-open-collaboration-celebrating-the-anniversary-of-a2a.html (A2A v1.0, Mar 2026). High as facts, low as interview frequency.
8. **LLM system design with cost, latency, hosting choice** (Parts 10, 12). https://www.techinterview.org/post/3233474925/ml-engineer-interview-post-llm-era/. Medium-low.
9. **Hybrid / sliding-window attention in open models, MoE, GQA** (Part 1). https://magazine.sebastianraschka.com/p/a-dream-of-spring-for-open-weight (early 2026). Medium.

## (b) Candidate new questions (grep-checked)
- P8 ★★★ "MCP went stateless in the 2026-07-28 revision. What changed, how do you keep state across calls, and how do you migrate a server?"
- P8 ★★ "What is an Agent Skill? Skill vs tool vs MCP server vs system prompt." (Only Part 11 touches skills.)
- P8 ★★ "A repo has AGENTS.md / CLAUDE.md. What belongs there, and what risk does it add?" (not found)
- P8 ★★ "Code execution instead of many tool calls: when does it cut tokens, and what sandbox do you need?" (mentioned once; check first)
- P11 ★★★ "What changed in the OWASP LLM Top 10 for 2026, and how does it relate to the Agentic Top 10?"
- P12 ★★★ "Design the harness for a coding agent that edits many files: tools, context, verification, stop rules, permissions." (Part 8 Q46 is close: deepen.)
- P9 ★★★ "You have 100 production traces and no eval set. What do you do on day one?" (Part 9 Q15 is close: promote rather than add.)

## (c) Declining or dated — check these
- **Part 8** is built on MCP 2025-06-18: Q9–Q11, Q25 (lifecycle), Q26 (transports), Q29 (toy server with `initialize`), Q50. Rewrite for 2026-07-28; keep the old handshake as "legacy, still seen". Verify against the official spec; no page was read in full.
- **Part 11 Q7, Q8 and header notes** cite OWASP LLM Top 10 **2025**. 2026 keeps LLM01 prompt injection, moves sensitive information disclosure to #2; CSA says all 10 risk areas remain, several renamed or reordered: https://cloudsecurityalliance.org/blog/2026/10/21/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters . Full ranking not obtained; do not invent it.
- **TGI** is in maintenance mode (official docs, https://huggingface.co/docs/text-generation-inference/index); Part 10 notes this, but down-rank TGI in Q12 and the part title. Blog reports of an archive date are unconfirmed.
- Llama-2/3 examples are fine as arithmetic; label them "older models" (editor judgement).
- Down-rank (editor judgement): sinusoidal-encoding derivation, ALiBi, Tree of Thoughts, Reflexion, PPO code, beam-search detail.

## (d) Evidence limits
Question banks are SEO/prep content, not company-confirmed. Frequencies are unknown. DeepSeek V4 / Gemma 4 details were not confirmed; do not add specs. Claim-to-URL mapping relies on search summaries.
