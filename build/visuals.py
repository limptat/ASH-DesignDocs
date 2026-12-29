"""Every picture, table and example of these docs that isn't plain text.

source/guidelines.md holds the words. Where it says {{name}}, build_docs.py puts VISUALS["name"] from here.
"""
import html, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
esc = html.escape

# ── The facts these docs are built from ────────────────────────────────────
# One line for each solution, in order of depth: key, name, depth, its line, natural logo height, its Design Docs
PLATFORMS = [
    ("arah", "ARAH", "On the road", "Live road intelligence, from departure to arrival", 38, "https://limptat.github.io/Arah-DesignDocs/", "land"),
    ("airov", "AIROV", "In the water", "Remote visibility for offshore ROV operations", 22, "https://limptat.github.io/AIROV-DesignDocs/", "water"),
    ("seabedai", "SeabedAI", "On the seabed", "Seabed intelligence from every survey line", 25, "https://limptat.github.io/SeabedAI-DesignDocs/", "seabed"),
    ("sgr", "Smart GeoRisk", "Below the seabed", "Geospatial risk intelligence for offshore planning", 44, "https://limptat.github.io/SmartGeoRisk-DesignDocs/", "ground"),
]
# The field each solution works in, as on the cards of the website's home page. The third value above is the place on the block, for the close-ups
FIELD = {"arah": "Transportation", "airov": "Offshore ROV operations", "seabedai": "Seabed survey", "sgr": "Geospatial risk"}
ADDRESS = ["Level G, CoPlace 8,", "Jalan Usahawan,", "63000 Cyberjaya, Selangor"]
EMAIL = "hi@ash.io"
TAGLINE = "Intelligence beyond the surface"
# name, hex, CMYK for coated paper (sRGB to FOGRA39, relative colorimetric), what it is for
BRAND = [("Signature Blue", "#00338F", (99, 85, 0, 5), "The full name in the logo, covers and signs. The colour of ASH."),
         ("Sea Blue", "#026BE3", (82, 57, 0, 0), "The letters of the logo by day. Buttons, links and small accents."),
         ("Electric Cyan", "#00CCFF", (63, 2, 4, 0), "The letters of the logo at night. Lines and light on dark grounds."),
         ("Aqua Teal", "#45D6C5", (56, 0, 33, 0), "A second accent in charts and drawings, on dark grounds.")]
NEUTRAL = [("White", "#FFFFFF", (0, 0, 0, 0), "Paper, slides and sections of the website."),
           ("Daylight", "#F4F8FA", (5, 3, 3, 0), "The light ground: the website by day, behind the block."),
           ("Haze", "#E6F1F8", (10, 5, 5, 0), "One step deeper, for a panel on white or Daylight."),
           ("Ink", "#0A1A25", (89, 61, 40, 88), "All text on light grounds."),
           ("Night", "#020A1C", (91, 72, 33, 93), "The dark ground: the website at night, dark slides.")]
HEX = {n: h for n, h, *_ in BRAND + NEUTRAL}
SHARE = [("White and Daylight", "#FFFFFF", 60), ("Signature Blue", "#00338F", 20), ("Ink and Night", "#020A1C", 12), ("Sea Blue", "#026BE3", 4), ("Electric Cyan", "#00CCFF", 2.5), ("Aqua Teal", "#45D6C5", 1.5)]
PAIRS = [("Ink", "White"), ("Signature Blue", "White"), ("Sea Blue", "White"), ("White", "Signature Blue"), ("White", "Sea Blue"), ("White", "Night"), ("Electric Cyan", "Night"), ("Electric Cyan", "Signature Blue"), ("Aqua Teal", "Night")]

def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def lum(h):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (f(v / 255) for v in rgb(h)); return .2126 * r + .7152 * g + .0722 * b
def contrast(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True); return (a + .05) / (b + .05)
def ink_on(h): return "#ffffff" if contrast(h, "#ffffff") >= 4.5 else "#0a1a25"
for a, b in PAIRS:
    if contrast(HEX[a], HEX[b]) < 4.5: print(f"NOTE  {a} on {b} has a contrast of {contrast(HEX[a], HEX[b]):.2f}: take the pair out of PAIRS")

# ── Small parts ────────────────────────────────────────────────────────────
def img(f, alt="", cls="", **kw):
    size = "".join(f' {k}="{v}"' for k, v in kw.items())
    return f'<img src="img/{f}" alt="{esc(alt)}"' + (f' class="{cls}"' if cls else "") + size + ' loading="lazy">'
