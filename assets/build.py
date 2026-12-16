#!/usr/bin/env python3
"""Profile art for github.com/elijahola, light and dark from one palette.

Brand is taken from the Vhyral logo mark: a white chevron on #0081f2.
Amber is reserved for the honest-status line, green for a passing lane.
Regenerate:  python3 assets/build.py
"""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "ui-sans-serif,-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(
        bg="#071a33", bg2="#0b2546", panel="#0d2a4f", line="#1b3f6e",
        fg="#f2f7ff", mut="#8aa6c8", dim="#5b799b",
        brand="#3da5ff", brand2="#0081f2", glow="#0081f2",
        amber="#fbbf24", green="#34d399", track="#17365f", chip="#0f2f58",
        grid_op="0.5", mark_op="0.10", glow_op="0.34",
    ),
    "light": dict(
        bg="#ffffff", bg2="#f2f7fd", panel="#f6fafe", line="#d8e6f5",
        fg="#071a33", mut="#4a6882", dim="#7f98b5",
        brand="#0070d6", brand2="#0081f2", glow="#8ec8ff",
        amber="#b45309", green="#047857", track="#dfeaf7", chip="#eaf3fd",
        grid_op="0.7", mark_op="0.07", glow_op="0.50",
    ),
}

# The two lanes of the eval harness, before and after the run-twice rule.
EXAM = [
    ("budget extraction", 2, 8, 6, 8),
    ("golden cases", 1, 5, 4, 5),
    ("documents read", 12, 41, 48, 48),
]

TILES = [
    ("300M+", "accounts in the sign-in migration", "Microsoft"),
    ("7+", "surfaces on API contracts I owned", "Microsoft"),
    ("$8M", "of fraud found in an $80M spend", "Microsoft"),
    ("25", "PRs merged in five months", "Pulse Security AI"),
    ("356K", "lines of TypeScript and Python", "Vhyral"),
    ("51", "venues onboarded in four cities", "VenueBox"),
]

CHEVRON = '<path d="M12 14L24 34L36 14" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def banner(t):
    c = THEMES[t]
    W, H = 1200, 320
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"'
         f' role="img" aria-label="Elijah Olasunkanmi, AI Product Manager in Chicago. I ship specs'
         f' and I ship code. Beside it, a release exam readout: budget extraction 2 of 8 to 6 of 8,'
         f' golden cases 1 of 5 to 4 of 5, documents read 12 of 41 to 48 of 48, with a logged note'
         f' that the release exam still had not passed.">']
    s.append(f'''<defs>
 <linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{c['bg']}"/><stop offset="1" stop-color="{c['bg2']}"/>
 </linearGradient>
 <radialGradient id="glow" cx="0.78" cy="0.12" r="0.75">
  <stop offset="0" stop-color="{c['glow']}" stop-opacity="{c['glow_op']}"/>
  <stop offset="1" stop-color="{c['glow']}" stop-opacity="0"/>
 </radialGradient>
 <linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{c['brand2']}"/><stop offset="1" stop-color="{c['brand2']}" stop-opacity="0"/>
 </linearGradient>
 <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
  <path d="M32 0H0V32" fill="none" stroke="{c['line']}" stroke-width="1" stroke-opacity="{c['grid_op']}"/>
 </pattern>
 <clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>''')
    s.append('<g clip-path="url(#card)">')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#bgg)"/>')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#grid)"/>')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')

    # Oversized chevron bled off the left edge as a watermark.
    s.append(f'<g opacity="{c["mark_op"]}" transform="translate(-60,20) scale(6.2)">'
             + CHEVRON.format(stroke=c["brand2"], w=4) + '</g>')

    x = 60
    s.append(f'<g font-family="{FONT}">')
    # Logo chip: the 48-unit mark scaled to fill a 34px rounded square.
    s.append(f'<rect x="{x}" y="52" width="34" height="34" rx="9" fill="{c["brand2"]}"/>')
    s.append(f'<g transform="translate({x},52) scale(0.7083)">'
             + CHEVRON.format(stroke="#ffffff", w=5) + '</g>')
    s.append(f'<text x="{x + 48}" y="75" font-size="13" font-weight="700" letter-spacing="2.6"'
             f' fill="{c["brand"]}">AI PRODUCT MANAGER &#183; CHICAGO</text>')
    s.append(f'<text x="{x}" y="150" font-size="52" font-weight="800" letter-spacing="-1.2"'
             f' fill="{c["fg"]}">Elijah Olasunkanmi</text>')
    s.append(f'<rect x="{x}" y="170" width="300" height="3" rx="1.5" fill="url(#rule)"/>')
    s.append(f'<text x="{x}" y="208" font-size="21" fill="{c["mut"]}">I ship specs and I ship code.</text>')
    cx = x
    for ch in ("forward-deployed", "LLM evals", "0 to 1"):
        w = round(13 + len(ch) * 7.6)
        s.append(f'<rect x="{cx}" y="230" width="{w}" height="30" rx="15" fill="{c["chip"]}" stroke="{c["line"]}"/>')
        s.append(f'<text x="{cx + w // 2}" y="250" font-size="13" font-weight="600" text-anchor="middle"'
                 f' fill="{c["brand"]}">{esc(ch)}</text>')
        cx += w + 10
    s.append('</g>')

    px, py, pw, ph = 714, 46, 440, 228
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{c["panel"]}" stroke="{c["line"]}"/>')
    s.append(f'<g font-family="{MONO}">')
    s.append(f'<circle cx="{px + 22}" cy="{py + 26}" r="4.5" fill="{c["green"]}"/>')
    s.append(f'<text x="{px + 38}" y="{py + 31}" font-size="12" font-weight="700" letter-spacing="1.8"'
             f' fill="{c["mut"]}">RELEASE EXAM</text>')
    s.append(f'<text x="{px + pw - 22}" y="{py + 31}" font-size="11" text-anchor="end"'
             f' fill="{c["dim"]}">run twice, same prompt</text>')
    ry = py + 62
    bw = pw - 44
    for name, b, bd, a, ad in EXAM:
        s.append(f'<text x="{px + 22}" y="{ry}" font-size="12.5" fill="{c["fg"]}">{esc(name)}</text>')
        s.append(f'<text x="{px + pw - 22}" y="{ry}" font-size="12.5" text-anchor="end" fill="{c["dim"]}">'
                 f'{b}/{bd} <tspan fill="{c["mut"]}">&#8594;</tspan> '
                 f'<tspan fill="{c["green"]}" font-weight="700">{a}/{ad}</tspan></text>')
        # Base is where the lane started; the bright segment is the gain, so the
        # jump is legible from the bar alone and not only from the numbers.
        w_before, w_after = bw * b / bd, bw * a / ad
        s.append(f'<rect x="{px + 22}" y="{ry + 9}" width="{bw}" height="7" rx="3.5" fill="{c["track"]}"/>')
        s.append(f'<rect x="{px + 22}" y="{ry + 9}" width="{w_before:.1f}" height="7" rx="3.5"'
                 f' fill="{c["brand2"]}" opacity="0.34"/>')
        s.append(f'<rect x="{px + 22 + w_before:.1f}" y="{ry + 9}" width="{w_after - w_before:.1f}"'
                 f' height="7" rx="3.5" fill="{c["brand2"]}"/>')
        s.append(f'<rect x="{px + 21 + w_before:.1f}" y="{ry + 5}" width="2" height="15" rx="1"'
                 f' fill="{c["panel"]}"/>')
        ry += 50
    s.append(f'<text x="{px + 22}" y="{py + ph - 16}" font-size="11.5" fill="{c["amber"]}">'
             f'&#9679; logged: release exam still not passed</text>')
    s.append('</g></g>')
    s.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{c["line"]}"/>')
    s.append('</svg>')
    return "\n".join(s)


