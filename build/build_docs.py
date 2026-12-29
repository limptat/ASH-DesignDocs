"""Build index.html, guidelines.md, README.md and ash-brand-kit.zip.

The words come from source/guidelines.md: "## Page {#id Group}", its first line is the page's intro, "### " starts a section,
and {{name}} puts in a picture or table from visuals.py. This file adds the overview, the downloads and the page around it all.
"""
import sys; sys.dont_write_bytecode = True
import datetime, html, json, pathlib, re, shutil, sys, zipfile
import markdown
from visuals import VISUALS, TEXT, PLATFORMS, BRAND, NEUTRAL, TAGLINE, EMAIL, both, img

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else OUT.parent / "website"
esc = html.escape
_d = datetime.date.today()
TODAY_SHORT, TODAY_LONG = f"{_d.day} {_d.strftime('%b %Y')}", f"{_d.day} {_d.strftime('%B %Y')}"
VERSION = "v1.0"

# ── Files that come from the website as they are ───────────────────────────
for sub in ("img", "fonts"): (OUT / sub).mkdir(exist_ok=True)
for f in ["ash-logo.svg", "ash-logo-reversed.svg"] + [f"{k}-{w}{v}.svg" for w in ("logo", "symbol") for k, *_ in PLATFORMS for v in ("", "-reversed")] + ["block-home.webp", "block-home-dark.webp"]:
    shutil.copyfile(SITE / "assets/img" / f, OUT / "img" / f)
for f in ("archivo-variable.woff2", "jetbrains-mono-variable.woff2"): shutil.copyfile(SITE / "assets/fonts" / f, OUT / "fonts" / f)

# ── Small parts ────────────────────────────────────────────────────────────
def icon(body, sw="2"):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'
I_SUN = icon('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>')
I_MOON = icon('<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>')
I_SEARCH = icon('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>')
I_MENU = icon('<path d="M4 7h16M4 12h16M4 17h16"/>')
I_CLOSE = icon('<path d="M18 6 6 18M6 6l12 12"/>')
I_FILE = icon('<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/>')
I_OPEN = icon('<path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>')
I_DOWNLOAD = icon('<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>')
I_LEFT = icon('<path d="m15 18-6-6 6-6"/>')
I_RIGHT = icon('<path d="m9 18 6-6-6-6"/>')
I_HASH = icon('<path d="M4 9h16M4 15h16M10 3 8 21M16 3l-2 18"/>')
def md(text): return markdown.markdown(text, extensions=["tables"]).replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>").replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
def inline(text): return re.sub(r"^<p>|</p>$", "", md(text.strip()))
def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

# ── The pages ──────────────────────────────────────────────────────────────
PAGES, SEARCH = [], []
def page(pid, group, title, intro, sections, nav=None, top="", extra="", hide_title=False):
    PAGES.append(dict(id=pid, group=group, title=title, nav=nav or title, intro=intro, sections=sections, top=top, extra=extra, hide_title=hide_title))
    SEARCH.append(dict(t=nav or title, s=group, h=pid, k=""))
    SEARCH.extend(dict(t=st, s=f"{group} › {nav or title}", h=sid, k="") for sid, st, _ in sections if st)
def sec(pid, title, body): return (f"{pid}-{slug(title) or 'intro'}", title, body)

used = set()
def with_visuals(text):
    out = ""
    for i, part in enumerate(re.split(r"^\{\{([\w-]+)\}\}$", text, flags=re.M)):
        if i % 2: used.add(part); out += VISUALS[part]
        elif part.strip(): out += md(part)
    return out

# Overview
# The ground of the cover is the survey grid of the website's hero: its coordinates come from the website, its lines are in docs.css
GRID = re.search(r'<div class="hero-grid" aria-hidden="true">.*?</div>', (SITE / "index.html").read_text(encoding="utf-8"), re.S)
if not GRID: sys.exit("build_docs.py: no .hero-grid in the website's index.html")
COVER = (f'<div class="doc-top"><div class="hero-art hero-cover">{GRID.group(0)}'
         '<div class="ds-hero-words"><p class="hero-name">ASH</p><p class="hero-tag">Agentic Surveillance Hub</p></div></div></div>')
