"""Turns one course run into app events that Mixpanel or Amplitude can read.

What is real: who visited, on which day of the course, which kind of page, how many clicks, when work was handed in.
What I made up, because the source does not have it:
  - the calendar date (the tools hide old events, so day 0 is moved to a recent Monday)
  - the time of day (one fixed time per kind of action)
  - the "Course Started" event on day 0, one per enrolled learner, so the tools know who to count
"""
import hashlib
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / "mixpanel_amplitude"
COURSE_RUN = "BBB 2013J"
LAST_DAY = 69                       # ten weeks are enough for funnels and retention
KIND = {                            # page types in the source -> clear event names, and the made-up hour
    "homepage": ("Opened Home Page", 9),
    "oucontent": ("Opened Lesson", 10), "resource": ("Opened Lesson", 10), "subpage": ("Opened Lesson", 10),
    "forumng": ("Opened Forum", 11),
    "quiz": ("Opened Quiz", 12), "externalquiz": ("Opened Quiz", 12),
}
OTHER = ("Opened Other Page", 13)


def recent_monday():
    """The Monday that puts day 69 at least a week in the past."""
    d = date.today() - timedelta(days=LAST_DAY + 8)
    return d - timedelta(days=d.weekday())


def main():
    con = duckdb.connect(str(ROOT / "data" / "learning.duckdb"), read_only=True)
    names = " ".join(f"WHEN '{k}' THEN '{v[0]}'" for k, v in KIND.items())
    rows = con.execute(f"""
        WITH base AS (SELECT id_student FROM learners WHERE course_run = '{COURSE_RUN}')
        SELECT id_student, 0 AS day, 'Course Started' AS event, NULL AS clicks FROM base
        UNION ALL
        SELECT id_student, day, CASE activity_type {names} ELSE '{OTHER[0]}' END, SUM(clicks)
        FROM raw_visits JOIN base USING (id_student)
        WHERE course_run = '{COURSE_RUN}' AND day BETWEEN 0 AND {LAST_DAY} GROUP BY ALL
        UNION ALL
        SELECT id_student, date_submitted, 'Handed In Work', COUNT(*)
        FROM read_parquet('{(ROOT / "data/raw/assessments.parquet").as_posix()}') JOIN base USING (id_student)
        WHERE code_module || ' ' || code_presentation = '{COURSE_RUN}' AND NOT is_banked
              AND date_submitted BETWEEN 0 AND {LAST_DAY} GROUP BY ALL
        ORDER BY 1, 2, 3""").fetchall()
    con.close()

    hour = {name: h for name, h in KIND.values()} | {OTHER[0]: OTHER[1], "Course Started": 0, "Handed In Work": 18}
    day_0 = datetime.combine(recent_monday(), datetime.min.time(), tzinfo=timezone.utc)
    counts = {}
    with open(HERE / "events.jsonl", "w", encoding="utf-8") as out:
        for student, day, event, clicks in rows:
            when = day_0 + timedelta(days=day, hours=hour[event])
            # The same event always gets the same id, so sending twice does not count twice
            key = hashlib.sha1(f"{COURSE_RUN}|{student}|{day}|{event}".encode()).hexdigest()[:32]
            item = {"event": event, "learner": f"learner-{student}", "time_ms": int(when.timestamp() * 1000),
                    "id": key, "course_day": day}
            if clicks is not None:
                item["pieces_of_work" if event == "Handed In Work" else "clicks"] = int(clicks)
            out.write(json.dumps(item) + "\n")
            counts[event] = counts.get(event, 0) + 1
    print(f"{len(rows):,} events written. Day 0 is shown as {day_0:%d %b %Y}.")
    for event, n in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"  {n:>8,}  {event}")


if __name__ == "__main__":
    main()
