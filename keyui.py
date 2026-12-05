"""Key picker: two choices, real names."""
import streamlit as st

from fib import sequence

TYPES = {
    2: "Fibonacci",
    3: "Tribonacci",
    4: "Tetranacci",
    5: "Pentanacci",
}

MULTS = {
    1: "Classic",
    2: "Double",
    3: "Triple",
    4: "Quadruple",
    5: "Quintuple",
    6: "Sextuple",
    7: "Septuple",
    8: "Octuple",
    9: "Nonuple",
}


def full_name(m, o):
    if m == 1:
        return TYPES[o]
    return f"{MULTS[m]} {TYPES[o]}"


def pick_key(n):
    """Returns (key, name)."""
    c1, c2 = st.columns(2)
    o = c1.selectbox("Sequence", list(TYPES),
                     format_func=TYPES.get)
    m = c2.selectbox(
        "Fibonacci Multiplier", list(MULTS),
        format_func=lambda k: f"{k}× {MULTS[k]}")
    seeds = [0] * (o - 1) + [1]
    name = full_name(m, o)
    show = sequence(seeds, o, max(n, 9), m)[:9]
    st.markdown(f"**{name}:** "
                + ", ".join(map(str, show)) + " …")
    return sequence(seeds, o, n, m), name
