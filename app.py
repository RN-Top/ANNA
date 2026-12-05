"""Sacred Cipher - one reading from a name."""
import html
import re

import streamlit as st

import style
from cipher import letters
from numerology import reading
from chart import sigil_png
from meanings import NUMBER, ARROW, LESSON
from report import make_report
import oracle

st.set_page_config(page_title="Sacred Cipher",
                   page_icon="✶")
style.apply()


@st.cache_data(show_spinner=False)
def cached_png(name):
    return sigil_png(name)


st.title("✶ Sacred Cipher")
name = st.text_input("Your full name", "",
                     placeholder="Type a name")

if not letters(name):
    st.caption("A reading from the letters of a "
               "name, by Pythagorean numerology.")
    st.stop()

r = reading(name)
st.markdown("<div class='rune'>✶ "
            + html.escape(name) + " ✶</div>",
            unsafe_allow_html=True)
st.image(cached_png(name))

style.divider()
st.header("The Core")
for label, s in r["core"].items():
    title, words = NUMBER[s[-1]]
    path = " → ".join(map(str, s))
    style.folio(f"<b>{label} · {s[-1]}</b> "
                f"&nbsp;{title}<br>"
                f"<small>{words} &nbsp;({path})</small>")

style.divider()
st.header("The Chart")
for n in r["strongest"]:
    title, words = NUMBER[n]
    style.folio(f"<b>Strongest · {n}</b> &nbsp;"
                f"{title} — {r['counts'][n]} letters"
                f"<br><small>{words}</small>")
for nums, nm in r["arrows"]:
    line = "-".join(map(str, nums))
    style.folio(f"<b>Arrow of {nm}</b> ({line})"
                f"<br><small>{ARROW[nm]}</small>")
if r["missing"]:
    lessons = "<br>".join(
        f"{n} · {LESSON[n]}" for n in r["missing"])
    style.folio(f"<b>Lessons</b> (missing numbers)"
                f"<br><small>{lessons}</small>")

style.divider()
st.header("The Reading")
voice = st.session_state.get("voice", {})
key = oracle.find_key()
if not key:
    st.caption("Add your Claude API key in Streamlit "
               "secrets to unlock the written reading.")
elif st.button("✶ Reveal the reading"):
    try:
        with st.spinner("The grimoire is writing…"):
            voice[name] = oracle.write_reading(
                name, oracle.facts(name, r), key)
        st.session_state["voice"] = voice
    except Exception as e:
        st.error(f"The reading failed: {e}")
text = voice.get(name, "")
if text:
    paras = html.escape(text).split("\n\n")
    style.folio("<br><br>".join(paras))

style.divider()
slug = re.sub(r"[^A-Za-z0-9]+", "-", name)
slug = slug.strip("-") or "reading"
c1, c2 = st.columns(2)
c1.download_button("✶ Save sigil", cached_png(name),
                   f"{slug}-sigil.png", "image/png")
c2.download_button("✶ Save reading",
                   make_report(name, r, text),
                   f"{slug}-reading.txt", "text/plain")
st.caption("Traditional Pythagorean numerology: "
           "a symbolic reading, not a prediction.")
