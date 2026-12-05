"""Sacred Geometry Cipher - English grimoire."""
import re

import streamlit as st

import style
from fib import sequence, parse_seeds
from cipher import letters, all_values, shift
from numer import digital_root, phi_check
from shapes import SHAPES
from sigil import draw, spin_gif, still_png
from sigil import start_view
from report import make_report

st.set_page_config(page_title="Sacred Cipher",
                   page_icon="✶")
style.apply()


@st.cache_data(show_spinner=False)
def cached_gif(word, shape, elev):
    return spin_gif(word, shape, elev)


@st.cache_data(show_spinner=False)
def cached_png(word, shape, elev, azim):
    return still_png(word, shape, elev, azim)


st.title("✶ Sacred Cipher")
st.caption("A grimoire of number and form · English")

text = st.text_input("Inscribe a word or name",
                     "Wisdom")

st.header("I · The Key")
c1, c2, c3 = st.columns(3)
order = c1.number_input("Order", 1, 8, 2)
mult = c2.number_input("Multiplier", 1, 9, 1)
seed_txt = c3.text_input("Seeds", "1, 1")
decode = st.checkbox("Decode (shift backward)")

n = max(1, len(letters(text)))
seeds = parse_seeds(seed_txt)
seq = sequence(seeds, order, n, mult)
style.folio("Key · " + " · ".join(map(str, seq)))
coded = shift(text, seq, decode)
style.rune(text, coded)

style.divider()
st.header("II · Numbers & Roots")
a = all_values(text)
b = all_values(coded)
rows = []
for k in a:
    ra = digital_root(a[k])
    rb = digital_root(b[k])
    rows.append({
        "System": k,
        "Original": a[k],
        "Root": " → ".join(map(str, ra)),
        "Encoded": b[k],
        "Root ": " → ".join(map(str, rb)),
        "Same root": "✦" if ra[-1] == rb[-1] else "",
    })
st.dataframe(rows, hide_index=True)
st.caption("Any two numbers share a root about "
           "1 time in 9 (11%) by chance alone.")

style.divider()
st.header("III · The Golden Measure")
st.caption("Marks when original ÷ encoded is "
           "within 1% of φ (1.618).")
for k in a:
    r, hit = phi_check(a[k], b[k])
    if r is None:
        continue
    mark = " <span class='hit'>✦ near φ</span>"
    style.folio(f"{k} · ratio {r:.4f}"
                + (mark if hit else ""))

style.divider()
st.header("IV · The Sigil")
shape = st.selectbox("Template", list(SHAPES))
word = st.radio("Trace", ["Original", "Encoded"],
                horizontal=True)
src = text if word == "Original" else coded
e0, a0 = start_view(shape)
elev = st.slider("Tilt", -90, 90, e0)
spin = st.toggle("✶ Animate (rotating sigil)",
                 value=True)
azim = a0
if spin:
    with st.spinner("Kindling the sigil…"):
        gif = cached_gif(src, shape, elev)
    st.image(gif)
else:
    azim = st.slider("Turn", -180, 360, a0)
    st.pyplot(draw(src, shape, elev, azim))
st.caption("Rule: letter number (A=1…Z=26) mod "
           "number of points picks the point. "
           "Rose ● start, cyan ■ end.")

style.divider()
st.header("V · Keep")
slug = re.sub(r"[^A-Za-z0-9]+", "-", src)
slug = slug.strip("-") or "sigil"
png = cached_png(src, shape, elev, azim)
st.download_button("✶ Save sigil as photo (PNG)",
                   png, f"{slug}-sigil.png",
                   "image/png")
if spin:
    st.download_button("✶ Save rotating sigil (GIF)",
                       gif, f"{slug}-sigil.gif",
                       "image/gif")
settings = (f"order {order}, multiplier {mult}, "
            f"seeds {seeds}"
            + (", decode" if decode else ""))
txt = make_report(text, coded, seq, settings,
                  a, b, shape, word)
st.download_button("✶ Save reading as text",
                   txt, f"{slug}-reading.txt",
                   "text/plain")
