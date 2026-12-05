"""Neon glow lines for 3D matplotlib axes.

A glow is the same line drawn several times:
wide and faint underneath, thin and bright on top.
"""

LAYERS = [(14, 0.04), (9, 0.08), (5, 0.18), (2, 1.0)]


def glow_line(ax, xs, ys, zs, color, scale=1.0):
    for width, alpha in LAYERS:
        ax.plot(xs, ys, zs, color=color,
                lw=width * scale, alpha=alpha,
                solid_capstyle="round")


def glow_dot(ax, p, color, marker="o", size=90):
    for grow, alpha in ((6, 0.06), (3, 0.15)):
        ax.scatter(*p, s=size * grow, color=color,
                   alpha=alpha, marker=marker,
                   edgecolors="none")
    ax.scatter(*p, s=size, color=color,
               marker=marker, edgecolors="white",
               linewidths=0.8)