def both(base, alt="", cls="", ext="svg", night="-reversed", **kw):   # one picture by day, one at night
    return img(f"{base}.{ext}", alt, f"logo-for-light {cls}".strip(), **kw) + img(f"{base}{night}.{ext}", alt, f"logo-for-dark {cls}".strip(), **kw)
def svg(body, cls="", box="0 0 24 24"):
    return f'<svg viewBox="{box}"' + (f' class="{cls}"' if cls else "") + f' fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'
OPEN = svg('<path d="M7 17 17 7M8 7h9v9"/>')
CROSS = svg('<path d="M18 6 6 18M6 6l12 12"/>')
ICONS = [l.split("|", 1) for l in (HERE / "source" / "icons.txt").read_text().splitlines() if "|" in l]
def figure(body, cls, caption=""):
    return f'<figure class="fig {cls}">{body}' + (f"<figcaption>{caption}</figcaption>" if caption else "") + "</figure>"
def copy(text, label=None):
    return f'<button type="button" class="val" data-copy="{esc(text)}" aria-label="Copy {esc(text)}">{esc(label or text)}</button>'

# ── Depth lines: the layers on the block's cut face, as a flat pattern ─────
def depth_paths(w=1200, h=600, n=27):
    out = []
    for i in range(n):
        d = i / (n - 1); y0 = -60 + d * (h + 130); pts = []
        for x in range(-20, w + 41, 30):
            u = x / w
            fold = 92 * math.exp(-((u - .34 - .05 * d) / .13) ** 2) * (.35 + .75 * d) - 66 * math.exp(-((u - .66 - .03 * d) / .16) ** 2) * (.45 + .6 * d)
            roll = 13 * math.sin(u * 7.1 + 1.7 * d) + 6 * math.sin(u * 15.3 + 4.2 * d)
            pts.append((x, y0 - fold + roll))
        path = f"M{pts[0][0]} {pts[0][1]:.1f}"
        for (x0, y0_), (x1, y1) in zip(pts, pts[1:]): path += f"C{x0 + 10} {y0_ + (y1 - y0_) * .33:.1f} {x1 - 10} {y1 - (y1 - y0_) * .33:.1f} {x1} {y1:.1f}"
        out.append(path)
    return out
LINES = depth_paths()
def smooth(paths, colour, opacity, width=1.6):
    return "".join(f'<path d="{p}" stroke="{colour}" stroke-width="{width}" stroke-opacity="{opacity}"/>' for p in paths)
def lines_svg(colour, opacity, ground=None):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="600" viewBox="0 0 1200 600" fill="none">'
            + (f'<rect width="1200" height="600" fill="{ground}"/>' if ground else "") + smooth(LINES, colour, opacity) + "</svg>\n")
(OUT / "img" / "ash-depth-lines.svg").write_text(lines_svg("#00338F", .3))
(OUT / "img" / "ash-depth-lines-reversed.svg").write_text(lines_svg("#00CCFF", .42))

# ── The palette as one SVG: opens in Figma, Illustrator and any browser ────
def palette_svg():
    out, x = [], 0
    for i, (n, h, c, _) in enumerate(BRAND + NEUTRAL):
        col, row = (i, 0) if i < 4 else (i - 4, 1)
        w = 300 if row == 0 else 240; X, Y = 40 + col * w, 40 + row * 300; t = ink_on(h)
        out.append(f'<g id="{n}"><rect x="{X}" y="{Y}" width="{w - 20}" height="280" rx="16" fill="{h}"' + (' stroke="#D8E2EA"' if n in ("White", "Daylight") else "") + "/>"
                   f'<text x="{X + 20}" y="{Y + 196}" font-size="19" font-weight="600" fill="{t}">{n}</text><text x="{X + 20}" y="{Y + 220}" font-size="14" fill="{t}">{h}</text>'
                   f'<text x="{X + 20}" y="{Y + 240}" font-size="14" fill="{t}">RGB {" ".join(map(str, rgb(h)))}</text><text x="{X + 20}" y="{Y + 260}" font-size="14" fill="{t}">CMYK {" ".join(map(str, c))}</text></g>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1260" height="640" viewBox="0 0 1260 640" font-family="Archivo, Arial, sans-serif">'
            '<title>ASH colours</title><rect width="1260" height="640" fill="#FFFFFF"/>' + "".join(out) + "</svg>\n")
