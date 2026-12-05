"""Grimoire look: obsidian page, gold ink, neon."""
import html

import streamlit as st

FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Cinzel:wght@500;700&"
    "family=IM+Fell+English:ital@0;1&display=swap"
)

# Soft grain, like old vellum, drawn by the browser.
GRAIN = (
    "url(\"data:image/svg+xml;utf8,"
    "<svg xmlns='http://www.w3.org/2000/svg' "
    "width='200' height='200'>"
    "<filter id='n'><feTurbulence "
    "baseFrequency='0.9' numOctaves='2'/></filter>"
    "<rect width='100%' height='100%' "
    "filter='url(%23n)' opacity='0.07'/></svg>\")"
)

CSS = """
<style>
@import url('FONTS');
.stApp {
  background-color: #0b0a10;
  background-image: GRAIN,
    radial-gradient(circle at 50% 0%,
      #2a1f3d 0%, transparent 60%),
    radial-gradient(circle at 50% 100%,
      #10262b 0%, transparent 55%);
}
html, body, .stApp, p, label, li {
  font-family: 'IM Fell English', serif;
  color: #e8dcc0;
}
h1, h2, h3 {
  font-family: 'Cinzel', serif !important;
  color: #d4af37 !important;
  letter-spacing: 0.08em;
  text-shadow: 0 0 12px rgba(212,175,55,0.45);
}
.rune {
  font-family: 'Cinzel', serif;
  font-size: 1.9rem;
  text-align: center;
  color: #5ff7ff;
  text-shadow: 0 0 8px #5ff7ff,
    0 0 22px rgba(95,247,255,0.6);
  margin: 0.6rem 0 1rem;
}
.rune .from { color: #e8dcc0;
  text-shadow: none; }
.folio {
  border: 1px solid rgba(212,175,55,0.35);
  border-radius: 6px;
  padding: 0.6rem 0.9rem;
  margin: 0.4rem 0;
  background: rgba(20,16,30,0.6);
  box-shadow: 0 0 18px rgba(95,247,255,0.08)
    inset;
}
.hit { color: #ff5fd2;
  text-shadow: 0 0 10px #ff5fd2; }
.divider { text-align: center;
  color: #d4af37; opacity: 0.6;
  letter-spacing: 0.6em; margin: 1rem 0; }
</style>
"""


def apply():
    css = CSS.replace("FONTS", FONTS)
    css = css.replace("GRAIN", GRAIN)
    st.markdown(css, unsafe_allow_html=True)


def rune(src, coded):
    a = html.escape(src)
    b = html.escape(coded)
    st.markdown(
        f"<div class='rune'><span class='from'>"
        f"{a}</span> ⟶ {b}</div>",
        unsafe_allow_html=True)


def folio(text):
    st.markdown(f"<div class='folio'>{text}</div>",
                unsafe_allow_html=True)


def divider():
    st.markdown("<div class='divider'>✶ ✶ ✶</div>",
                unsafe_allow_html=True)
