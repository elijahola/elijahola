#!/usr/bin/env python3
# Profile art for github.com/elijahola.
#
# Follows vhyral.com/elijah: a dark photographic hero using his own night drone
# footage, editorial serif display type, monochrome content cards, hairline
# rules, small pill tags. Colour comes from the photograph, not from a brand hue.
# Regenerate:  python3 assets/build.py
import base64
import os

OUT = os.path.dirname(os.path.abspath(__file__))
HERO_BG = os.path.join(OUT, "hero-bg.jpg")  # frame from NiteOra.m4v, his own footage

SERIF = "ui-serif,Georgia,'Iowan Old Style','Times New Roman',Times,serif"
SANS = "ui-sans-serif,-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(bg="#0a0a0a", fg="#ffffff", mut="#a3a3a3", dim="#6b6b6b",
                 line="#2a2a2a", pill="#171717", track="#242424", bar="#fafafa"),
    "light": dict(bg="#ffffff", fg="#0a0a0a", mut="#525252", dim="#8a8a8a",
                  line="#e5e5e5", pill="#f5f5f5", track="#ebebeb", bar="#0a0a0a"),
}

HEADLINE = ["I've shipped to 300M users", "and I still answer the door."]
CHIPS = ["Ex-Microsoft PM II", "AI product", "forward-deployed", "LLM evals"]

EXAM = [("budget extraction", 2, 8, 6, 8),
        ("golden cases", 1, 5, 4, 5),
        ("documents read", 12, 41, 48, 48)]

NUMBERS = [("300M+", "accounts on the sign-in path"),
           ("$10M", "COGS saved on an $80M spend"),
           ("25", "PRs merged in five months"),
           ("356K", "lines in Vhyral")]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def hero():
    W, H = 1200, 340
    b64 = base64.b64encode(open(HERO_BG, "rb").read()).decode()
    s = []
    s.append('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"'
             ' width="%d" height="%d" viewBox="0 0 %d %d" role="img"'
             ' aria-label="Elijah Olasunkanmi, Greater Chicago Area. %s'
             ' Ex-Microsoft PM II, AI product, forward-deployed, LLM evals.'
             ' Background is his own night drone footage of the Chicago River.">'
             % (W, H, W, H, esc(" ".join(HEADLINE))))
    s.append('<defs>')
    s.append('<linearGradient id="scrim" x1="0" y1="0" x2="1" y2="0">'
             '<stop offset="0" stop-color="#000000" stop-opacity="0.80"/>'
             '<stop offset="0.55" stop-color="#000000" stop-opacity="0.56"/>'
             '<stop offset="1" stop-color="#000000" stop-opacity="0.26"/></linearGradient>')
    s.append('<linearGradient id="vign" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#000000" stop-opacity="0.42"/>'
             '<stop offset="0.5" stop-color="#000000" stop-opacity="0.08"/>'
             '<stop offset="1" stop-color="#000000" stop-opacity="0.48"/></linearGradient>')
    s.append('<clipPath id="hc"><rect width="%d" height="%d" rx="18"/></clipPath>' % (W, H))
    s.append('</defs>')
    s.append('<g clip-path="url(#hc)">')
    s.append('<image x="0" y="0" width="%d" height="%d" preserveAspectRatio="xMidYMid slice"'
             ' xlink:href="data:image/jpeg;base64,%s"/>' % (W, H, b64))
    s.append('<rect width="%d" height="%d" fill="url(#scrim)"/>' % (W, H))
    s.append('<rect width="%d" height="%d" fill="url(#vign)"/>' % (W, H))

    x = 64
    label = "Greater Chicago Area"
    tw = round(28 + len(label) * 12 * 0.56)
    s.append('<rect x="%d" y="48" width="%d" height="27" rx="13.5" fill="#000000"'
             ' fill-opacity="0.55" stroke="#ffffff" stroke-opacity="0.28"/>' % (x, tw))
    s.append('<text x="%d" y="66" font-family="%s" font-size="12" text-anchor="middle"'
             ' fill="#e8e8e8">%s</text>' % (x + tw / 2, SANS, label))

    y = 158
    for line in HEADLINE:
        s.append('<text x="%d" y="%d" font-family="%s" font-size="48" font-weight="700"'
                 ' letter-spacing="-0.6" fill="#ffffff">%s</text>' % (x, y, SERIF, esc(line)))
        y += 56

    cx = x
    for ch in CHIPS:
        w = round(28 + len(ch) * 12.5 * 0.56)
        s.append('<rect x="%d" y="236" width="%d" height="28" rx="14" fill="#000000"'
                 ' fill-opacity="0.5" stroke="#ffffff" stroke-opacity="0.22"/>' % (cx, w))
        s.append('<text x="%d" y="254.5" font-family="%s" font-size="12.5" text-anchor="middle"'
                 ' fill="#dddddd">%s</text>' % (cx + w / 2, SANS, esc(ch)))
        cx += w + 9

    s.append('</g>')
    s.append('<rect x="0.5" y="0.5" width="%d" height="%d" rx="18" fill="none" stroke="#ffffff"'
             ' stroke-opacity="0.12"/>' % (W - 1, H - 1))
    s.append('</svg>')
    return "\n".join(s)


