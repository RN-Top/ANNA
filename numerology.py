"""The reading's numbers (Pythagorean system).

A=1 ... I=9, J=1 ... R=9, S=1 ... Z=8.
Y counts as a consonant here.
"""
from cipher import letters, reduction
from grid import counts, full_arrows, missing

VOWELS = set("AEIOU")
MASTERS = {11, 22, 33}


def reduce_steps(n):
    """Add digits until 1-9 or a master number.

    Returns every step, e.g. 83 -> [83, 11].
    """
    steps = [n]
    while n > 9 and n not in MASTERS:
        n = sum(int(d) for d in str(n))
        steps.append(n)
    return steps


def total(chars):
    return sum(reduction(c) for c in chars)


def core(name):
    """Expression, Soul Urge, Personality."""
    ls = letters(name)
    vow = [c for c in ls if c in VOWELS]
    con = [c for c in ls if c not in VOWELS]
    out = {
        "Expression": reduce_steps(total(ls)),
        "Soul Urge": reduce_steps(total(vow)),
        "Personality": reduce_steps(total(con)),
    }
    # A word with no vowels (or consonants)
    # has nothing to read there, so skip it.
    return {k: v for k, v in out.items() if v[-1]}


def strongest(name):
    """Number(s) with the most letters."""
    cnt = counts(name)
    if not cnt:
        return []
    top = max(cnt.values())
    return sorted(n for n, v in cnt.items()
                  if v == top)


def reading(name):
    """Everything the page needs, in one dict."""
    return {
        "core": core(name),
        "counts": counts(name),
        "arrows": full_arrows(name),
        "missing": missing(name),
        "strongest": strongest(name),
    }