FACTS = [("Name", "ASH, the Agentic Surveillance Hub"), ("Tagline", TAGLINE), ("Personality", "Clear, calm, precise, dependable"), ("Colours", "Signature Blue leads, with Sea Blue, Electric Cyan and Aqua Teal"), ("Typeface", "Archivo"), ("Contact", EMAIL)]
FACTS_HTML = '<dl class="facts">' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in FACTS) + "</dl>"
INTRO = "The corporate identity of ASH: how the company looks and sounds, on paper, on screen and on a slide."
used.add("platforms")
KIT = "ash-brand-kit.zip"
def kit_button(): return f'<a class="btn btn-brand" href="{KIT}" download="{KIT}" data-download data-kit>{I_DOWNLOAD}<span>Download the brand kit</span></a>'
CARDS = [("logo", "Logo", "The files, the clear space and what not to do."), ("colour", "Colour", "Four brand colours and five grounds, for screen and print."), ("typography", "Typography", "Archivo, and its five styles."),
         ("graphics", "Graphics", "The block, its close-ups, depth lines and the survey grid."), ("writing", "Writing", "The voice, how to write about the solutions, and the names."), ("stationery", "Applications", "Cards, letters, slides, the website and social profiles.")]
cards = "".join(f'<a class="card-link" href="#{h}"><span class="card-title">{t}</span><span class="card-text">{d}</span><span class="card-go">{I_RIGHT}</span></a>' for h, t, d in CARDS)
page("overview", "Brand", "ASH", INTRO, [
    sec("overview", "The four solutions", "<p>ASH develops and owns four independent solutions. Each has its own Design Docs, for its login page and its product. Open them here.</p>" + VISUALS["platforms"]),
    sec("overview", "In these docs", f'<div class="cards three">{cards}</div>'),
    sec("overview", "The brand kit", f'<p>Every logo, the colours, the fonts and the pictures in one file. For a single file, see <a href="#downloads">Downloads</a>.</p><p class="kit-row">{kit_button()}</p>'),
], nav="Overview", top=COVER, extra=FACTS_HTML, hide_title=True)

# The guidelines
GUIDE = (HERE / "source/guidelines.md").read_text()
for title, pid, group, body in re.findall(r"^## (.+?) \{#([\w-]+) (\w+)\}\n(.*?)(?=^## |\Z)", GUIDE, re.S | re.M):
    intro, rest = body.strip().split("\n", 1)
    page(pid, group, title, inline(intro), [sec(pid, m.group(1).strip(), with_visuals(m.group(2))) for m in re.finditer(r"^### (.+?)\n(.*?)(?=^### |\Z)", rest, re.S | re.M)])
for name in sorted(set(VISUALS) - used): print(f"NOTE  visuals.py has {name}, but no page shows it")
SEARCH.extend(dict(t=n, s="Identity › Colour", h="colour-brand-colours", k=f"{h} {use}") for n, h, _c, use in BRAND)
SEARCH.extend(dict(t=n, s="Identity › Colour", h="colour-grounds-and-text", k=f"{h} {use}") for n, h, _c, use in NEUTRAL)

# Downloads
def dl(f, fmt): return (f'<a class="btn btn-ghost btn-sm fmt" href="{f}" download="{f.rsplit("/", 1)[-1]}" data-download aria-label="Download {f.rsplit("/", 1)[-1]}" data-tip="Download {fmt}">{I_DOWNLOAD}<span>{fmt}</span></a>')
def open_(f): return f'<a class="btn btn-ghost btn-sm btn-icon" href="{f}" target="_blank" rel="noopener" aria-label="Open {f.rsplit("/", 1)[-1]}" data-tip="Open">{I_OPEN}</a>'
def actions(files): return "".join(dl(f, f.rsplit(".", 1)[-1].upper()) for f in files) + (open_(files[0]) if files[0].endswith((".svg", ".png", ".md")) else "")   # the row of the other Design Docs: SVG, PNG, open
def tile(base, title, ground, kind, note="", pic=None):
    """pic: a smaller picture to show here, where the file itself is large"""
    files = [f"img/{base}.{x}" for x in ("svg", "png") if (OUT / f"img/{base}.{x}").exists()]
    if not files: sys.exit(f"build_docs.py: no img/{base}.svg or .png. Run build_assets.py first")
    return (f'<article class="asset"><div class="asset-art {kind}" style="background:{ground}"><img src="{f"img/{pic}" if pic else files[0]}" alt="{esc(title)}" loading="lazy"></div><div class="asset-meta"><span class="asset-name">{title}</span>'
            f'<div class="asset-actions">{actions(files)}</div></div>' + (f'<p class="usage">{note}</p>' if note else "") + "</article>")