def proof(t):
    c = THEMES[t]
    W, H = 1200, 300
    split = 660
    alt = ("Release exam: budget extraction 2 of 8 to 6 of 8, golden cases 1 of 5 to 4 of 5,"
           " documents read 12 of 41 to 48 of 48, logged as still not passed. "
           + "; ".join("%s %s" % (n, l) for n, l in NUMBERS))
    s = []
    s.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"'
             ' role="img" aria-label="%s.">' % (W, H, W, H, esc(alt)))
    s.append('<clipPath id="pc"><rect width="%d" height="%d" rx="18"/></clipPath>' % (W, H))
    s.append('<g clip-path="url(#pc)">')
    s.append('<rect width="%d" height="%d" fill="%s"/>' % (W, H, c["bg"]))
    s.append('<rect x="%d" y="40" width="1" height="%d" fill="%s"/>' % (split, H - 80, c["line"]))

    x = 56
    s.append('<text x="%d" y="62" font-family="%s" font-size="11.5" font-weight="700"'
             ' letter-spacing="2" fill="%s">RELEASE EXAM</text>' % (x, MONO, c["dim"]))
    s.append('<text x="%d" y="62" font-family="%s" font-size="11" text-anchor="end"'
             ' fill="%s">run twice, same prompt</text>' % (split - 40, MONO, c["dim"]))

    ry = 106
    bw = split - 40 - x
    for name, b, bd, a, ad in EXAM:
        wb, wa = bw * b / bd, bw * a / ad
        s.append('<text x="%d" y="%d" font-family="%s" font-size="13.5" fill="%s">%s</text>'
                 % (x, ry, SANS, c["fg"], esc(name)))
        s.append('<text x="%d" y="%d" font-family="%s" font-size="12.5" text-anchor="end"'
                 ' fill="%s">%d/%d &#8594; <tspan fill="%s" font-weight="700">%d/%d</tspan></text>'
                 % (x + bw, ry, MONO, c["dim"], b, bd, c["fg"], a, ad))
        s.append('<rect x="%d" y="%d" width="%d" height="6" rx="3" fill="%s"/>'
                 % (x, ry + 10, bw, c["track"]))
        # Where the lane started, then the gain, so the jump reads from the bar alone.
        s.append('<rect x="%d" y="%d" width="%.1f" height="6" rx="3" fill="%s" opacity="0.32"/>'
                 % (x, ry + 10, wb, c["bar"]))
        s.append('<rect x="%.1f" y="%d" width="%.1f" height="6" rx="3" fill="%s"/>'
                 % (x + wb, ry + 10, wa - wb, c["bar"]))
        s.append('<rect x="%.1f" y="%d" width="2" height="14" fill="%s"/>'
                 % (x + wb - 1, ry + 6, c["bg"]))
        ry += 52

    s.append('<text x="%d" y="%d" font-family="%s" font-size="11.5" fill="%s">'
             'logged: release exam still not passed</text>' % (x, H - 42, MONO, c["mut"]))

    nx = split + 56
    for i, (num, lab) in enumerate(NUMBERS):
        col, row = i % 2, i // 2
        tx, ty = nx + col * 232, 104 + row * 100
        s.append('<text x="%d" y="%d" font-family="%s" font-size="40" font-weight="700"'
                 ' letter-spacing="-1" fill="%s">%s</text>' % (tx, ty, SERIF, c["fg"], esc(num)))
        s.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s">%s</text>'
                 % (tx, ty + 24, SANS, c["mut"], esc(lab)))

    s.append('</g>')
    s.append('<rect x="0.5" y="0.5" width="%d" height="%d" rx="18" fill="none" stroke="%s"/>'
             % (W - 1, H - 1, c["line"]))
    s.append('</svg>')
    return "\n".join(s)


if __name__ == "__main__":
    open(os.path.join(OUT, "hero.svg"), "w").write(hero())
    for theme in THEMES:
        open(os.path.join(OUT, "proof-%s.svg" % theme), "w").write(proof(theme))
    for old in ("banner-dark.svg", "banner-light.svg", "receipts-dark.svg",
                "receipts-light.svg", "hero-dark.svg", "hero-light.svg"):
        p = os.path.join(OUT, old)
        if os.path.exists(p):
            os.remove(p)
    print("wrote:", ", ".join(sorted(f for f in os.listdir(OUT) if f.endswith(".svg"))))