(OUT / "img" / "ash-colours.svg").write_text(palette_svg())

VISUALS = {}
V = lambda name: (lambda f: VISUALS.__setitem__(name, f()) or f)

# ── Overview ───────────────────────────────────────────────────────────────
@V("platforms")
def _():
    return '<div class="pf-cards">' + "".join(
        f'<a class="pf-card" href="{url}" target="_blank" rel="noopener"><span class="pf-logo">{both(k + "-logo", n, height=round(h * .92))}</span>'
        f'<span class="pf-line">{line}</span><span class="pf-go">{n} Design Docs {OPEN}</span></a>' for k, n, _d, line, h, url, _i in PLATFORMS) + "</div>"

# ── About ASH ──────────────────────────────────────────────────────────────
@V("personality")
def _():
    rows = [("Clear", "We say what a thing does before we say how it works."), ("Calm", "Big risks, quiet voice. Room on the page, no noise."),
            ("Precise", "A number has a unit and a source. A line means something."), ("Dependable", "We show our evidence, and a person has the last word.")]
    return '<dl class="traits">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows) + "</dl>"

@V("architecture")
def _():
    return figure(f'<div class="arch-top">{both("ash-logo", "ASH, Agentic Surveillance Hub", height=44)}<span>The parent company</span></div>'
        '<div class="arch-row">' + "".join(f'<div class="arch-one">{both("detail-" + pic, "", "arch-pic", "webp", "-dark", width=960, height=600)}<span class="arch-logo">{both(k + "-logo", n, height=round(h * .7))}</span><span class="arch-depth">{FIELD[k]}</span></div>'
                                           for k, n, _d, _l, h, _u, pic in PLATFORMS) + "</div>", "arch")

# ── Logo ───────────────────────────────────────────────────────────────────
@V("logo-parts")
def _():
    return figure(f'<div class="parts"><div class="parts-logo">{both("ash-logo", "ASH, Agentic Surveillance Hub")}</div>'
                  '<div class="parts-notes"><p><strong>The letters</strong>Sea Blue by day, Electric Cyan at night</p><p><strong>The full name</strong>Signature Blue by day, near-white at night</p></div></div>', "pad")

@V("clear-space")
def _():
    return figure(f'<div class="space"><div class="space-in">{both("ash-logo", "The logo with its clear space")}</div>' + "".join(f'<i class="{c}">½</i>' for c in ("tl", "tr", "bl", "br")) + "</div>", "pad")

@V("min-size")
def _():
    return ('<div class="tiles t2">'
            + figure(f'<div class="min">{both("ash-logo", "The full logo at its smallest size", height=32)}</div>', "tile", "<strong>Full logo: 32px, 8 mm</strong>Under this the full name is hard to read.")
            + figure(f'<div class="min">{both("ash-letters", "The letters at their smallest size", height=12)}</div>', "tile", "<strong>Letters alone: 12px, 3 mm</strong>For small places, such as a tab, an app or a pen.")
            + "</div><p>One exception: in the header of the website the full logo is 27px tall, and 19px on phones.</p>")

GROUNDS = [("ash-logo", "#FFFFFF", "White and Daylight", "The colour logo"), ("ash-logo-reversed", "#00338F", "Signature Blue", "The reversed logo"), ("ash-logo-reversed", "#020A1C", "Night", "The reversed logo"),
           ("ash-logo-white", "#026BE3", "Sea Blue, or any other colour", "The white logo"), ("ash-logo-black", "#F1F3F4", "One colour, light ground", "The black logo"), ("ash-logo-white", "pic", "A dark picture", "The white logo, on a calm part")]
@V("grounds")
def _():
    return '<div class="tiles">' + "".join(figure(f'<div class="ground{" on-pic" if g == "pic" else ""}"' + ("" if g == "pic" else f' style="background:{g}"') + f'>{img(f + ".svg", "ASH logo")}</div>', "tile", f"<strong>{a}</strong>{b}") for f, g, a, b in GROUNDS) + "</div>"

