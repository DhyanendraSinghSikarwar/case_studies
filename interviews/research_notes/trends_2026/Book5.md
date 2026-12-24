# Trend brief: Book 5 (DSA in Python) — 2026-12-24
All evidence is WebSearch snippets; no page was opened. Stars are editor judgement.

## (a) Rising now (ranked)
1. **LeetCode-style still standard, much lighter for DS than SWE** (Parts 1–9). https://www.interviewquery.com/p/ai-in-technical-interviews-2026-data — 30.5% of technical reports in Q3 2026 (30.2% in Q1 2025); DS 19% vs SWE 52%. Medium.
2. **AI-assisted / code-comprehension rounds on multi-file codebases** (new section, Part 14). https://www.tryexponent.com/blog/google-ai-coding-interview ; https://www.finalroundai.com/blog/google-code-comprehension-interview (pilot from May 2026, junior/mid SWE, some US teams); https://dglearning.substack.com/p/inside-metas-new-ai-enabled-coding . Still rare overall: 1.1% of reports in Q3 2026 (Interview Query above). Medium that it exists.
3. **Practical multi-part coding: parsing, validation, debugging, tests, business rules** (Parts 3, 14). https://leetcode.com/discuss/post/8446005/ — analysis of 74 interviews (2026), Stripe clearest case. Low-medium.
4. **Debug / bug-bash with failing tests** (Part 14). https://www.educative.io/blog/preparing-for-the-bug-bash-round . Low-medium.
5. **India product companies: patterns (sliding window, two pointers, DP, hashing, trees), medium level** (Parts 1, 2, 7, 10). https://www.masaischool.com/resources/dsa-interview-questions (updated Nov 2026); https://resources.instahyre.com/blog/dsa-interview-roadmap/ . Low-medium.
6. **DS coding is often data manipulation rather than DSA** (context). https://www.glassdoor.co.in/Interview/Swiggy-Data-Science-Intern-Interview-Questions-EI_IE952680.0,6_KO7,26.htm — intern report. Low.
7. **In-person rounds returning, so plain-editor practice matters** (all). https://www.entrepreneur.com/business-news/google-mckinsey-reintroduce-in-person-interviews-due-to-ai/496041 (2025). Medium.

## (b) Candidate new questions (no bug-fix-under-test question found by heading grep)
- P14 ★★★ "Here is a small order-processing module with two failing tests. Find and fix the bugs without rewriting it."
- P14 ★★ "An assistant produced this solution. Which inputs break it, and what is its real complexity?"
- P14 ★★ "Multi-part: parse transaction records; then de-duplicate; then reconcile with refunds; requirements change at each step."
- P14 ★★ "Extend this existing cache class with TTL expiry while keeping current tests green." (LRU/LFU exist; the extension framing does not)
- Part 14 intro ★★★: a short guide, "When AI is allowed: clarify, plan, ask for small pieces, test, explain". Ask the recruiter whether AI is allowed.

## (c) Declining or dated
- Down-rank (editor judgement, especially for DS/ML targets): segment trees with lazy propagation, Fenwick, SCC, MST, interval DP, number theory, expression-parsing variants. Keep for SWE-heavy loops, move to end.
- Top (editor judgement): two sum/hashing, top-K, sliding window, merge intervals, binary search, BFS/DFS, tree traversal, LRU cache, basic DP, median of stream, reservoir sampling.
- Any claim that "AI tools are never allowed" or "always allowed" is wrong: policy is per company and round.

## (d) Evidence limits
No DS-specific DSA topic frequencies found. Google/Meta round details are from prep sites and may be wrong. Interview Query data is self-reported. Claim-to-URL mapping relies on search summaries.
