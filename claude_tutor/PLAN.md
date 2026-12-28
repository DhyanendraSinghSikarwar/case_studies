# Plan: review the case studies, then make them explainable by Claude (voice or text)

## Teaching plan (28 December 2026)
All content is divided into sessions, the most important first, with the basics before what depends on them. These files are the plan the tutors follow:

| Tutor | Plan | Sessions |
|---|---|---|
| Case studies | [SESSIONS_case_studies.md](SESSIONS_case_studies.md) | 180, for all 154 cases |
| Interviews, round 1 | [SESSIONS_interviews.md](SESSIONS_interviews.md) | 52, for the 287 most important questions: every must-do question first, topic by topic, in sessions 1 to 34 |
| Interviews, round 2 | [SESSIONS_interviews_round2.md](SESSIONS_interviews_round2.md) | 224, for the other 783 three-star questions |

In each session the tutor explains in simple English, asks for the learner's approach or answer, fixes the gaps, and goes on only when the learner has understood. What isn't finished goes on in an added session. The learner's history and notes are kept in a private place, never here.

The rest of this page is how the cases were reviewed and the tutor was built.

## Order
| # | Step | Scope |
|---|---|---|
| 0 | Finish `Interview_DA` | Remaining reviewers, reorder once, verify |
| 1 | Review and fix `case_studies/` | 53 notebooks (30 fintech, 23 ecommerce) and their docs |
| 2 | Review and fix `stats_case_study/` | 27 cases |
| 3 | Review and fix `ml_metrics_casestudy/` | 14 files |
| 4 | Review and fix the rest | `ml_industry_case_studies/` (60 cases), cheatsheet. `isb_ampba/` skipped (2026-12-25, your call) |
| 5 | Build the tutor layer (below) | All case-study folders |
| 6 | Test it | A fresh agent with only the tutor files answers as you would ask |

## Review checks (steps 1-4)
- Run the code; compare printed results with the written conclusions.
- Statistics and ML correctness: leakage, assumptions, metric choice, business arithmetic.
- Synthetic vs real data clearly stated; dated facts checked (search snippets only).
- Stale status tables, broken links, wording.
- Notebooks run in a temporary copy, so data files are not rewritten by testing.

## Tutor layer (new files only; originals untouched)
| File | Purpose |
|---|---|
| `claude_tutor/INDEX.md` | Folders, then every case study with a number and one line |
| `claude_tutor/<folder>/<nn>_<name>.md` | One plain-English card per case |
| `.claude/skills/case-study-tutor/SKILL.md` | How Claude runs the session |
| `claude_tutor/VOICE_SETUP.md` | Setup steps, plus instructions to paste into a Claude Project |
| `CLAUDE.md` (root, new) | Points Claude to the skill and index |

### Card contents
- 30-second summary; business problem; data (real or simulated)
- Approach step by step, and why; results with numbers from the reviewed code
- Decision and business impact; limits
- Likely doubts with answers; words explained simply
- Paths to the source files for deeper questions
- Written to be read aloud: short sentences, no tables or code unless asked

### How a session goes
1. "Start case study tutor" → Claude says where you stopped and what comes next.
2. The case in simple English, without the solution.
3. Your approach, then the gaps in it, one at a time.
4. The rest of the case in parts. After each, you say what you understood.
5. Doubts are answered from the card, then the source file. Notes and history are saved privately.

## Where voice can work
| Option | Voice | Note |
|---|---|---|
| Claude app: a Project with `claude_tutor/` added from GitHub | Voice mode | Recommended. Not confirmed that project files are used in voice: test with one folder first. Press "Sync now" after you push |
| Claude Code (web or mobile) opened on this repo | Dictation only | Skill loads automatically; can open notebooks and data |

## Decisions made (say if you want different)
- Cards are separate files, one per case, so only one folder need be loaded at a time.
- Work stays on the current branch; merging to `main` is yours.
- The repository is already public, so pushed branches are visible now.

Sources: [voice mode](https://support.claude.com/en/articles/11101966-using-voice-mode-on-claude-mobile-apps), [GitHub in Claude](https://support.claude.com/en/articles/10167454-use-the-github-integration) (search snippets).
