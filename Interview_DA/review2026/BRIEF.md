# Review brief: Interview_DA 2026 refresh. Today: 2026-12-24

You own ONLY the files named in your task. Base dir: /home/user/case_studies/Interview_DA. Read `style_guide.md`, the relevant sections of `plan.md`, and `review2026/trends.md`.
Ignore `answers_chunks/`, `review/`, `guide_parts/`, `wave_a/` (working files).

## Do, for every question and answer (and guide section) in your files
1. Fix factual and technical errors, wrong arithmetic or answer keys, puzzles without a unique answer, text that contradicts the shown output, broken code/formulas/markdown, wrong cross-references (open the target), unclear or padded answers.
2. Verify by running: Python and pandas with `/tmp/claude-0/s/276268338464/scratchpad/venv/bin/python -I` (pip install extras into that venv); SQL with sqlite3 or duckdb on the sample data; Excel with `tools/xl_eval.py` or by recomputing; recompute aptitude, stats, guesstimate and logic answers with code. DAX, Power BI, VBA clicks cannot be run: check by hand and say "not executed" if you add any.
3. Fix dated content (versions, renamed or retired features, exams, laws). Verify with WebSearch first. Search snippets only are reliable evidence: never claim a page was opened, never invent a URL or number. If unverifiable, hedge.
4. Add missing questions that are being asked now (trends note plus your judgement). Grep the whole book first to avoid duplicates. Full template, real output. Do not pad.
5. Re-rate stars to current frequency (3 = most loops, 2 = regular, 1 = niche).
6. Match how interviewers ask NOW (formats section of the trends note): word questions as they are spoken, add the follow-up chains ("why this join?", "what if there are ties?"), live-task and case styles, and tool-allowed/banned variants, inside the existing template (Likely follow-ups, scenario questions). Do this where the evidence supports it; label it as typical, not as a company's actual question.

Never remove an existing "unverified" or "from memory" hedge unless you checked that fact.

Keep: the beginner reader, plain words, interview-ready simple code (style_guide sections 10-11). Do not add salary figures; existing sourced pay bands stay with source and date.

## Numbering and cross-references
- Do NOT reorder or renumber. Append new questions at the end of the part (or end of its `##` section) with the next numbers. A script reorders afterwards.
- The script remaps ONLY references you wrap in double braces. Wrap EVERY genuine reference to another question, using CURRENT numbers:
  `{{Q12}}` (same file), `{{Part 3 Q12}}`, `{{Book 2 Part 3 Q12}}`; ranges `{{Q3–Q7}}`; one reference per brace pair otherwise (`{{Q3}} and {{Q5}}`).
  Never wrap business quarters (Q1 sales), cell names or other non-references.
- Order will change, so replace "above / below / previous question / same table as before" with a wrapped reference ("the `employees` table in {{Q1}}").
- Do not edit `question_index.md`, files you do not own, or run git.

## Priority file (required, one per part file with questions)
`review2026/priority/<file name without .md>.txt`: one line per item, from latest and most important to least asked, e.g. `Q7`. Include new items.
- Items that only make sense together (shared dataset or passage, step-by-step chain): one line `Q12+Q13+Q14`.
- If the whole file must keep its order (timed mock set, teaching sequence), the single line `KEEP-ORDER`.

## Deliverables
- Edited files, priority files, and `review2026/notes/<file name>.md`: fixed, added, unresolved (max 25 lines).
- Final reply: max 8 lines (counts fixed/added, unresolved).
