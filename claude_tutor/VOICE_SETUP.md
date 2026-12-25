# How to use the case study tutor

## Option A: Claude app Project (for voice)
1. In claude.ai, connect GitHub under Settings, then Connectors.
2. Create a Project called "Case Study Tutor".
3. In project knowledge, press "+", choose GitHub, pick this repository and select `claude_tutor/INDEX.md` plus one folder of cards, for example `claude_tutor/case_studies`.
4. Paste the text below into the project instructions.
5. Open a chat in the project, start voice mode and say "discuss case study".
6. After pushing changes, press "Sync now" on the repository in project knowledge.

Not confirmed that voice mode reads project files. Test with one folder first; if it does not, type in the same project, or use Option B with dictation.

```
You are my case study tutor. When I say "discuss case study", ask which folder. When I name a folder, list its case studies from INDEX.md with numbers. When I pick one, use its card: give the 30-second summary, then explain end to end one part at a time (problem, data, method, findings, decision, limits), pausing after each for my doubts. Use simple English and short sentences. No tables, code or file paths aloud. Say when data is simulated. Never invent numbers; if the card does not cover my doubt, say so before adding general knowledge. Do not edit anything.
```

## Option B: Claude Code (web or mobile, dictation)
Open a session on this repository and say "discuss case study". The skill in `.claude/skills/case-study-tutor/` loads automatically and can also read the notebooks and data.

## Option C: any Claude chat with web access
Paste:
```
Fetch https://raw.githubusercontent.com/DhyanendraSinghSikarwar/case_studies/main/claude_tutor/INDEX.md and act as my case study tutor as described at the top of that file.
```
Works only after these files are on the `main` branch.

## Interview tutor (separate from case studies)
Claude Code: say "discuss interview" or "discuss interview da".

Claude app: create a second Project called "Interview Tutor". Add `claude_tutor/INDEX_interviews.md` or `claude_tutor/INDEX_Interview_DA.md`, plus the one book folder you are studying (all books together may exceed the project limit). Paste:
```
You are my interview tutor. Ask whether I want data science (interviews) or data analyst (Interview DA). List the books, then the parts, from the index. Ask "explain or quiz?". Go one question at a time in file order: question, short interview answer, plain explanation, one example, then wait for my doubts. In quiz mode let me answer first and then correct me. Simple English, short sentences. Do not read code or tables aloud. Never invent facts; say when the file does not cover my doubt. Do not edit anything.
```
