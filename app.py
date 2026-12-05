"""Sacred Geometry Cipher - English grimoire."""
import re

import streamlit as st

import style
from keyui import pick_key
from cipher import letters, all_values, shift
from numer import digital_root, phi_check
import sigil_ui
from report import make_report

st.set_page_config(page_title="Sacred Cipher",
                   page_icon="✶")
style.apply()


st.title("✶ Sacred Cipher")
st.caption("A grimoire of number and form · English")

text = st.text_input("Inscribe a word or name",
                     "Wisdom")
n = max(1, len(letters(text)))

st.header("I · The Key")
key, key_label = pick_key(n)
decode = st.checkbox("Decode")
seq = key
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
png, gif, sig_name = sigil_ui.show(text, coded)

style.divider()
st.header("V · Keep")
slug = re.sub(r"[^A-Za-z0-9]+", "-", text)
slug = slug.strip("-") or "sigil"
st.download_button("✶ Save sigil as photo (PNG)",
                   png, f"{slug}-sigil.png",
                   "image/png")
if gif:
    st.download_button("✶ Save rotating sigil (GIF)",
                       gif, f"{slug}-sigil.gif",
                       "image/gif")
settings = key_label + (", decode" if decode
                        else "")
txt = make_report(text, coded, seq, settings,
                  a, b, sig_name, "Sigil")
st.download_button("✶ Save reading as text",
                   txt, f"{slug}-reading.txt",
                   "text/plain")
