"""English ciphers and the Fibonacci shift."""

ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def letters(text):
    """Only A-Z, uppercased."""
    return [c for c in text.upper() if c in ABC]


def ordinal(c):
    """A=1 ... Z=26."""
    return ABC.index(c) + 1


def reverse(c):
    """A=26 ... Z=1."""
    return 27 - ordinal(c)


def reduction(c):
    """Pythagorean: A=1..I=9, J=1.., wraps 1-9."""
    return (ordinal(c) - 1) % 9 + 1


def sumerian(c):
    """English Sumerian: A=6 ... Z=156."""
    return ordinal(c) * 6


SYSTEMS = {
    "English Ordinal": ordinal,
    "Reverse Ordinal": reverse,
    "Pythagorean Reduction": reduction,
    "English Sumerian (x6)": sumerian,
}


def value(text, system):
    """Total value of a word in one system."""
    fn = SYSTEMS[system]
    return sum(fn(c) for c in letters(text))


def all_values(text):
    """Value in every system, as a dict."""
    return {k: value(text, k) for k in SYSTEMS}


def shift(text, seq, decode=False):
    """Move each letter by the next sequence number.

    Spaces and marks pass through and do not
    use up a sequence number. Case is kept.
    """
    out = []
    i = 0
    sign = -1 if decode else 1
    for ch in text:
        up = ch.upper()
        if up not in ABC:
            out.append(ch)
            continue
        step = seq[i] % 26
        new = ABC[(ABC.index(up) + sign * step) % 26]
        out.append(new if ch.isupper() else new.lower())
        i += 1
    return "".join(out)