@V("misuse")
def _():
    bad = [('background:#fff', 'transform:scale(1.22,.74)', "ash-logo", "Stretch or squeeze it"), ('background:#fff', 'filter:hue-rotate(150deg)', "ash-logo", "Change its colours"),
           ('background:#00338F', '', "ash-logo", "Use the colour logo on a dark ground"), ('background:#fff', 'filter:drop-shadow(0 5px 4px rgb(0 0 0/.45))', "ash-logo", "Add a shadow, an outline or a glow"),
           ('background:#fff', 'transform:rotate(-14deg)', "ash-logo", "Turn it"), ('background:url(img/detail-land.webp) center/cover', '', "ash-logo", "Put it on a busy picture")]
    return '<div class="tiles">' + "".join(figure(f'<div class="ground" style="{g}">{img(f + ".svg", "", "", style=s) if s else img(f + ".svg")}</div>', "tile bad", f"{CROSS}{t}") for g, s, f, t in bad) + "</div>"

@V("platform-row")
def _():
    row = lambda v: "".join(img(f"{k}-logo{v}.svg", n, height=h) for k, n, _d, _l, h, _u, _i in PLATFORMS)
    return figure(f'<div class="lrow" style="background:#fff">{row("")}</div><div class="lrow" style="background:#020A1C">{row("-reversed")}</div>', "")

@V("partner")
def _():
    return figure(f'<div class="partner">{both("ash-logo", "ASH", height=40)}<i></i><span>Partner</span></div>', "pad")

# ── Colour ─────────────────────────────────────────────────────────────────
def swatches(rows, cls):
    out = ""
    for n, h, c, use in rows:
        r = " ".join(map(str, rgb(h)))
        out += (f'<article class="sw"><div class="sw-top" style="background:{h};color:{ink_on(h)}"><strong>{n}</strong></div><dl>'
                f'<dt>HEX</dt><dd>{copy(h)}</dd><dt>RGB</dt><dd>{copy(r)}</dd><dt>CMYK</dt><dd>{copy(" ".join(map(str, c)))}</dd></dl><p>{use}</p></article>')
    return f'<div class="sws {cls}">{out}</div>'
VISUALS["brand-colours"] = swatches(BRAND, "big")
VISUALS["neutral-colours"] = swatches(NEUTRAL, "small")

@V("proportions")
def _():
    return figure('<div class="share">' + "".join(f'<span style="flex:{s};background:{h}" data-tip="{n}"{" data-tip-center" if s >= 10 else ""}></span>' for n, h, s in SHARE) + '</div><ul class="share-key">'
                  + "".join(f'<li><i style="background:{h}"></i>{n} <b>{s:g}%</b></li>' for n, h, s in SHARE) + "</ul>", "")

@V("pairs")
def _():
    return '<div class="pairs">' + "".join(f'<div class="pair" style="background:{HEX[b]};color:{HEX[a]}"><span>Aa</span><p>{a} on {b}<br><b>{contrast(HEX[a], HEX[b]):.1f} : 1</b></p></div>' for a, b in PAIRS) + "</div>"

# ── Typography ─────────────────────────────────────────────────────────────
@V("type-family")
def _():
    return figure('<div class="fam"><p class="fam-aa">Aa</p><div><p class="fam-abc">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 &amp; ! ? % @ ( )</p>'
                  '<ul class="fam-w"><li style="font-weight:400">Regular<small>Reading</small></li><li style="font-weight:500">Medium<small>Labels, captions</small></li><li style="font-weight:600">SemiBold<small>Headlines, names, buttons</small></li></ul></div></div>'
                  '<p class="fam-src"><a href="https://fonts.google.com/specimen/Archivo" target="_blank" rel="noopener">Get Archivo from Google Fonts</a> Made by Omnibus-Type. Free under the SIL Open Font License 1.1.</p>', "")

STYLES = [("Headline", "SemiBold, width 112%, spacing −2%", "32 to 48px, 72px on the home page", "24 pt and up", "100 to 106%", "font-size:clamp(30px,5.4cqw,46px);font-weight:600;font-stretch:112%;letter-spacing:-.022em;line-height:1.06", TAGLINE),
          ("Heading", "SemiBold", "20 to 24px", "12 to 14 pt", "130%", "font-size:22px;font-weight:600;line-height:1.3", "Each solution stands on its own"),
          ("Lead", "Regular", "18px", "11 pt", "155%", "font-size:18px;line-height:1.55", "ASH develops specialised technology for real-world challenges."),
          ("Text", "Regular", "16px", "9 to 10 pt", "150%", "font-size:16px;line-height:1.5", "Every result carries its evidence, and a specialist approves it before it leaves the building."),
          ("Caption", "Medium", "13px", "7 pt", "140%", "font-size:13px;font-weight:500;line-height:1.4", "Survey area off Terengganu, 104°08′E 5°36′N")]
