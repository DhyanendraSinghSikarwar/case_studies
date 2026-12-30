"""Draws the pictures used in the README."""
from pathlib import Path

import duckdb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e3e3e3", "#257de0", "#f47230"
plt.rcParams.update({"font.size": 11, "text.color": INK, "axes.edgecolor": GRID, "axes.labelcolor": SOFT,
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.spines.left": False})


def finish(fig, ax, main, small, name):
    ax.set_title(main, loc="left", fontsize=14, fontweight="bold", pad=26)
    ax.text(0, 1.03, small, transform=ax.transAxes, color=SOFT, fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=140, facecolor="white")
    plt.close(fig)


def events_per_session():
    con = duckdb.connect(str(ROOT / "data" / "search.duckdb"), read_only=True)
    d = con.sql("""SELECT test_group, LEAST(events, 8) AS events, COUNT(*) AS n FROM sessions GROUP BY ALL""").df()
    con.close()
    d = d.pivot(index="events", columns="test_group", values="n").fillna(0)
    d = 100 * d / d.sum()
    fig, ax = plt.subplots(figsize=(8.4, 4))
    for shift, group, colour in [(-0.2, "a", BLUE), (0.2, "b", ORANGE)]:
        bars = ax.bar(d.index + shift, d[group], width=0.37, color=colour, label=f"Group {group}")
        ax.bar_label(bars, fmt="%.0f%%", padding=2, fontsize=9, color=INK)
    ax.set_xticks(d.index, [str(i) for i in d.index[:-1]] + ["8 or more"])
    ax.set_xlabel("Events in the session")
    ax.set_yticks([])
    ax.set_ylim(0, 82)
    ax.legend(frameon=False, ncols=2, loc="upper right")
    finish(fig, ax, "Group a has no one-event sessions at all",
           "Share of each group's sessions, by number of recorded events", "chart_1_missing_sessions.png")


def false_alarms():
    f = pd.read_csv(OUT / "07_false_alarms.csv").query("sessions_from == 'Group a'")
    names = ["Sessions with a click,\none look at the end", "Sessions with a click,\na look every day",
             "Clicks per search,\ncounted per session", "Clicks per search,\neach search on its own"]
    fig, ax = plt.subplots(figsize=(8.4, 3.8))
    bars = ax.barh(names, f["false_alarm_pct"], color=BLUE, height=0.55)
    ax.bar_label(bars, fmt="%.1f%%", padding=4, color=INK)
    ax.axvline(5, color=SOFT, linewidth=1, linestyle=(0, (4, 3)))
    ax.text(5.6, -0.55, "5% is what a sound method gives", color=SOFT, fontsize=9)
    ax.invert_yaxis()
    ax.set_ylim(3.5, -0.85)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="y", length=0, labelcolor=INK)
    ax.set_xlim(0, f["false_alarm_pct"].max() * 1.2)
    finish(fig, ax, "Two habits that invent winners",
           "False alarms in 2,000 tests where nothing was changed, sessions of group a", "chart_2_false_alarms.png")


if __name__ == "__main__":
    events_per_session()
    false_alarms()