def receipts(t):
    c = THEMES[t]
    W, H = 1200, 300
    cols, nrows, pad = 3, 2, 26
    cw = (W - pad * 2) / cols
    chh = (H - pad * 2) / nrows
    alt = "; ".join(f"{n} {l} at {w}" for n, l, w in TILES)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"'
         f' role="img" aria-label="Six numbers from shipped work: {esc(alt)}.">']
    s.append(f'''<defs>
 <linearGradient id="rbg" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{c['bg']}"/><stop offset="1" stop-color="{c['bg2']}"/>
 </linearGradient>
 <clipPath id="rcard"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>''')
    s.append('<g clip-path="url(#rcard)">')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#rbg)"/>')
    s.append(f'<g font-family="{FONT}">')
    for i, (num, label, where) in enumerate(TILES):
        col, row = i % cols, i // cols
        tx, ty = pad + col * cw, pad + row * chh
        if col:
            s.append(f'<rect x="{tx - 1:.0f}" y="{ty + 10:.0f}" width="1" height="{chh - 26:.0f}" fill="{c["line"]}"/>')
        if row:
            s.append(f'<rect x="{pad}" y="{ty - 1:.0f}" width="{W - pad * 2}" height="1" fill="{c["line"]}"/>')
        s.append(f'<text x="{tx + 24:.0f}" y="{ty + 56:.0f}" font-size="44" font-weight="800"'
                 f' letter-spacing="-1.5" fill="{c["brand"]}">{esc(num)}</text>')
        s.append(f'<text x="{tx + 24:.0f}" y="{ty + 82:.0f}" font-size="13.5" fill="{c["fg"]}">{esc(label)}</text>')
        s.append(f'<text x="{tx + 24:.0f}" y="{ty + 103:.0f}" font-size="11" font-weight="700"'
                 f' letter-spacing="1.3" fill="{c["dim"]}">{esc(where.upper())}</text>')
    s.append('</g></g>')
    s.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{c["line"]}"/>')
    s.append('</svg>')
    return "\n".join(s)


if __name__ == "__main__":
    for theme in THEMES:
        open(os.path.join(OUT, f"banner-{theme}.svg"), "w").write(banner(theme))
        open(os.path.join(OUT, f"receipts-{theme}.svg"), "w").write(receipts(theme))
    print("wrote:", ", ".join(sorted(f for f in os.listdir(OUT) if f.endswith(".svg"))))
