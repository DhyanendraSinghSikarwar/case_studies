#!/usr/bin/env python3
"""Sessions, history and notes of the two data analyst tutors. The tutor runs it; the learner never has to.

  python3 da_sessions.py start LIST                         where we are, what is next, what to repeat
  python3 da_sessions.py show LIST SESSION                  one session by its number, with its files
  python3 da_sessions.py finish LIST SESSION --covered ".." [--doubts ".."] [--hard ".."]
  python3 da_sessions.py unfinished LIST SESSION --covered ".." --left ".." --resume ".." [--doubts ..] [--hard ..]
  python3 da_sessions.py understood LIST "concept"          a hard point is clear now
  python3 da_sessions.py mark QUESTION weak|okay|confident [--topic ".."]     (interviews)
  python3 da_sessions.py doubts LIST --about ".." --doubts ".." [--hard ".."]     a class with only doubts
  python3 da_sessions.py save "message"                     save everything to the private notes repository

LIST is interviews_da, interviews_da2, interviews_da3 or da_projects. Several points in one option: separate them with ";".
Add --date 2027-01-31 to any command to act as if it were that day.
Add --learner NAME when the private notes have more than one learner.

sessions.py beside it does the work. Here are only the lists and folders of these two tutors, so that their notes and
marks never mix with those of the other tutors, and what they need on top: a session that was stopped halfway always
comes next, also when it was taken out of order, and the history names the round.
"""
import argparse, glob, os, re, sys

sys.dont_write_bytecode = True  # leaves nothing behind in this repository
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sessions

LISTS = {
    "interviews_da": ("SESSIONS_Interview_DA.md", "interviews-da", "sessions.md"),
    "interviews_da2": ("SESSIONS_Interview_DA_round2.md", "interviews-da", "sessions_round2.md"),
    "interviews_da3": ("SESSIONS_Interview_DA_round3.md", "interviews-da", "sessions_round3.md"),
    "da_projects": ("SESSIONS_DA_projects.md", "da-projects", "sessions.md"),
}



class Plan(sessions.Plan):
    """Done sessions, then what was left of a stopped one, then the rest in the order of the plan."""

    def __init__(self, name):
        super().__init__(name)
        self.order()

    def order(self):
        self.rows.sort(key=lambda r: 0 if r[7] else 1 if r[0][-1].isalpha() else 2)

    def replan(self, first):
        self.order()
        super().replan(first)


def log(plan, row, day, a, result, base=sessions.log):
    n = plan.name[-1]
    base(plan, [f"{row[0]} of round {n}", *row[1:]] if n.isdigit() else row, day, a, result)


def question(q):
    """B4P5-Q6 is B4P05-Q6, and it has to be in the books."""
    m = re.match(r"^B(\d+)P(\d+)-Q(\d+)$", q)
    if not m:
        return q
    b, p, n = map(int, m.groups())
    f = glob.glob(os.path.join(os.path.dirname(sessions.HERE), "Interview_DA", f"Book{b:02}_*", f"Book{b:02}_" + (f"Part{p:02}.md" if p else "FAQs.md")))
    if not f or not re.search(rf"^#+ Q{n}\b", sessions.read(f[0]), re.M):
        sys.exit(f"{q} isn't in the Interview_DA books. Check book, part and question number.")
    return f"B{b}P{p:02}-Q{n}"


def extra(argv):
    p = argparse.ArgumentParser(prog="da_sessions.py " + argv[0])
    p.add_argument("list", choices=list(LISTS))
    if argv[0] == "show":
        p.add_argument("session")
    else:
        p.add_argument("--about", required=True)
        p.add_argument("--doubts", required=True)
        p.add_argument("--hard", default="")
    p.add_argument("--learner", default="")
    p.add_argument("--date")
    a = p.parse_args(argv[1:])
    sessions.who(a.learner)
    plan = Plan(a.list)
    if argv[0] == "show":
        i = plan.find(a.session)
        sessions.tell(plan, i)
        return print("Already marked: " + plan.rows[i][7] if plan.rows[i][7] else "Not done yet.")
    day, points = sessions.today(a), sessions.bullets
    entry = [f"## {sessions.show(day)}, only doubts: {sessions.cell(a.about)}", "- Doubts: " + "; ".join(points(a.doubts))]
    if points(a.hard):
        entry.append("- Not clear yet: " + "; ".join(points(a.hard)))
    if not sessions.NOTES:
        return print("RECORD TO KEEP:\n" + "\n".join(entry))
    path = sessions.place(a.list, "history.md")
    old = sessions.read(path) if os.path.exists(path) else "# History\n\nNewest first. The tutor writes here after every session and reads it before the next.\n"
    top, sep, rest = old.partition("\n## ")
    sessions.write(path, top.rstrip("\n") + "\n\n" + "\n".join(entry) + "\n" + ("\n## " + rest if sep else ""))
    rows = sessions.hard(a.list)
    new = [[x, "doubts", sessions.show(day)] for x in points(a.hard) if x.lower() not in {r[0].lower() for r in rows}]
    if new:
        sessions.write_hard(a.list, rows + new)
    print("Written in the history. The plan stays as it is.")


if __name__ == "__main__":
    args = sys.argv[1:]
    named = next((x for x in args[1:] if not x.startswith("-")), "")
    if len(args) > 1 and args[0] in ("start", "finish", "unfinished", "understood") and named not in LISTS:
        sys.exit(f"No list called {named} here. Use one of: {', '.join(LISTS)}")
    # sessions.py keeps the question marks in the folder of the list "interviews": here, this tutor's own folder
    sessions.LISTS = {**LISTS, "interviews": LISTS["interviews_da"]}
    sessions.Plan, sessions.log = Plan, log
    sessions.__doc__ = __doc__
    if args and args[0] in ("show", "doubts"):
        extra(args)
    else:
        if len(args) > 1 and args[0] == "mark":
            sys.argv = [sys.argv[0], *(question(x) for x in args)]
        sessions.main()
