"""Section IV: pick a style and show the sigil."""
import html
import string

import numpy as np
import streamlit as st

import draw2d as d2
import grid as g
from draw_grid import grid_sigil
import sigil as s3
from shapes import SHAPES

STYLES = ["Number Grid", "Golden Spiral",
          "Mandala", "Sacred Shape"]


@st.cache_data(show_spinner=False)
def grid_png(w, lay, w2):
    return d2.to_png(grid_sigil(w, lay, w2))


@st.cache_data(show_spinner=False)
def spiral_png(w, w2):
    return d2.to_png(d2.spiral(w, w2))


@st.cache_data(show_spinner=False)
def spiral_gif(w, w2):
    return d2.spin_gif(lambda t: d2.spiral(w, w2, t))


@st.cache_data(show_spinner=False)
def mandala_png(w, f, w2):
    return d2.to_png(d2.mandala(w, f, w2))


@st.cache_data(show_spinner=False)
def mandala_gif(w, f, w2):
    return d2.spin_gif(
        lambda t: d2.mandala(w, f, w2, t),
        2 * np.pi / f, 24)


@st.cache_data(show_spinner=False)
def shape_png(w, shape, elev, azim):
    return s3.still_png(w, shape, elev, azim)


@st.cache_data(show_spinner=False)
def shape_gif(w, shape, elev):
    return s3.spin_gif(w, shape, elev)


def show(text, coded):
    """Draw the sigil. Returns (png, gif, name)."""
    kind = st.radio("Style", STYLES, horizontal=True)
    pick = st.radio("Word", ["Original", "Encoded"],
                    horizontal=True)
    w = text if pick == "Original" else coded
    if kind == "Number Grid":
        return _grid(w)
    spin = st.toggle("✶ Rotate", value=True)

    if kind == "Sacred Shape":
        return _shape(w, spin)

    w2 = st.text_input("Compare with another word",
                       "", placeholder="optional")
    if kind == "Golden Spiral":
        png = spiral_png(w, w2)
        gif = spiral_gif(w, w2) if spin else None
        name = "Golden Spiral"
    else:
        f = st.slider("Symmetry (folds)", 3, 12, 6)
        png = mandala_png(w, f, w2)
        gif = mandala_gif(w, f, w2) if spin else None
        name = f"{f}-fold Mandala"
    st.image(gif or png)
    _legend(w, w2)
    return png, gif, name


def _grid(w):
    lay = st.radio("Grid", list(g.LAYOUTS),
                   horizontal=True)
    w2 = st.text_input("Compare with another word",
                       "", placeholder="optional")
    png = grid_png(w, lay, w2)
    st.image(png)
    st.caption("A=1 … I=9, J=1 … R=9, S=1 … Z=8. "
               "Bigger dot = more letters there.")
    if lay == "Pythagorean Chart":
        arr = g.full_arrows(w)
        if arr:
            st.markdown("**Arrows (gold):** " + ", ".join(
                f"{name} ({'-'.join(map(str, n))})"
                for n, name in arr))
        else:
            st.markdown("**Arrows:** none complete")
    miss = g.missing(w)
    if miss:
        st.markdown("**Missing numbers:** "
                    + ", ".join(map(str, miss)))
    if w2.strip():
        both = sorted(set(g.counts(w))
                      & set(g.counts(w2)))
        st.markdown("**Shared numbers:** "
                    + (", ".join(map(str, both))
                       or "none"))
    return png, None, f"Number Grid ({lay})"


def _shape(w, spin):
    shape = st.selectbox("Shape", list(SHAPES))
    e0, a0 = s3.start_view(shape)
    elev = st.slider("Tilt", -90, 90, e0)
    png = shape_png(w, shape, elev, a0)
    gif = shape_gif(w, shape, elev) if spin else None
    st.image(gif or png)
    st.caption("Pink ● first letter · "
               "cyan ■ last letter")
    return png, gif, shape


def _legend(w, w2):
    if not w2.strip():
        st.caption("Each letter has its own point. "
                   "The word is traced and closed.")
        return
    both = d2.shared(w, w2)
    a, b = html.escape(w), html.escape(w2)
    abc = string.ascii_uppercase
    st.markdown(
        f"<span style='color:#5ff7ff'>■ {a}</span>"
        f" &nbsp; <span style='color:#ff5fd2'>"
        f"■ {b}</span>",
        unsafe_allow_html=True)
    if both:
        st.caption("Shared letters (white): "
                   + ", ".join(abc[i] for i in both))
    else:
        st.caption("No shared letters.")
