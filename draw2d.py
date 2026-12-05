"""Golden Spiral and Mandala sigils (flat).

Each letter goes to its home point (A=1 ... Z=26),
the path closes back to the start, and a second
word can be laid over the first.
"""
import io
import string

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

from cipher import letters, ordinal
from layouts import spiral_points, spiral_curve
from layouts import wheel_points, rotate

OBSIDIAN = "#0b0a10"
GOLD = "#d4af37"
NEON = "#5ff7ff"
ROSE = "#ff5fd2"
GLOW = [(14, 0.04), (9, 0.08), (5, 0.18), (2, 1.0)]


def homes(word):
    """Letter -> index 0..25 of its home point."""
    return [ordinal(c) - 1 for c in letters(word)]


def closed(idx):
    return idx + [idx[0]] if len(idx) > 1 else idx


def glow(ax, xy, color, scale=1.0):
    for w, a in GLOW:
        ax.plot(xy[:, 0], xy[:, 1], color=color,
                lw=w * scale, alpha=a,
                solid_capstyle="round")


def new_fig():
    fig, ax = plt.subplots(figsize=(5, 5))
    fig.patch.set_facecolor(OBSIDIAN)
    ax.set_facecolor(OBSIDIAN)
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set_aspect("equal")
    ax.set_axis_off()
    return fig, ax


def spiral(word, word2="", turn=0.0):
    """Golden Spiral sigil. Returns a figure."""
    fig, ax = new_fig()
    pts = rotate(spiral_points(), turn)
    sx, sy = spiral_curve()
    cs = rotate(np.c_[sx, sy], turn)
    ax.plot(cs[:, 0], cs[:, 1], color=GOLD,
            lw=0.8, alpha=0.35)
    ax.scatter(pts[:, 0], pts[:, 1], s=20,
               color=GOLD, alpha=0.6)
    for k, (x, y) in enumerate(pts):
        ax.text(x * 1.09, y * 1.09,
                string.ascii_uppercase[k],
                color=GOLD, alpha=0.55, fontsize=7,
                ha="center", va="center",
                family="serif")
    _paths(ax, pts, word, word2)
    r = 26 ** 0.5 * 1.18
    ax.set_xlim(-r, r)
    ax.set_ylim(-r, r)
    return fig


def mandala(word, folds, word2="", turn=0.0):
    """Word on an alphabet wheel, repeated
    `folds` times around and mirrored."""
    fig, ax = new_fig()
    base = wheel_points()
    ring = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(ring), np.sin(ring),
            color=GOLD, lw=0.6, alpha=0.3)
    words = [(word, NEON)]
    if word2.strip():
        words.append((word2, ROSE))
    for w, color in words:
        idx = homes(w)
        if not idx:
            continue
        xy = base[closed(idx)]
        for k in range(folds):
            ang = turn + k * 2 * np.pi / folds
            p = rotate(xy, ang)
            m = p * np.array([-1, 1])
            glow(ax, p, color, 0.4)
            glow(ax, m, color, 0.25)
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    return fig


def _paths(ax, pts, word, word2):
    a = homes(word)
    if a:
        glow(ax, pts[closed(a)], NEON)
        _dot(ax, pts[a[0]], NEON)
    if word2.strip():
        b = homes(word2)
        if b:
            glow(ax, pts[closed(b)], ROSE, 0.8)
            _dot(ax, pts[b[0]], ROSE)
        for i in shared(word, word2):
            _dot(ax, pts[i], "white", 160)


def _dot(ax, p, color, size=70):
    ax.scatter(*p, s=size * 5, color=color,
               alpha=0.15, edgecolors="none")
    ax.scatter(*p, s=size, color=color,
               edgecolors="white", linewidths=0.6,
               zorder=5)


def shared(word, word2):
    """Home points both words pass through."""
    return sorted(set(homes(word)) & set(homes(word2)))


def to_png(fig, dpi=150):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi,
                facecolor=OBSIDIAN)
    plt.close(fig)
    return buf.getvalue()


def spin_gif(make, span=2 * np.pi, frames=36):
    """make(turn) -> figure. Turns through
    `span` radians. Returns GIF bytes."""
    pics = []
    for k in range(frames):
        fig = make(k * span / frames)
        pics.append(Image.open(io.BytesIO(
            to_png(fig, dpi=64))).convert("P"))
    out = io.BytesIO()
    pics[0].save(out, format="GIF", save_all=True,
                 append_images=pics[1:],
                 duration=80, loop=0)
    return out.getvalue()
