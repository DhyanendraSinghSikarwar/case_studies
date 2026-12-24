# Review brief (2026 refresh). Today: 2026-12-24

You own ONLY the part files named in your task. Base dir: /home/user/case_studies/interviews. Read `style_guide.md`, the book's `BOOKn_EXECUTION_PLAN.md` (templates) and `research_notes/trends_2026/Bookn.md`.

## Do, for every question and answer in your files
1. Fix factual and technical errors, wrong or irreproducible numbers, text that contradicts the code output, broken code or markdown, wrong cross-references (open the target and check), unclear or padded answers.
2. Fix dated content (versions, deprecated or renamed tools, APIs, regulations). Verify with WebSearch first. Only search snippets are available (WebFetch is blocked): never say a page was opened, never invent a URL or number. If unverifiable, hedge ("check the current docs").
3. Add missing questions that are being asked now (trend note plus your judgement). Grep the whole book first so you do not duplicate. Full template, full answer, code run for real. Quality over count; do not pad.
4. Re-rate stars to current frequency (3 = most loops, 2 = regular, 1 = niche): edit the stars in the heading.

## Numbering: do NOT reorder or renumber anything
- Append new questions at the END of the part with the next numbers. A script reorders and renumbers afterwards and remaps cross-references.
- Cross-references must use the forms `Q12` (same part), `Part 3 Q12`, `Book 2 Part 3 Q12`, using CURRENT numbers. Repeat the `Part N` prefix before each number that is in another part (`Part 3 Q8 and Part 3 Q11`, not `Part 3 Q8 and Q11`). Fix existing ones in your files that do not follow this.
- Do not edit `question_index.md` or files you do not own. Do not run git.

## Priority file (required, one per part file)
`scratch/review2026/priority/<part file name without .md>.txt`: every item id of the part (e.g. Q7 or S3), one per line, from latest and most important to least asked. Include new items. Judgement: frequent core and current 2026 topics first; derivations and niche variants last.

## Hard rules
- No salary or pay figures, no negotiation numbers, no visa or immigration claims as fact.
- Label anything not executed "not executed". No fabricated sources. Company claims keep their evidence tags.
- Keep each book's existing template and labels.
- Code: run `python -I`. Interpreter: /tmp/claude-0/s/276268338464/scratchpad/venv/bin/python (pip install extras into that venv if needed).
- Check before finishing: `<python> scratch/review2026/checks.py '<your file>' --run` (one call per file) and, for Books 5 to 9, `scratch/B<n>_check.py` as documented in that script. Fix every failure that is yours; explain intentional ones.

## Deliverables
- Edited part files, priority files, and `review_notes/review2026/<part file name>.md`: bullets for what was fixed, added, and left unresolved (max 30 lines).
- Final reply: max 10 lines (counts fixed/added, unresolved items).
