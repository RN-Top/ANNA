"""Points for each sacred-geometry template.

2D templates have z = 0.
"""
import numpy as np

PHI = (1 + 5 ** 0.5) / 2


def tree_of_life():
    """10 sephiroth, Kether at top."""
    pts = [
        (0, 4), (1, 3.3), (-1, 3.3),
        (1, 2), (-1, 2), (0, 1.5),
        (1, 0.7), (-1, 0.7), (0, 0.2),
        (0, -1),
    ]
    return np.array([(x, y, 0) for x, y in pts])


def metatron():
    """13 circle centers: center + 2 hexagons."""
    pts = [(0, 0, 0)]
    for r in (1, 2):
        for k in range(6):
            a = np.pi / 2 + k * np.pi / 3
            pts.append((r * np.cos(a), r * np.sin(a), 0))
    return np.array(pts)


def tetrahedron():
    return np.array([
        (1, 1, 1), (1, -1, -1),
        (-1, 1, -1), (-1, -1, 1),
    ])


def cube():
    s = (-1, 1)
    return np.array([(x, y, z)
                     for x in s for y in s for z in s])


def octahedron():
    return np.array([
        (1, 0, 0), (-1, 0, 0), (0, 1, 0),
        (0, -1, 0), (0, 0, 1), (0, 0, -1),
    ])


def icosahedron():
    p = PHI
    pts = []
    for a in (-1, 1):
        for b in (-p, p):
            pts += [(0, a, b), (a, b, 0), (b, 0, a)]
    return np.array(pts)


def dodecahedron():
    p, q = PHI, 1 / PHI
    s = (-1, 1)
    pts = [(x, y, z) for x in s for y in s for z in s]
    for a in s:
        for b in s:
            pts += [(0, a * q, b * p),
                    (a * q, b * p, 0),
                    (a * p, 0, b * q)]
    return np.array(pts)


SHAPES = {
    "Tree of Life": tree_of_life,
    "Metatron's Cube": metatron,
    "Tetrahedron": tetrahedron,
    "Cube": cube,
    "Octahedron": octahedron,
    "Dodecahedron": dodecahedron,
    "Icosahedron": icosahedron,
}

FLAT = {"Tree of Life", "Metatron's Cube"}
