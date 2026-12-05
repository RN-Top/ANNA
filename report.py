"""The reading as plain text, to save."""
from datetime import date

from meanings import NUMBER, ARROW, LESSON


def steps(s):
    return " > ".join(map(str, s))


def make_report(name, r, voice=""):
    out = [
        "✶ SACRED CIPHER · A READING",
        f"Name: {name}",
        f"Date: {date.today().isoformat()}",
        "",
        "CORE NUMBERS",
    ]
    for label, s in r["core"].items():
        title, words = NUMBER[s[-1]]
        out.append(f"{label}: {steps(s)}  "
                   f"{title} - {words}")
    out += ["", "STRONGEST NUMBER"]
    for n in r["strongest"]:
        title, words = NUMBER[n]
        out.append(f"{n} ({r['counts'][n]} letters) "
                   f"{title} - {words}")
    out += ["", "ARROWS (complete lines)"]
    for nums, nm in r["arrows"] or [((), "")]:
        if not nm:
            out.append("none")
            continue
        out.append(f"{nm} ({'-'.join(map(str, nums))})"
                   f" - {ARROW[nm]}")
    out += ["", "LESSONS (missing numbers)"]
    for n in r["missing"] or [0]:
        out.append("none" if not n
                   else f"{n}: {LESSON[n]}")
    if voice:
        out += ["", "THE READING", voice]
    out += ["", "Traditional Pythagorean numerology:",
            "a symbolic reading, not a prediction."]
    return "\n".join(out) + "\n"
