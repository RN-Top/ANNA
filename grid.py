"""The 3×3 number grid for English words.

Pythagorean numbers: A=1 ... I=9, J=1 ... R=9,
S=1 ... Z=8. Each word lights up the squares
of the numbers it contains, in any order.
"""
from collections import Counter

from cipher import letters, reduction

# Rows top to bottom.
LAYOUTS = {
    "Pythagorean Chart": [[3, 6, 9],
                          [2, 5, 8],
                          [1, 4, 7]],
    "Lo Shu Square": [[4, 9, 2],
                      [3, 5, 7],
                      [8, 1, 6]],
}

# Traditional names, Pythagorean Chart only.
ARROWS = {
    (3, 6, 9): "Intellect",
    (2, 5, 8): "Emotional Balance",
    (1, 4, 7): "Practicality",
    (1, 2, 3): "Planning",
    (4, 5, 6): "Willpower",
    (7, 8, 9): "Action",
    (1, 5, 9): "Determination",
    (3, 5, 7): "Spirituality",
}


def counts(word):
    """How many letters land on each number."""
    return Counter(reduction(c) for c in letters(word))


def cell_letters(word):
    """Number -> letters of the word on it."""
    out = {}
    for c in letters(word):
        out.setdefault(reduction(c), []).append(c)
    return out


def position(layout, num):
    """(x, y) of a number; centre square = (0, 0)."""
    rows = LAYOUTS[layout]
    for r, row in enumerate(rows):
        if num in row:
            return row.index(num) - 1, 1 - r
    raise ValueError(num)


def full_arrows(word):
    """Arrows whose three numbers are all lit."""
    lit = set(counts(word))
    return [(nums, name) for nums, name
            in ARROWS.items() if lit >= set(nums)]


def missing(word):
    """Numbers 1-9 the word never touches."""
    return [n for n in range(1, 10)
            if n not in counts(word)]
