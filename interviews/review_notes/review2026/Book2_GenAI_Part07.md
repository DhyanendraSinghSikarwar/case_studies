# Book 2 Part 07: 2026 refresh (2026-12-24)

## Fixed
- Cross-references now use `Qn`, `Part N Qn` and `Book 1 Part N Qn`; Book 1 targets checked.
- Q17: the worked example was wrong (doc 1 is second in both lists, not best in both).
- Q16: removed authoring meta text. Q45: "blend plus gating" claim toned down to what the run shows.
- Q36 and Q44: context-window wording updated (about 1M-token windows are now common).
- Q28: added a hedged LazyGraphRAG bullet.
- Stars: Q4, Q8, Q9 to 2; Q36 to 3; Q45, Q47 to 2; Q16, Q17, Q27, Q32 to 1.

## Added
- Q51: agentic search (grep and file reads) vs a vector index, with a toy run.

## Checked
- checks.py --run: 51 code blocks, 0 failures. Only remark: stars not sorted (intended; the reorder script handles it).

## Unresolved
- SPLADE, ColPali and RAPTOR details remain partly from memory and hedged.
- The claim that agentic search beat a local vector index in Claude Code rests on search snippets only.
- LazyGraphRAG shipping status not verified. Search snippets only; no page was opened.
