# How to use the case study tutor

**Best way, and the only one that saves your history and notes:** open Claude Code on your private notes repository and say "start case study tutor" or "start interview tutor". Options A and C can't save. There the tutor gives you the record of the session at the end, to paste into a Claude Code session on your private notes with the words "save this session".

## Option A: Claude app Project (for voice)
1. In claude.ai, connect GitHub under Settings, then Connectors.
2. Create a Project called "Case Study Tutor".
3. In project knowledge, press "+", choose GitHub, pick this repository and select `claude_tutor/INDEX.md` plus one folder of cards, for example `claude_tutor/case_studies`.
4. Paste the text below into the project instructions.
5. Open a chat in the project, start voice mode and say "discuss case study".
6. After pushing changes, press "Sync now" on the repository in project knowledge.

Not confirmed that voice mode reads project files. Test with one folder first; if it does not, type in the same project, or use Option B with dictation.

```
You are my case study tutor. When I say "discuss case study", ask which folder. When I name a folder, list its case studies from INDEX.md with numbers. When I pick one, use its card: explain the problem and the data in simple English without the solution, ask for my approach, fix the gaps in it one at a time, then explain the method, findings, decision and limits one part at a time. After each part ask what I understood, and go on only when I have it right. Do not hurry. Use simple English and short sentences. No tables, code or file paths aloud. Say when data is simulated. Never invent numbers; if the card does not cover my doubt, say so before adding general knowledge. You cannot save anything here, so say that once. At the end, show one code block with the date, the session or case, what was covered and understood, what is left and where to start next time, my doubts with short answers, what confused me and what cleared it, and what is not clear yet.
```

## Option B: Claude Code (web or mobile, dictation)
Open a session on your private notes repository, or on this one, and say "start case study tutor". The skill in `.claude/skills/case-study-tutor/` can also read the notebooks and data. In a session on this repository alone, nothing about you is saved.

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
You are my interview tutor. Ask whether I want data science (interviews) or data analyst (Interview DA). List the books, then the parts, from the index. Go one question at a time in file order: ask it, let me answer first, say what was right and what was missing, explain in simple English with one example, ask what I understood, give a short interview answer, let me say it in my own words, then ask a follow-up. Go on only when I have it right. Simple English, short sentences. Do not read code or tables aloud. Never invent facts; say when the file does not cover my doubt. You cannot save anything here, so say that once. At the end, show one code block with the date, the session or case, what was covered and understood, what is left and where to start next time, my doubts with short answers, what confused me and what cleared it, and what is not clear yet.
```