@V("type-styles")
def _():
    return '<div class="styles">' + "".join(f'<div class="style"><p class="style-s" style="{css}">{s}</p><dl><dt>{n}</dt><dd>{w}</dd><dd>Screen {px} · Print {pt} · Line height {lh}</dd></dl></div>' for n, w, px, pt, lh, css, s in STYLES) + "</div>"

# ── Graphics ───────────────────────────────────────────────────────────────
@V("block")
def _():
    return '<div class="tiles t2">' + "".join(figure(f'<div class="scene" style="background:{g}">{img(f, "The block of ground: a city, the sea with ships, the seabed and the layers under it", width=1400, height=1120)}</div>', "tile", c)
                                              for f, g, c in (("block-home.webp", "#F4F8FA", "<strong>By day</strong>On Daylight or white"), ("block-home-dark.webp", "#020A1C", "<strong>At night</strong>On Night"))) + "</div>"

@V("details")
def _():
    what = {"land": "Streets, a route and a mountain", "water": "Depth contours and a survey vessel", "seabed": "Ripples, and light passing over them", "ground": "Layers, and one that was read"}
    return '<div class="tiles t2">' + "".join(figure(both("detail-" + pic, f"{d}: {what[pic]}", "", "webp", "-dark", width=960, height=600), "tile full", f"<strong>{d}</strong>{what[pic]}") for _k, _n, d, _l, _h, _u, pic in PLATFORMS) + "</div>"

@V("depth-lines")
def _():
    one = lambda g, f, c: figure(f'<div class="lines" style="background:{g} url(img/{f}) center/cover"></div>', "tile", c)
    return '<div class="tiles">' + one("#00338F", "ash-depth-lines-reversed.svg", "<strong>On Signature Blue</strong>Electric Cyan lines") + one("#020A1C", "ash-depth-lines-reversed.svg", "<strong>On Night</strong>Electric Cyan lines") + one("#FFFFFF", "ash-depth-lines.svg", "<strong>On white</strong>Signature Blue lines") + "</div>"

def grid_svg(line, cross, text, w=1200, h=480, c=120):
    xs, ys = range(60, w, c), range(60, h, c)
    out = "".join(f'<path d="M{x} 0V{h}" stroke="{line}"/>' for x in xs) + "".join(f'<path d="M0 {y}H{w}" stroke="{line}"/>' for y in ys)
    out += "".join(f'<path d="M{x - 6} {y}h12M{x} {y - 6}v12" stroke="{cross}"/>' for x in xs for y in ys)
    out += "".join(f'<path d="M{x} 0v14M{x} {h}v-14" stroke="{cross}"/>' for x in xs)
    out += "".join(f'<text x="{x + 10}" y="{h - 70}" fill="{text}">104°{4 * i:02d}′E</text>' for i, x in enumerate(xs) if i % 2 == 1)
    out += "".join(f'<text x="{70}" y="{y - 10}" fill="{text}">5°{40 - 4 * i}′N</text>' for i, y in enumerate(ys))
    return f'<svg viewBox="0 0 {w} {h}" fill="none" stroke-width="1" font-family="Archivo, Arial, sans-serif" font-size="18" aria-hidden="true">{out.replace("<text", "<text stroke=" + chr(34) + "none" + chr(34))}</svg>'
GRID_DAY, GRID_NIGHT = grid_svg("rgb(30 80 140/.1)", "rgb(30 80 140/.34)", "rgb(10 26 37/.4)"), grid_svg("rgb(207 226 242/.1)", "rgb(150 205 235/.36)", "rgb(234 242 245/.4)")
@V("survey-grid")
def _():
    return figure(f'<div class="grid-s logo-for-light" style="background:#F4F8FA">{GRID_DAY}</div><div class="grid-s logo-for-dark" style="background:#020A1C">{GRID_NIGHT}</div>', "", "A little stronger here than in use, so you can see how it is made.")

VISUALS["icons"] = '<ul class="icons">' + "".join(f"<li>{svg(b)}<span>{n.replace('-', ' ')}</span></li>" for n, b in ICONS) + "</ul>"

