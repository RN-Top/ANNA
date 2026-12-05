"""Trace a word as a glowing path over a template.

Rule (fixed, so the same word always gives
the same sigil): letter's ordinal value
mod number of points = which point it lands on.
"""
import io

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

from cipher import letters, ordinal
from shapes import SHAPES, FLAT
from edges import edges_for
from glow import glow_line, glow_dot

OBSIDIAN = "#0b0a10"
GOLD = "#d4af37"
NEON = "#5ff7ff"
ROSE = "#ff5fd2"


def path_for(text, n):
    """Point index for each letter."""
    return [ordinal(c) % n for c in letters(text)]


def start_view(shape):
    """Flat templates are seen from straight above."""
    if shape in FLAT:
        return 90, -90
    return 20, 35


def build(text, shape):
    """Make the figure and axes once."""
    pts = SHAPES[shape]()
    mid = (pts.max(axis=0) + pts.min(axis=0)) / 2
    pts = pts - mid
    idx = path_for(text, len(pts))
    fig = plt.figure(figsize=(5, 5))
    fig.patch.set_facecolor(OBSIDIAN)
    ax = fig.add_subplot(111, projection="3d")
    ax.set_proj_type("ortho")
    ax.set_facecolor(OBSIDIAN)
    fig.subplots_adjust(0, 0, 1, 1)
    _template(ax, pts, shape)
    _trace(ax, pts, idx)
    _frame(ax, pts)
    return fig, ax


def draw(text, shape, elev, azim):
    """One still image (a figure)."""
    fig, ax = build(text, shape)
    ax.view_init(elev=elev, azim=azim)
    return fig


def still_png(text, shape, elev, azim):
    """One still image as PNG bytes."""
    fig = draw(text, shape, elev, azim)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150,
                facecolor=OBSIDIAN)
    plt.close(fig)
    return buf.getvalue()


def spin_gif(text, shape, elev, frames=36):
    """A looping GIF that turns the sigil."""
    fig, ax = build(text, shape)
    start = start_view(shape)[1]
    pics = []
    for k in range(frames):
        ax.view_init(elev=elev,
                     azim=start + k * 360 / frames)
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=72,
                    facecolor=OBSIDIAN)
        buf.seek(0)
        pics.append(Image.open(buf).convert("P"))
    plt.close(fig)
    out = io.BytesIO()
    pics[0].save(out, format="GIF", save_all=True,
                 append_images=pics[1:],
                 duration=80, loop=0)
    return out.getvalue()


def _template(ax, pts, shape):
    for i, j in edges_for(shape, pts):
        a, b = pts[i], pts[j]
        ax.plot([a[0], b[0]], [a[1], b[1]],
                [a[2], b[2]], color=GOLD,
                lw=0.7, alpha=0.28)
    ax.scatter(pts[:, 0], pts[:, 1], pts[:, 2],
               s=28, color=GOLD, alpha=0.7,
               edgecolors="none")


def _trace(ax, pts, idx):
    if not idx:
        return
    p = pts[idx]
    last = p[-1]
    # Close the shape: return to the first point.
    if len(idx) > 1:
        p = pts[idx + [idx[0]]]
    glow_line(ax, p[:, 0], p[:, 1], p[:, 2], NEON)
    glow_dot(ax, p[0], ROSE)
    glow_dot(ax, last, NEON, marker="s")


def _frame(ax, pts):
    r = (pts ** 2).sum(axis=1).max() ** 0.5
    ax.set_xlim(-r, r)
    ax.set_ylim(-r, r)
    ax.set_zlim(-r, r)
    ax.set_box_aspect((1, 1, 1), zoom=1.35)
    ax.set_axis_off()
