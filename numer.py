"""Digital roots and honest match checks."""

PHI = (1 + 5 ** 0.5) / 2


def digital_root(n):
    """Sum digits until one digit is left.

    Returns the steps, e.g. 1984 -> [1984, 22, 4].
    """
    n = abs(int(n))
    steps = [n]
    while n > 9:
        n = sum(int(d) for d in str(n))
        steps.append(n)
    return steps


def root(n):
    """Just the final root."""
    return digital_root(n)[-1]


def phi_check(a, b, tol=0.01):
    """Is a/b or b/a within tol (1%) of phi?

    Returns (ratio, True/False).
    """
    if a == 0 or b == 0:
        return None, False
    r = max(a, b) / min(a, b)
    return r, abs(r - PHI) / PHI <= tol


def chance_root():
    """Odds two random numbers share a root."""
    return 1 / 9