# ── Writing ────────────────────────────────────────────────────────────────
@V("voice")
def _():
    rows = [("Clear", "See every delay while there is still time to act", "Unlock next-generation mobility synergies"), ("Calm", "Fewer specialist-days offshore", "The revolution in offshore is here!"),
            ("Precise", "Water depth 62 m, surveyed 14 November 2026", "Quite deep water, recently checked"), ("Dependable", "AI proposes, specialists approve", "Fully automated decisions you can trust")]
    return ('<div class="table-wrap"><table class="voice"><thead><tr><th>We are</th><th>We write</th><th>We don\'t write</th></tr></thead><tbody>'
            + "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td><td class=\"no\">{c}</td></tr>" for a, b, c in rows) + "</tbody></table></div>"
            '<ul><li>British spelling, sentence case, the active voice.</li><li>Short sentences. One idea in each.</li><li>No exclamation marks, no superlatives, no buzzwords.</li></ul>')
@V("contact")
def _():
    full = "Agentic Surveillance Hub\n" + "\n".join(ADDRESS) + "\n" + EMAIL
    return figure(f'<address class="contact"><strong>Agentic Surveillance Hub</strong><br>{"<br>".join(ADDRESS)}<br>{EMAIL}</address>' + copy(full, "Copy"), "pad contact-fig")

# ── Stationery ─────────────────────────────────────────────────────────────
@V("card")
def _():
    front = (f'<div class="bcard front">{img("ash-logo.svg", "ASH, Agentic Surveillance Hub")}<div class="bc-who"><strong>Name Surname</strong>Job title</div>'
             f'<div class="bc-how"><span>+60 00-000 0000<br>name@ash.io<br>ash.io</span><span>{"<br>".join(ADDRESS)}</span></div></div>')
    back = f'<div class="bcard back" style="background:#00338F url(img/ash-depth-lines-reversed.svg) center/cover">{img("ash-letters-reversed.svg", "ASH")}</div>'
    return '<div class="tiles t2 desk">' + figure(front, "tile bare", "<strong>Front</strong>White, the colour logo") + figure(back, "tile bare", "<strong>Back</strong>Signature Blue, depth lines, the letters") + "</div>"
@V("letterhead")
def _():
    para = "".join(f'<p>{"".join(f"<i style=width:{w}%></i>" for w in p)}</p>' for p in ((96, 100, 92, 58), (98, 94, 100, 97, 40), (100, 91, 66)))
    return figure(f'<div class="sheet-a4">{img("ash-logo.svg", "ASH, Agentic Surveillance Hub")}<div class="a4-to">Recipient<br>Company<br>Address</div><div class="a4-date">22 December 2026</div>'
                  f'<strong>Subject of the letter</strong>{para}<div class="a4-sign">Name Surname<br><span>Job title</span></div><div class="a4-foot"><b>Agentic Surveillance Hub</b><span>{" ".join(ADDRESS)}</span><span>{EMAIL}</span></div></div>', "a4-fig")
@V("signature")
def _():
    return figure(f'<div class="sig"><p><strong>Name Surname</strong><br>Job title</p>{img("ash-logo.svg", "ASH, Agentic Surveillance Hub", height=32)}<p class="sig-s">{" ".join(ADDRESS)}<br>+60 00-000 0000 · name@ash.io · ash.io</p></div>', "sig-fig")

# ── Presentations ──────────────────────────────────────────────────────────
@V("slides")
def _():
    s = lambda cls, body, c, style="": figure(f'<div class="slide {cls}"' + (f' style="{style}"' if style else "") + f'>{body}</div>', "tile bare", c)
    points = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in ((n, FIELD[k]) for k, n, *_ in PLATFORMS))
    return ('<div class="tiles t2 desk">'
            + s("s-cover", img("ash-logo-reversed.svg", "ASH", "s-logo") + f'<div class="s-title">Four solutions. Different challenges.</div><div class="s-sub">Name Surname · December 2026</div>' + img("block-home-dark.webp", "", "s-block"), "<strong>Cover</strong>Night, the logo, the block")
            + s("s-divide", '<div class="s-title">What lies below</div>', "<strong>Divider</strong>Signature Blue, depth lines", "background:linear-gradient(0deg,#00338F 14%,rgb(0 51 143/0) 62%),#00338F url(img/ash-depth-lines-reversed.svg) center/cover")
            + s("s-content", f'<div class="s-title">Each solution has a field of its own</div><ol>{points}</ol><span class="s-no">3</span>', "<strong>Content</strong>White, one point in the title")
            + s("s-end", f'<div class="s-title">Let\'s talk</div><div class="s-sub">{EMAIL}</div>' + img("ash-logo-reversed.svg", "ASH", "s-logo"), "<strong>Close</strong>Night, one address") + "</div>")

