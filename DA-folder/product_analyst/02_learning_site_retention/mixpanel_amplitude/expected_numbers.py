"""Works out what the reports in the tool should show, so you can check that you built them right."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DAY = 24 * 3600 * 1000
STEPS = ["Course Started", "Opened Lesson", "Opened Quiz", "Handed In Work"]
WINDOW_DAYS = 30


def main():
    people = {}
    for line in (HERE / "events.jsonl").open(encoding="utf-8"):
        e = json.loads(line)
        people.setdefault(e["learner"], []).append((e["time_ms"], e["event"]))

    rows = []
    # Retention: started the course, then opened the home page in week 0, 1, 2 ...
    weeks = [0] * 10
    for events in people.values():
        start = min(t for t, name in events if name == "Course Started")
        for w in {(t - start) // (7 * DAY) for t, name in events if name == "Opened Home Page"}:
            weeks[w] += 1
    for w, n in enumerate(weeks):
        rows.append(["Retention", "Less than 1 week" if w == 0 else f"Week {w}", n, round(100 * n / len(people), 1)])

    # Funnel: each step must come after the one before, all within 30 days of the start
    reached = [0] * len(STEPS)
    for events in people.values():
        now, start = None, None
        for i, step in enumerate(STEPS):
            later = [t for t, name in events if name == step and (now is None or t >= now)
                     and (start is None or t < start + WINDOW_DAYS * DAY)]
            if not later:
                break
            now = min(later)
            start = now if start is None else start
            reached[i] += 1
    for step, n in zip(STEPS, reached):
        rows.append(["Funnel, 30 days", step, n, round(100 * n / reached[0], 1)])

    with open(HERE / "expected_in_the_tool.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([["report", "step", "learners", "percent"], *rows])
    for r in rows:
        print(*r, sep=" | ")


if __name__ == "__main__":
    main()
