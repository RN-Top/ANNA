"""Flat layouts where every letter has a home.

Each layout gives 26 (x, y) points, A first.
"""
import numpy as np

PHI = (1 + 5 ** 0.5) / 2
GOLDEN_ANGLE = np.pi * (3 - 5 ** 0.5)  # 137.5°


def spiral_points():
    """Letters seeded like a sunflower head.

    Letter i sits at i × golden angle, radius √i.
    This is the Fibonacci pattern in seeds.
    """
    pts = []
    for i in range(1, 27):
        a = i * GOLDEN_ANGLE
        r = i ** 0.5
        pts.append((r * np.cos(a), r * np.sin(a)))
    return np.array(pts)


def spiral_curve():
    """A golden spiral line to draw behind."""
    t = np.linspace(0, 4 * np.pi, 400)
    r = 0.35 * PHI ** (t * 2 / np.pi)
    r = r / r.max() * 26 ** 0.5
    return r * np.cos(t), r * np.sin(t)


def wheel_points():
    """26 letters around a circle, A at top."""
    pts = []
    for i in range(26):
        a = np.pi / 2 - i * 2 * np.pi / 26
        pts.append((np.cos(a), np.sin(a)))
    return np.array(pts)


def rotate(pts, ang):
    """Turn (x, y) points by ang radians."""
    c, s = np.cos(ang), np.sin(ang)
    m = np.array([[c, -s], [s, c]])
    return pts @ m.T
