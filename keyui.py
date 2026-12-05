"""The easy key picker for section I."""
import streamlit as st

from fib import sequence, parse_seeds

NAMES = {
    1: "Classic Fibonacci",
    2: "Double Fibonacci",
    3: "Triple Fibonacci",
}


def name_for(k):
    return NAMES.get(k, f"{k}× Fibonacci")


def preview(k):
    nums = sequence([0, 1], 2, 7, k)
    return ", ".join(map(str, nums)) + " …"


def pick_key(n):
    """Show the picker. Returns (key, label)."""
    st.markdown(
        "Each letter moves forward in the alphabet "
        "by the next number in the key. "
        "Pick a key below.")
    k = st.select_slider(
        "Which Fibonacci?",
        options=list(range(1, 10)),
        value=1,
        format_func=name_for)
    st.caption(f"{name_for(k)}: {preview(k)}")
    with st.expander("Advanced key (optional)"):
        st.caption("Leave this off to use the "
                   "choice above.")
        custom = st.toggle("Use my own key")
        order = st.number_input(
            "Numbers added each step", 1, 8, 2,
            help="2 = Fibonacci, 3 = Tribonacci")
        seed_txt = st.text_input(
            "Starting numbers", "0, 1",
            help="Separate with commas")
        mult = st.number_input("Multiply by",
                               1, 9, 1)
    if custom:
        seeds = parse_seeds(seed_txt)
        key = sequence(seeds, order, n, mult)
        label = (f"custom: order {order}, "
                 f"start {seeds}, ×{mult}")
    else:
        key = sequence([0, 1], 2, n, k)
        label = name_for(k)
    return key, label
