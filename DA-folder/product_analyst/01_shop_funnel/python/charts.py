"""Draws the three pictures used in the README from the answer files."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e3e3e3", "#257de0", "#f47230"
plt.rcParams.update({"font.size": 11, "text.parse_math": False, "text.color": INK, "axes.edgecolor": GRID, "axes.labelcolor": SOFT,
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False,
                     "axes.spines.right": False})


def title(ax, main, small):
    ax.set_title(main, loc="left", fontsize=14, fontweight="bold", pad=26)
    ax.text(0, 1.03, small, transform=ax.transAxes, color=SOFT, fontsize=10)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=140, facecolor="white")
    plt.close(fig)


def funnel():
    f = pd.read_csv(OUT / "q05a_funnel.csv")
    fig, ax = plt.subplots(figsize=(8, 3.4))
    bars = ax.barh(f["what"], f["strict_visits"], color=BLUE, height=0.55)
    for bar, n, pct in zip(bars, f["strict_visits"], f["strict_pct_of_views"]):
        ax.text(bar.get_width() + 6000, bar.get_y() + bar.get_height() / 2,
                f"{n:,.0f}  ({pct:.1f}%)", va="center", color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 620000)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="y", length=0, labelcolor=INK)
    title(ax, "Most visits end before the cart", "Visits that reached each step in order, 24 Sep 2020 to 28 Feb 2021")
    save(fig, "chart_1_funnel.png")


def weekly():
    w = pd.read_csv(OUT / "q06c_weekly.csv", parse_dates=["week_start"])
    w = w.pivot(index="week_start", columns="product_group", values="revenue").iloc[1:]  # first week is a part week
    fig, ax = plt.subplots(figsize=(8, 4))
    for name, colour in [("Everything else", BLUE), ("Video cards", ORANGE)]:
        ax.plot(w.index, w[name] / 1000, color=colour, linewidth=2)
        ax.text(w.index[-1] + pd.Timedelta(days=4), w[name].iloc[-1] / 1000, name, va="center", color=INK)
    ax.set_xlim(w.index[0], w.index[-1] + pd.Timedelta(days=42))
    ax.set_ylim(0)
    ax.yaxis.set_major_formatter(lambda v, _: f"${v:,.0f}K")
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%b %Y"))
    ax.xaxis.set_major_locator(matplotlib.dates.MonthLocator())
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    title(ax, "Video cards made all the growth", "Revenue per week, by the first product seen in the visit")
    save(fig, "chart_2_weekly_revenue.png")


def price():
    p = pd.read_csv(OUT / "q05c_segments.csv")
    p = p[p["cut"] == "Price of first product"]
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.6), sharey=True)
    for ax, column, name in [(axes[0], "cart_pct", "Visits that add to cart"),
                             (axes[1], "cart_to_buy_pct", "Carts that end in a purchase")]:
        bars = ax.barh(p["segment"].str[3:], p[column], color=BLUE, height=0.55)
        ax.bar_label(bars, fmt="%.1f%%", padding=4, color=INK)
        ax.set_xlim(0, p[column].max() * 1.2)
        ax.set_xticks([])
        ax.spines["bottom"].set_visible(False)
        ax.tick_params(axis="y", length=0, labelcolor=INK)
        ax.set_title(name, loc="left", fontsize=11, color=SOFT)
    axes[0].invert_yaxis()
    fig.suptitle("Expensive products get more carts, but lose more of them", x=0.01, ha="left",
                 fontsize=14, fontweight="bold")
    save(fig, "chart_3_price.png")


if __name__ == "__main__":
    funnel()
    weekly()
    price()