W, G, S, N = "#ffffff", "#f1f3f4", "#00338f", "#020a1c"
def tiles(rows, cls=""): return f'<div class="assets {cls}">' + "".join(tile(*r) for r in rows) + "</div>"
FILES = [(["img/ash-colours.svg", "img/ash-colours.png"], "Every colour as a swatch with its values. The SVG opens in Figma and Illustrator"), (["fonts/archivo-variable.woff2"], "Archivo, for websites. For a computer, get it from Google Fonts"),
         (["fonts/jetbrains-mono-variable.woff2"], "JetBrains Mono, for websites"), (["guidelines.md"], "These guidelines as plain text")]
# Made by build_assets.py: the solutions' heroes, the survey grid and the close-ups, each by day and at night
TIMES = [("day", "by day", "", "#f4f8fa"), ("night", "at night", "-dark", N)]
HEROES = [(f"ash-hero-{k}-{w}", f"{n} {t}", g, "hero", "", f"ash-hero-{k}-{w}.webp") for k, n, *_ in PLATFORMS for w, t, _d, g in TIMES]
CLOSEUPS = [(f"ash-closeup-{pic}-{w}", f"{d} {t}", g, "close-up", "", f"detail-{pic}{dark}.webp") for _k, _n, d, _l, _h, _u, pic in PLATFORMS for w, t, dark, g in TIMES]
page("downloads", "Resources", "Downloads", "Every file of the identity. SVG for screens and print, PNG for Word, PowerPoint and email.", [
    sec("downloads", "Everything at once", f'<p class="kit-row">{kit_button()}<span class="kit-note"><code>{KIT}</code> · KIT_SIZE</span></p>'),
    sec("downloads", "ASH logo", tiles([("ash-logo", "Colour", W, "logo", "For white and light grounds"), ("ash-logo-reversed", "Reversed", S, "logo", "For Signature Blue and Night"), ("ash-logo-black", "Black", G, "logo", "One colour, light ground"), ("ash-logo-white", "White", N, "logo", "One colour, or on a picture")], "two")),
    sec("downloads", "Letters and icon", tiles([("ash-letters", "Letters", W, "letters", "Where the logo would be under 32px"), ("ash-letters-reversed", "Letters, reversed", N, "letters", "The same, on dark grounds"), ("ash-letters-black", "Letters, black", G, "letters", "One colour, light ground"), ("ash-letters-white", "Letters, white", N, "letters", "One colour, or on a picture"), ("favicon", "Favicon", W, "app-icon", "For the browser tab"), ("ash-icon", "Icon", W, "app-icon", "A square with room around the letters"), ("ash-icon-reversed", "Icon, reversed", S, "app-icon", "For profile pictures"), ("ash-icon-black", "Icon, black", G, "app-icon", "One colour, light ground"), ("ash-icon-white", "Icon, white", N, "app-icon", "One colour, dark ground")])
        + "<p><strong>To decide:</strong> ASH has no symbol of its own yet, so the letters stand in for one.</p>"),
    sec("downloads", "Solution heroes", "<p>The picture at the top of each solution's page on the website, without the logo, the words and the button. Use each one for its own solution only. The SVG is 1920 × 676, the PNG twice that.</p>" + tiles(HEROES, "two")),
    sec("downloads", "Backgrounds", "<p>The survey grid is the coordinate background of the website, as pale as it is there. In the SVG its ground is a layer of its own, so you can take it out. The depth lines have no ground.</p>"
        + tiles([("ash-survey-grid-day", "Survey grid by day", "#f4f8fa", "grid", "1920 × 1080, on Daylight"), ("ash-survey-grid-night", "Survey grid at night", N, "grid", "1920 × 1080, on Night"), ("ash-depth-lines", "Depth lines", W, "wide", "For white"), ("ash-depth-lines-reversed", "Depth lines, reversed", S, "wide", "For Signature Blue and Night")], "two")),
    sec("downloads", "The block and its close-ups", "<p>These are pictures of a 3D model, so they are PNG only. The block is 2400 × 1920 with a transparent ground, a close-up is 1920 × 1200.</p>"
        + tiles([("ash-block-day", "The block by day", "#f4f8fa", "pic", "", "block-home.webp"), ("ash-block-night", "The block at night", N, "pic", "", "block-home-dark.webp")] + CLOSEUPS, "two")),
    sec("downloads", "Colours, fonts and text", '<div class="table-wrap"><table class="files"><tbody>' + "".join(f'<tr><td><code>{fs[0].rsplit("/", 1)[-1]}</code></td><td>{d}</td><td><div class="file-actions">{actions(fs)}</div></td></tr>' for fs, d in FILES) + "</tbody></table></div>"),
    sec("downloads", "Solution logos", "<p>Take these from the solution's own Design Docs, so you always have the latest: " + ", ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for _k, n, _dd, _l, _h, u, _i in PLATFORMS) + ".</p>"),
])

SEARCH.extend(dict(t=f"{n} hero", s="Resources › Downloads", h="downloads-solution-heroes", k="product hero picture banner background day night svg png") for _k, n, *_ in PLATFORMS)
SEARCH.append(dict(t="Survey grid files", s="Resources › Downloads", h="downloads-backgrounds", k="coordinate coordinates background bg grid svg png"))
SEARCH.append(dict(t="Close-up files", s="Resources › Downloads", h="downloads-the-block-and-its-close-ups", k="land water seabed ground picture png"))

# ── Sidebar, On this page, previous and next ───────────────────────────────
GROUPS = []
for p in PAGES:
    if not GROUPS or GROUPS[-1][0] != p["group"]: GROUPS.append((p["group"], []))
    GROUPS[-1][1].append(p)
side = "".join(f'<div class="nav-group"><p class="nav-head">{g}</p><ul>' + "".join(f'<li><a href="#{p["id"]}" data-nav="{p["id"]}">{p["nav"]}</a></li>' for p in ps) + "</ul></div>" for g, ps in GROUPS)
side += ('<div class="nav-group"><p class="nav-head">Solutions</p><ul>' + "".join(f'<li><a class="nav-out" href="{u}" target="_blank" rel="noopener">{n}{I_OPEN}</a></li>' for _k, n, _dd, _l, _h, u, _i in PLATFORMS) + "</ul></div>")
pages_html = ""
for i, p in enumerate(PAGES):
    toc = "".join(f'<li><a href="#{sid}" data-toc="{sid}">{st}</a></li>' for sid, st, _ in p["sections"] if st)
    body = "".join(f'<section class="doc-sec" aria-labelledby="{sid}-h"><h2 id="{sid}"><a class="anchor" href="#{sid}" aria-label="Link to {st}">{I_HASH}</a><span id="{sid}-h">{st}</span></h2>{h}</section>' for sid, st, h in p["sections"])
    prev_, next_ = (PAGES[i - 1] if i else None), (PAGES[i + 1] if i + 1 < len(PAGES) else None)
    pn = '<nav class="pager" aria-label="Previous and next page">'
    pn += f'<a class="pager-link prev" href="#{prev_["id"]}"><span class="pager-label">{I_LEFT}Previous</span><span class="pager-title">{prev_["nav"]}</span></a>' if prev_ else "<span></span>"
    pn += (f'<a class="pager-link next" href="#{next_["id"]}"><span class="pager-label">Next{I_RIGHT}</span><span class="pager-title">{next_["nav"]}</span></a>' if next_ else "<span></span>") + "</nav>"
    hide = ' class="sr-only"' if p["hide_title"] else ""
    pages_html += (f'<article class="doc" id="{p["id"]}" data-page data-group="{p["group"]}" data-title="{p["nav"]}" aria-labelledby="{p["id"]}-title" hidden><div class="doc-main">{p["top"]}'
                   f'<header class="doc-head"><p class="eyebrow">{"Corporate identity" if p["id"] == "overview" else p["group"]}</p><h1 id="{p["id"]}-title"{hide}>{p["title"]}</h1><p class="doc-intro">{p["intro"]}</p>{p["extra"]}</header>'
                   f'{body}{pn}</div><aside class="toc" aria-label="On this page"><p class="toc-head">On this page</p><ul>{toc}</ul></aside></article>')

# ── guidelines.md, README.md ───────────────────────────────────────────────
def plain(text):
    text = re.sub(r"^(## .+?) \{#[^}]+\}$", r"\1", text, flags=re.M)
    colours = "\n".join(f"- **{n}**: {h} · CMYK {' '.join(map(str, c))}. {use}" for n, h, c, use in BRAND + NEUTRAL)
    text = text.replace("{{brand-colours}}", colours).replace("### Grounds and text\n{{neutral-colours}}\n\n", "")
    for name, words in TEXT.items(): text = text.replace("{{" + name + "}}", words)
    text = text.replace(" Click a value to copy it.", "")
    text = re.sub(r"^\{\{[\w-]+\}\}\n\n?", "", text, flags=re.M)          # a picture has no words here
    return re.sub(r"^### [^\n]+\n+(?=###? |\Z)", "", text, flags=re.M)     # and neither has a section that was only a picture
(OUT / "guidelines.md").write_text("# ASH corporate identity\n\n" + INTRO + "\n\n" + "\n".join(f"- **{k}:** {v}" for k, v in FACTS) + "\n\nThe Design Docs of the four solutions:\n\n"
                                   + "\n".join(f"- {n}: {u}" for _k, n, _dd, _l, _h, u, _i in PLATFORMS) + "\n\n" + plain(GUIDE))
(OUT / "README.md").write_text((HERE / "folder_readme.md").read_text().replace("{DATE}", TODAY_LONG))

# ── The brand kit: (file here, its place in the kit) ───────────────────────
ASH_LOGOS = sorted(f.name for f in (OUT / "img").glob("ash-*") if re.match(r"ash-(logo|letters|icon)", f.name)) + ["favicon.svg", "favicon.png"]
KIT_FILES = ([(f"img/{f}", f"logo/{f}") for f in ASH_LOGOS] + [(f"img/{f}", f"colour/{f}") for f in ("ash-colours.svg", "ash-colours.png")]
             + [(f"fonts/{f}", f"fonts/{f}") for f in ("archivo-variable.woff2", "jetbrains-mono-variable.woff2")]
             + [(f"img/{f}", f"pictures/{f}") for f in ("ash-block-day.png", "ash-block-night.png")] + [(f"img/{b}.png", f"pictures/{b}.png") for b, *_ in CLOSEUPS]
             + [(f"img/{b}.{x}", f"backgrounds/{b}.{x}") for b in ("ash-survey-grid-day", "ash-survey-grid-night", "ash-depth-lines", "ash-depth-lines-reversed") for x in ("svg", "png")]
             + [(f"img/{b}.{x}", f"solution-heroes/{b}.{x}") for b, *_ in HEROES for x in ("svg", "png")] + [("guidelines.md", "guidelines.md")])
KIT_JSON = json.dumps({"root": "ash-brand-kit/", "files": KIT_FILES}).replace("<", "\\u003c")
with zipfile.ZipFile(OUT / KIT, "w") as z:
    for f, name in KIT_FILES:
        info = zipfile.ZipInfo("ash-brand-kit/" + name, date_time=(2026, 1, 1, 0, 0, 0)); info.compress_type = zipfile.ZIP_DEFLATED; info.external_attr = 0o644 << 16
        z.writestr(info, (OUT / f).read_bytes())

# ── The page ───────────────────────────────────────────────────────────────
MODE_JS = (HERE / "source/color-mode.js").read_text()
FONT_FACES = ('@font-face{font-family:"Archivo";src:url("fonts/archivo-variable.woff2") format("woff2");font-weight:100 900;font-stretch:62% 125%;font-display:swap}\n'
              '@font-face{font-family:"JetBrains Mono";src:url("fonts/jetbrains-mono-variable.woff2") format("woff2");font-weight:100 800;font-display:swap}\n')
pages_html = pages_html.replace("KIT_SIZE", f"{(OUT / KIT).stat().st_size / 1e6:.0f} MB")
search_json = json.dumps(SEARCH, ensure_ascii=False).replace("</", "<\\/")
letters = both("ash-letters")
doc = f'''<!DOCTYPE html>
<html lang="en" data-color-mode="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ASH Design Docs</title>
<meta name="claude:search" content="ASH Design Docs: the corporate identity of ASH, the Agentic Surveillance Hub, the parent company of four independent solutions, with links to their Design Docs: ARAH, AIROV, SeabedAI and Smart GeoRisk. People look up the logo, clear space, colours with HEX, RGB and CMYK values, typography, graphics and voice, see them on cards, letters, slides, the website and social profiles, and download the brand kit. Also called brand guidelines, a brand book or a style guide. Light and dark, with a sidebar of pages.">
<meta name="theme-color" content="#F4F8FA">
<meta name="description" content="The corporate identity of ASH: logo, colour, typography, graphics, writing and applications.">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/archivo-variable.woff2" as="font" type="font/woff2" crossorigin>
<script>
{MODE_JS[MODE_JS.index("(() => {"):]}</script>
<style>
{FONT_FACES}{(HERE / "docs.css").read_text()}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="topbar">
  <div class="topbar-inner">
    <button type="button" class="btn btn-ghost btn-sm btn-icon menu-btn" aria-label="Open navigation" aria-expanded="false" aria-controls="sidebar">{I_MENU}</button>
    <a class="brand" href="#overview" aria-label="ASH Design Docs, overview">{letters}<span class="brand-name">Design Docs</span></a>
    <span class="version">{VERSION}</span>
    <button type="button" class="search-btn" data-open-search aria-keyshortcuts="Meta+K Control+K">{I_SEARCH}<span class="search-label">Quick search…</span><kbd class="kbd">⌘K</kbd></button>
    <div class="mode-switch" role="group" aria-label="Colour mode">
      <button type="button" data-set-mode="light" aria-pressed="true" aria-label="Light mode" data-tip="Light mode">{I_SUN}</button>
      <button type="button" data-set-mode="dark" aria-pressed="false" aria-label="Dark mode" data-tip="Dark mode">{I_MOON}</button>
    </div>
  </div>
  <div class="crumbs" aria-label="Breadcrumb"><span data-crumb-group></span>{I_RIGHT}<span data-crumb-page></span></div>
</header>
<div class="layout">
  <aside class="sidebar" id="sidebar" aria-label="Pages">
    <div class="sidebar-head"><span>Pages</span><button type="button" class="btn btn-ghost btn-sm btn-icon" data-close-nav aria-label="Close navigation">{I_CLOSE}</button></div>
    <nav>{side}</nav>
  </aside>
  <div class="scrim" data-close-nav hidden></div>
  <main id="main" tabindex="-1">
    {pages_html}
    <footer class="ds-foot">{letters}<span>ASH Design Docs {VERSION}, corporate identity · Latest update: {TODAY_SHORT}</span></footer>
  </main>
</div>
<div class="search-layer" data-search hidden>
  <div class="search-panel" role="dialog" aria-modal="true" aria-label="Search">
    <div class="search-field">{I_SEARCH}<input type="text" id="search-input" placeholder="Search pages and colours" aria-label="Search" autocomplete="off" spellcheck="false" data-search-input role="combobox" aria-expanded="true" aria-controls="search-results"><kbd class="kbd">Esc</kbd></div>
    <ul id="search-results" role="listbox" class="search-results" data-search-results></ul>
    <p class="search-empty" data-search-empty hidden>No results. Try <code>logo</code> or a colour, such as <code>Sea Blue</code>.</p>
  </div>
</div>
<div class="toast-outlet" role="status" aria-live="polite"></div>
<script type="application/json" id="search-data">{search_json}</script>
<script type="application/json" id="kit-data">{KIT_JSON}</script>
<script>
{(HERE / "docs.js").read_text()}
</script>
</body>
</html>
'''
(OUT / "index.html").write_text(doc)
for f in sorted(set(re.findall(r'(?:src|href)="((?:img|fonts)/[^"]+)"', doc)) | set(re.findall(r"url\(((?:img|fonts)/[^)]+)\)", doc))):
    if not (OUT / f).exists(): print(f"NOTE  {f} is missing")
print("index.html", round(len(doc) / 1024), "KB ·", len(PAGES), "pages ·", len(SEARCH), "search entries ·", KIT, round((OUT / KIT).stat().st_size / 1024), "KB")
