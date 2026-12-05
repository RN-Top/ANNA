"""Draw a word on the 3×3 number grid.

Lit squares glow (bigger = more letters).
The lit squares are joined in number order
1 → 9 and closed, so the shape comes from
which numbers the word holds, not the spelling.
"""
import numpy as np

from draw2d import new_fig, glow, GOLD, NEON, ROSE
from grid import LAYOUTS, counts, cell_letters
from grid import position, full_arrows
from layouts import rotate


def _xy(layout, nums, turn):
    pts = np.array([position(layout, n)
                    for n in nums], float)
    return rotate(pts, turn)


def _board(ax, layout, word, turn):
    rows = LAYOUTS[layout]
    for r, row in enumerate(rows):
        for c, num in enumerate(row):
            sq = np.array([[-.5, -.5], [.5, -.5],
                           [.5, .5], [-.5, .5],
                           [-.5, -.5]])
            sq = sq * 0.92 + [c - 1, 1 - r]
            sq = rotate(sq, turn)
            ax.plot(sq[:, 0], sq[:, 1], color=GOLD,
                    lw=0.7, alpha=0.3)
            (x, y), = _xy(layout, [num], turn)
            ax.text(x - .33, y + .3, str(num),
                    color=GOLD, alpha=0.6,
                    fontsize=9, family="serif",
                    ha="center", va="center")


def _word(ax, layout, word, color, turn, big):
    cnt = counts(word)
    if not cnt:
        return
    nums = sorted(cnt)
    pts = _xy(layout, nums, turn)
    if len(nums) > 1:
        loop = np.vstack([pts, pts[:1]])
        glow(ax, loop, color, 0.9)
    for (x, y), n in zip(pts, nums):
        s = 120 + 110 * cnt[n]
        ax.scatter(x, y, s=s * 5, color=color,
                   alpha=0.12, edgecolors="none")
        ax.scatter(x, y, s=s, color=color,
                   alpha=0.85, edgecolors="white",
                   linewidths=0.6, zorder=5)
    if big:
        for n, ls in cell_letters(word).items():
            (x, y), = _xy(layout, [n], turn)
            ax.text(x, y - .3, "".join(ls),
                    color="white", fontsize=8,
                    ha="center", va="center",
                    family="serif", zorder=6)


def _arrows(ax, word, turn):
    for nums, _ in full_arrows(word):
        pts = _xy("Pythagorean Chart", nums, turn)
        glow(ax, pts, GOLD, 1.2)


def grid_sigil(word, layout, word2="", turn=0.0):
    """Returns a matplotlib figure."""
    fig, ax = new_fig()
    _board(ax, layout, word, turn)
    if word2.strip():
        _word(ax, layout, word2, ROSE, turn, False)
    _word(ax, layout, word, NEON, turn, True)
    if layout == "Pythagorean Chart":
        _arrows(ax, word, turn)
    r = 2.15
    ax.set_xlim(-r, r)
    ax.set_ylim(-r, r)
    return fig
