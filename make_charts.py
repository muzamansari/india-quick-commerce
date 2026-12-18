"""Builds the three charts for the quick-commerce data story.
Run from this folder:  python make_charts.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
OUT = HERE / "charts"
OUT.mkdir(exist_ok=True)

COLORS = {"Blinkit": "#257de0", "Instamart": "#f47230"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"
SOURCE = "Source: Eternal and Swiggy shareholder letters; some quarters derived from reported growth rates (see CSV)."

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": TEXT,
    "axes.edgecolor": GRID, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2,
})

df = pd.read_csv(HERE / "data" / "qcommerce_quarterly.csv")
order = list(dict.fromkeys(df.sort_values("quarter_end").quarter))
df["q_idx"] = df.quarter.map(order.index)
common = order[order.index("Q4FY25"):]


def frame(ax, title, subtitle):
    ax.set_title(title, loc="left", fontsize=15, weight="bold", pad=40 if "\n" in subtitle else 28)
    ax.text(0, 1.03, subtitle, transform=ax.transAxes, fontsize=10.5, color=TEXT2, va="bottom")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def finish(fig, name):
    fig.text(0.01, 0.015, SOURCE, fontsize=8, color=TEXT2)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(OUT / name, dpi=200, facecolor="white")
    plt.close(fig)


# 1. Dark stores
fig, ax = plt.subplots(figsize=(9, 5))
for p, g in df.groupby("platform"):
    g = g.sort_values("q_idx")
    ax.plot(g.q_idx, g.dark_stores, color=COLORS[p], lw=2, marker="o", ms=5)
    last = g.iloc[-1]
    ax.annotate(f"{p}\n{last.dark_stores:,}", (last.q_idx, last.dark_stores),
                xytext=(8, 0), textcoords="offset points", va="center", fontsize=10, color=TEXT)
ax.set_xticks(range(len(order)), order, rotation=0, fontsize=9)
ax.set_xlim(-0.3, len(order) - 0.3)
ax.set_ylim(0, 3000)
ax.set_ylabel("")
frame(ax, "Blinkit has opened stores twice as fast as Instamart",
      "Dark stores at quarter end (Blinkit series starts Jan-Mar 2025)")
finish(fig, "c1_dark_stores.png")

# 2. Order value per store, indexed (Q4FY25 = 100)
c = df[df.quarter.isin(common)].copy()
c["per_store"] = c.order_value_cr / c.dark_stores
c["index"] = c.groupby("platform").per_store.transform(lambda s: s / s.iloc[0] * 100)
fig, ax = plt.subplots(figsize=(9, 5))
for p, g in c.groupby("platform"):
    g = g.sort_values("q_idx")
    x = [common.index(q) for q in g.quarter]
    ax.plot(x, g["index"], color=COLORS[p], lw=2, marker="o", ms=5)
    ax.annotate(f"{p}  {g['index'].iloc[-1]:.0f}", (x[-1], g["index"].iloc[-1]),
                xytext=(8, 0), textcoords="offset points", va="center", fontsize=10)
ax.axhline(100, color=TEXT2, lw=0.8, ls="--")
ax.set_xticks(range(len(common)), common, fontsize=9)
ax.set_xlim(-0.3, len(common) - 0.1)
frame(ax, "Instamart squeezed more out of each store; Blinkit opened more stores",
      "Quarterly order value per dark store, Jan-Mar 2025 = 100\n"
      "Blinkit: net order value. Instamart: gross order value. Compare growth, not levels.")
finish(fig, "c2_value_per_store.png")

# 3. Adjusted EBITDA
fig, ax = plt.subplots(figsize=(9, 5))
w = 0.38
for i, (p, g) in enumerate(c.groupby("platform")):
    g = g.sort_values("q_idx")
    x = np.arange(len(common)) + (i - 0.5) * w
    ax.bar(x, g.adj_ebitda_cr, width=w - 0.04, color=COLORS[p], label=p)
    v = g.adj_ebitda_cr.iloc[-1]
    ax.annotate(f"{v:+,}", (x[-1], v), xytext=(0, 4 if v > 0 else -12),
                textcoords="offset points", ha="center", fontsize=9)
ax.axhline(0, color=TEXT2, lw=0.8)
ax.set_xticks(range(len(common)), common, fontsize=9)
ax.legend(frameon=False, loc="upper left", ncol=2)
frame(ax, "Blinkit now turns a profit; Instamart still loses ~Rs 900 cr a quarter",
      "Adjusted EBITDA, Rs crore")
finish(fig, "c3_adj_ebitda.png")

# Key numbers for the write-up
first, last = c[c.quarter == "Q4FY25"].set_index("platform"), c[c.quarter == "Q2FY27"].set_index("platform")
for p in COLORS:
    print(p, "stores", first.dark_stores[p], "->", last.dark_stores[p],
          f"({last.dark_stores[p] / first.dark_stores[p] - 1:+.0%})",
          "| value", first.order_value_cr[p], "->", last.order_value_cr[p],
          f"({last.order_value_cr[p] / first.order_value_cr[p] - 1:+.0%})",
          f"| per store Rs {first.per_store[p]:.2f} cr -> {last.per_store[p]:.2f} cr")
