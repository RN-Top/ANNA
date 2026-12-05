"""The 3×3 Pythagorean chart for English words.

Each letter reduces to 1-9 and lights its
square. Order of letters does not matter.
"""
from collections import Counter

from cipher import letters, reduction

# Rows top to bottom (traditional chart).
ROWS = [[3, 6, 9],
        [2, 5, 8],
        [1, 4, 7]]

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


def position(num):
    """(x, y) of a number; centre square = (0, 0)."""
    for r, row in enumerate(ROWS):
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
