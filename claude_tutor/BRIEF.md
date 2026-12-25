# Brief: review one set of case studies, then write its tutor cards. Today: 2026-12-25

You own ONLY the cases named in your task. Repo root: /home/user/case_studies. No git commands.

## Part 1: review and fix the originals
- Read the notebook/document end to end (read notebooks as source + text outputs; skip image blobs).
- Run the code in a COPY of the folder under your scratchpad, so repo data is not rewritten. Interpreter: make or reuse a venv under the scratchpad from the folder's requirements.txt.
- Check: errors; written conclusions that disagree with outputs; leakage; wrong statistics or assumptions; metric choice; business arithmetic; synthetic vs real data stated; dated facts (WebSearch, snippets only, never invent); broken links; stale status tables; unclear wording.
- Fix what is wrong. If you change notebook code, re-execute it in the copy and copy back only the .ipynb (never regenerated data). If a `_build/` source generates that notebook, apply the same fix there. If your fix changes a data generator, also copy back the data files it changes. Do not restructure or rewrite what already works.

## Part 2: one tutor card per case, `claude_tutor/<source folder path>/<case file stem>.md`
Read aloud by Claude, so: plain simple English, short sentences, no tables, no code, no symbols that sound odd spoken. Under 1,200 words. Numbers only from the reviewed outputs. Sections:
```
# <Case title in plain words>
Source: <repo paths of the notebook/doc/data>
## In 30 seconds
## The business problem
## The data            (say clearly if simulated)
## How we solved it    (numbered steps, each with why)
## What we found       (key numbers)
## What the business should do
## Limits
## Likely questions    (8 to 10, each "Q:" then "A:" in 2 to 4 sentences; include "why not <other method>?")
## Words explained
```
Also write `claude_tutor/<source folder path>/_list.md`: one line per case, `- <file stem> | <plain title> | <one sentence>` (only your cases; append if it exists).

## Deliverables
`claude_tutor/review/<your task name>.md`: what was fixed, what is unresolved (max 40 lines). Final reply: max 8 lines.
