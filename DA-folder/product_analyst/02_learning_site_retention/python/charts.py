"""Draws the pictures used in the README from the answer files."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e3e3e3", "#257de0", "#f47230"
plt.rcParams.update({"font.size": 11, "text.color": INK, "axes.edgecolor": GRID, "axes.labelcolor": SOFT,
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False,
                     "axes.spines.right": False})


def finish(fig, ax, main, small, name):
    ax.set_title(main, loc="left", fontsize=14, fontweight="bold", pad=26)
    ax.text(0, 1.03, small, transform=ax.transAxes, color=SOFT, fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=140, facecolor="white")
    plt.close(fig)


def retention():
    c = pd.read_csv(OUT / "q04a_cohorts.csv")
    fig, ax = plt.subplots(figsize=(8.4, 4.2))
    ax.axvspan(10.5, 13.5, color="#f3f3f3")
    ax.text(12, 95, "Christmas for\nOctober starters", ha="center", va="top", color=SOFT, fontsize=9)
    for name, colour, shift in [("Feb 2013", ORANGE, 0), ("Oct 2013", BLUE, 0)]:
        g = c[c["started"] == name]
        ax.plot(g["week_no"], g["retention_pct"], color=colour, linewidth=2, label=f"Started {name}")
    ax.set_ylim(0, 100)
    ax.set_xlim(1, 32)
    ax.set_xlabel("Week of the course")
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="lower left")
    finish(fig, ax, "The big hole is a holiday, not lost learners",
           "Share of everyone who started that visited in each week", "chart_1_retention.png")


def first_week():
    f = pd.read_csv(OUT / "q07a_days_in_week_1.csv")
    fig, ax = plt.subplots(figsize=(8.4, 3.8))
    bars = ax.bar(f["days_active_week_1"].astype(str), f["active_week_8_pct"], color=BLUE, width=0.6)
    ax.bar_label(bars, fmt="%.0f%%", padding=3, color=INK)
    ax.set_ylim(0, 108)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Days active in week 1")
    finish(fig, ax, "Busy first weeks and staying go together",
           "Share still active in week 8", "chart_2_first_week.png")


def accounting():
    a = pd.read_csv(OUT / "q05_growth_accounting.csv").query("2 <= week_no <= 20")
    fig, ax = plt.subplots(figsize=(8.4, 4))
    ax.bar(a["week_no"], a["came_back"] + a["new_learners"], color=BLUE, width=0.7, label="Came back or new")
    ax.bar(a["week_no"], -a["lost"], color=ORANGE, width=0.7, label="Active last week, missing now")
    ax.axhline(0, color=SOFT, linewidth=0.8)
    ax.set_xticks(range(2, 21, 2))
    ax.set_xlabel("Week of the course")
    ax.yaxis.set_major_formatter(lambda v, _: f"{abs(v):,.0f}")
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="upper left", ncols=2)
    ax.set_ylim(-1700, 2600)
    finish(fig, ax, "Every week, hundreds leave and hundreds return",
           "Learners, October 2013 group", "chart_3_who_moves.png")


if __name__ == "__main__":
    retention()
    first_week()
    accounting()
