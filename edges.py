"""Edge lines for drawing each template."""
import numpy as np

# Tree of Life paths (by sephirah index 0-9).
TREE_PATHS = [
    (0, 1), (0, 2), (0, 5), (1, 2), (1, 3),
    (1, 5), (2, 4), (2, 5), (3, 4), (3, 5),
    (3, 6), (4, 5), (4, 7), (5, 6), (5, 7),
    (5, 8), (6, 7), (6, 8), (6, 9), (7, 8),
    (7, 9), (8, 9),
]


def nearest_edges(pts):
    """Join every pair at the shortest distance.

    For Platonic solids this gives the true edges.
    """
    n = len(pts)
    d = {}
    for i in range(n):
        for j in range(i + 1, n):
            d[(i, j)] = np.linalg.norm(pts[i] - pts[j])
    low = min(d.values())
    return [k for k, v in d.items()
            if abs(v - low) < 1e-6]


def all_pairs(pts):
    """Every line between every point."""
    n = len(pts)
    return [(i, j) for i in range(n)
            for j in range(i + 1, n)]


def edges_for(name, pts):
    if name == "Tree of Life":
        return TREE_PATHS
    if name == "Metatron's Cube":
        return all_pairs(pts)
    return nearest_edges(pts)
