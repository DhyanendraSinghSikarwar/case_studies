# Review 2026-12-24: Book2_GenAI_Part06 (RAG basics)

## Fixed
- Q34: code comment said d=64 (code uses 32); example timings now match the output block.
- Q46: example no longer quotes timings that differ from the output. Q47: invented experiment result labelled hypothetical.
- Q48: semantic-chunking evidence now cites Qu et al. (NAACL Findings 2025). Q53: Vec2Text result cited. Q29: RRF source.
- Dated/added facts: late chunking and contextual retrieval (Q4), pgvector iterative scans (Q7, Q44), DiskANN and 1-bit
  quantisation (Q45), lost-in-the-middle hedge (Q25), OWASP 2026 (Q42).
- "Prep article/guide" wording removed; B1Pxx cross-references converted; Q28 pointer now names Q15.
- Missing output blocks added (Q41-Q53).

## Added
- Q54: agentic (tool-based) search vs embedding RAG (toy code, run; both failure cases are constructed on purpose).

## Unresolved
- New facts come from search snippets only; pages were not opened. Check the current pgvector release.
- Timing columns (Q8, Q34, Q46) are machine-specific and differ between runs.
- Q11 still carries an evidence tag citing interview-prep posts (labelled as not verified candidate reports).
- checks.py: only "stars not sorted", expected until the reorder script runs.
