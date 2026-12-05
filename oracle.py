"""The written reading, by Claude (API).

The key lives in Streamlit secrets, never
in the code. Any secret name works as long
as the value starts with "sk-ant".
"""
import streamlit as st

from meanings import NUMBER, ARROW, LESSON

MODEL = "claude-sonnet-5-5"

SYSTEM = (
    "You are the voice of an old grimoire. "
    "Write a numerology reading for a name, "
    "using ONLY the facts given. Tone: dark, "
    "poetic, warm, direct, like candlelight on "
    "vellum. About 300 words, 5 short "
    "paragraphs, no headings, no lists. Speak "
    "to the reader as 'you'. Tie the numbers "
    "together into one portrait. No predictions "
    "about health, money, death or love life. "
    "End with one line of counsel."
)


def find_key():
    """Find the API key in Streamlit secrets."""
    try:
        names = ["ANTHROPIC_API_KEY", "anthropic_key",
                 "CLAUDE_API_KEY", "api_key"]
        for k in names:
            if k in st.secrets:
                return str(st.secrets[k])
        for k in st.secrets:
            v = str(st.secrets[k])
            if v.startswith("sk-ant"):
                return v
    except Exception:
        return None
    return None


def facts(name, r):
    """The reading's facts as plain lines."""
    out = [f"Name: {name}"]
    for label, s in r["core"].items():
        t, w = NUMBER[s[-1]]
        out.append(f"{label} {s[-1]} ({t}: {w})")
    for n in r["strongest"]:
        t, w = NUMBER[n]
        out.append(f"Strongest number {n} "
                   f"({r['counts'][n]} letters, {t})")
    for nums, nm in r["arrows"]:
        out.append(f"Complete arrow of {nm}: "
                   f"{ARROW[nm]}")
    for n in r["missing"]:
        out.append(f"Missing {n}, lesson: "
                   f"{LESSON[n]}")
    return "\n".join(out)


def trim(text):
    """If cut short, end at the last full sentence."""
    end = max(text.rfind(c) for c in ".!?")
    return text[:end + 1] if end > 0 else text


# Bump VERSION to clear old saved readings.
VERSION = 2


@st.cache_data(show_spinner=False)
def write_reading(name, fact_text, key, v=VERSION):
    """Ask Claude. Cached, so one name = one call."""
    import anthropic
    client = anthropic.Anthropic(api_key=key)
    msg = client.messages.create(
        model=MODEL,
        max_tokens=4000,
        system=SYSTEM,
        messages=[{"role": "user",
                   "content": fact_text}],
    )
    text = "".join(b.text for b in msg.content
                   if b.type == "text").strip()
    if msg.stop_reason == "max_tokens":
        text = trim(text)
    return text
