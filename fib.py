"""Fibonacci-family sequences.

order 2 = Fibonacci, 3 = Tribonacci, etc.
Each new term = sum of the last `order` terms.
`mult` scales the whole finished sequence:
mult 2 -> 0, 2, 2, 4, 6, 10, 16 ...
"""


def make_seeds(seeds, order):
    """Pad or trim seeds to match the order."""
    s = [int(x) for x in seeds]
    while len(s) < order:
        s.append(1)
    return s[:order]


def sequence(seeds, order, length, mult=1):
    """Return `length` terms of the sequence."""
    order = max(1, int(order))
    seq = make_seeds(seeds, order)
    while len(seq) < length:
        seq.append(sum(seq[-order:]))
    return [x * mult for x in seq[:length]]


def parse_seeds(text):
    """Turn '0, 1' into [0, 1]. Bad parts skip."""
    out = []
    for part in text.replace(" ", "").split(","):
        if part.lstrip("-").isdigit():
            out.append(int(part))
    return out or [0, 1]