# ── Website and social ─────────────────────────────────────────────────────
@V("website")
def _():
    shot = lambda f, alt, c: figure(both(f, alt, "", "webp", "-dark", width=1800, height=1125), "tile full", c)
    return ('<div class="tiles t2">' + shot("site-home", "The home page: the headline on the left, the block on the right", "<strong>Home page</strong>The block and the tagline") + shot("site-platform", "SeabedAI's page: its logo, one line and the Explore button over its seabed", "<strong>A solution's page</strong>The solution's own picture on top") + "</div>"
            '<p class="row-links"><a class="btn btn-brand" href="https://limptat.github.io/ASH/" target="_blank" rel="noopener">Open the website ' + svg('<path d="M5 12h14M13 6l6 6-6 6"/>') + "</a></p>")
@V("social")
def _():
    return ('<div class="social desk">' + figure(f'<div class="ava">{img("ash-letters-reversed.svg", "ASH")}</div>', "tile bare", "<strong>Profile picture</strong>Signature Blue")
            + figure(f'<div class="post">{img("ash-letters-reversed.svg", "ASH", "post-logo")}<p>See the seabed before you plan on it</p>{img("block-home-dark.webp", "", "post-pic")}</div>', "tile bare", "<strong>Post</strong>One message, one picture")
            + figure(f'<div class="banner" style="background:linear-gradient(90deg,#00338F 58%,rgb(0 51 143/0) 88%),#00338F url(img/ash-depth-lines-reversed.svg) center/cover"><p>{TAGLINE}</p></div>', "tile bare wide", "<strong>Banner</strong>The tagline, and nothing else") + "</div>")

# ── The same in words, for guidelines.md ───────────────────────────────────
bullets = lambda rows: "\n".join(f"- {r}" for r in rows)
TEXT = {
    "personality": bullets(["**Clear.** We say what a thing does before we say how it works.", "**Calm.** Big risks, quiet voice. Room on the page, no noise.", "**Precise.** A number has a unit and a source. A line means something.", "**Dependable.** We show our evidence, and a person has the last word."]),
    "logo-parts": bullets(["**The letters:** Sea Blue by day, Electric Cyan at night", "**The full name:** Signature Blue by day, near-white at night"]),
    "min-size": bullets(["**Full logo:** 32px, 8 mm. Under this the full name is hard to read.", "**Letters alone:** 12px, 3 mm.", "One exception: in the header of the website the full logo is 27px tall, and 19px on phones."]),
    "grounds": bullets(f"**{a}:** {b[0].lower() + b[1:]} (`{f}`)" for f, _g, a, b in GROUNDS),
    "misuse": bullets(["Stretch or squeeze it", "Change its colours", "Use the colour logo on a dark ground", "Add a shadow, an outline or a glow", "Turn it", "Put it on a busy picture"]),
    "proportions": bullets(f"{n}: {s:g}%" for n, _h, s in SHARE),
    "pairs": bullets(f"{a} on {b}: {contrast(HEX[a], HEX[b]):.1f} to 1" for a, b in PAIRS),
    "type-family": "Regular for reading, Medium for labels and captions, SemiBold for headlines, names and buttons. From Google Fonts: https://fonts.google.com/specimen/Archivo",
    "type-styles": bullets(f"**{n}:** {w}. Screen {px}, print {pt}, line height {lh}" for n, w, px, pt, lh, _c, _s in STYLES),
    "voice": bullets(["**Clear.** *See every delay while there is still time to act*, not *Unlock next-generation mobility synergies*", "**Calm.** *Fewer specialist-days offshore*, not *The revolution in offshore is here!*", "**Precise.** *Water depth 62 m, surveyed 14 November 2026*, not *Quite deep water, recently checked*", "**Dependable.** *AI proposes, specialists approve*, not *Fully automated decisions you can trust*", "British spelling, sentence case, the active voice. Short sentences, one idea in each. No exclamation marks, no superlatives, no buzzwords."]),
    "contact": "Agentic Surveillance Hub, " + " ".join(ADDRESS) + ", " + EMAIL,
}
