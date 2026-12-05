"""Plain-text record of one reading, to download."""
from datetime import date

from numer import digital_root, phi_check


def make_report(text, coded, seq, settings,
                a, b, shape, word):
    """Return the reading as one text string."""
    out = [
        "✶ SACRED CIPHER · English",
        f"Date: {date.today().isoformat()}",
        "",
        f"Word:    {text}",
        f"Encoded: {coded}",
        f"Key settings: {settings}",
        "Key: " + ", ".join(map(str, seq)),
        "",
        "NUMBERS & ROOTS",
    ]
    for k in a:
        ra = " > ".join(map(str, digital_root(a[k])))
        rb = " > ".join(map(str, digital_root(b[k])))
        out.append(f"{k}")
        out.append(f"  original {a[k]}  root {ra}")
        out.append(f"  encoded  {b[k]}  root {rb}")
    out.append("(Shared roots happen 1 in 9 "
               "by chance.)")
    out += ["", "GOLDEN MEASURE (within 1% of phi)"]
    for k in a:
        r, hit = phi_check(a[k], b[k])
        if r is None:
            continue
        flag = "  * near phi" if hit else ""
        out.append(f"{k}: {r:.4f}{flag}")
    out += ["", f"Sigil: {word} word on {shape}",
            "Rule: A=1..Z=26, mod number of points."]
    return "\n".join(out) + "\n"
