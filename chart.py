"""Draw the name's glowing sigil on the chart.

Lit squares glow (bigger = more letters).
They are joined in number order 1 -> 9 and
closed. Complete arrows glow gold.
"""
import io

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from grid import ROWS, counts, cell_letters
from grid import position, full_arrows

OBSIDIAN = "#0b0a10"
GOLD = "#d4af37"
NEON = "#5ff7ff"
GLOW = [(16, 0.04), (10, 0.08), (5, 0.2), (2, 1.0)]


def _glow(ax, xy, color, scale=1.0):
    for w, a in GLOW:
        ax.plot(xy[:, 0], xy[:, 1], color=color,
                lw=w * scale, alpha=a,
                solid_capstyle="round")


def _xy(nums):
    return np.array([position(n) for n in nums],
                    float)


def _board(ax):
    box = np.array([[-.5, -.5], [.5, -.5], [.5, .5],
                    [-.5, .5], [-.5, -.5]]) * 0.92
    for r, row in enumerate(ROWS):
        for c, num in enumerate(row):
            sq = box + [c - 1, 1 - r]
            ax.plot(sq[:, 0], sq[:, 1], color=GOLD,
                    lw=0.7, alpha=0.3)
            ax.text(c - 1.33, 1 - r + .3, str(num),
                    color=GOLD, alpha=0.6,
                    fontsize=10, family="serif",
                    ha="center", va="center")


def _word(ax, name):
    cnt = counts(name)
    nums = sorted(cnt)
    pts = _xy(nums)
    if len(nums) > 1:
        _glow(ax, np.vstack([pts, pts[:1]]), NEON)
    for nums_, _ in full_arrows(name):
        _glow(ax, _xy(nums_), GOLD, 1.2)
    for (x, y), n in zip(pts, nums):
        s = 130 + 120 * cnt[n]
        ax.scatter(x, y, s=s * 5, color=NEON,
                   alpha=0.12, edgecolors="none")
        ax.scatter(x, y, s=s, color=NEON,
                   alpha=0.9, edgecolors="white",
                   linewidths=0.6, zorder=5)
    for n, ls in cell_letters(name).items():
        x, y = position(n)
        ax.text(x, y - .32, "".join(ls),
                color="white", fontsize=9,
                ha="center", va="center",
                family="serif", zorder=6)


def sigil_png(name, dpi=150):
    """The chart as PNG bytes."""
    fig, ax = plt.subplots(figsize=(5, 5))
    fig.patch.set_facecolor(OBSIDIAN)
    ax.set_facecolor(OBSIDIAN)
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set_aspect("equal")
    ax.set_axis_off()
    _board(ax)
    if counts(name):
        _word(ax, name)
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-1.7, 1.7)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi,
                facecolor=OBSIDIAN)
    plt.close(fig)
    return buf.getvalue()
