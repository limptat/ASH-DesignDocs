"""Make the pictures that only the Downloads page has. Run it by hand after a hero, the grid, the block or a pattern has changed:

    python3 designDocs/build/build_assets.py              # everything
    python3 designDocs/build/build_assets.py heroes       # or only: heroes, grid, close-ups, patterns

heroes      img/ash-hero-<solution>-<day|night>.svg and .png: the picture at the top of a solution's page, without the logo, the words
            and the button, at 1920 wide. It is the still that people who switch motion off see on the website; Smart GeoRisk's still
            has no lights, so there it is a moment of the moving one. hero-svg.js draws the SVG. The .webp is the small picture on the page
grid        img/ash-survey-grid-<day|night>.svg and .png: the ground of the website's hero, 1920 x 1080
close-ups   img/ash-closeup-<land|water|seabed|ground>-<day|night>.png: the close-ups of the Graphics page, drawn again at 1920 x 1200
patterns    a PNG of the depth lines and of the colour sheet, from their SVGs

The PNGs are twice as large as they are named here, 3840 wide, except the close-ups. Then run build.py.
Needs Playwright with Chromium, Pillow, fonttools, brotli and uharfbuzz (pip install playwright pillow fonttools brotli uharfbuzz).
"""
import sys; sys.dont_write_bytecode = True
import base64, functools, html, http.server, io, pathlib, re, threading
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent.parent / "website"
OUT = HERE.parent / "img"
WHAT = sys.argv[1:] or ["heroes", "grid", "close-ups", "patterns"]
MODES = (("light", "day"), ("dark", "night"))
GROUND = {"light": "#f4f8fa", "dark": "#020a1c"}
HEROES = ("arah", "airov", "seabedai", "sgr")
# The close-ups: left, top and width on a picture of the block 2000 wide; the same as DETAILS in build_pictures.py
DETAILS = {"land": (430, 180, 430), "water": (1140, 316, 400), "seabed": (980, 690, 380), "ground": (150, 596, 330)}

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=server.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{server.server_address[1]}/"

# ── Words in an SVG become shapes, so the file looks right without the font ─
FONTS = {}
def outline(text, family, weight, size, spacing=0, anchor="start"):
    """The path of a line of text that stands at 0, 0."""
    import uharfbuzz as hb
    from fontTools.ttLib import TTFont
    name = "jetbrains-mono-variable" if "mono" in family.lower() else "archivo-variable"
    if name not in FONTS:
        f = TTFont(HERE.parent / "fonts" / f"{name}.woff2"); f.flavor = None; b = io.BytesIO(); f.save(b); FONTS[name] = hb.Face(b.getvalue())
    font = hb.Font(FONTS[name]); font.set_variations({"wght": float(weight)}); k = size / FONTS[name].upem
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(font, buf, {"tnum": True, "liga": False, "calt": False})
    width = sum(p.x_advance * k + spacing for p in buf.glyph_positions); x = {"start": 0, "middle": -width / 2, "end": -width}[anchor]; d = []
    q = lambda px, py: f"{x + px * k:.2f} {-py * k:.2f}"
    pen = hb.DrawFuncs()
    pen.set_move_to_func(lambda a, b, _: d.append("M" + q(a, b))); pen.set_line_to_func(lambda a, b, _: d.append("L" + q(a, b))); pen.set_close_path_func(lambda _: d.append("Z"))
    pen.set_quadratic_to_func(lambda a, b, c, e, _: d.append(f"Q{q(a, b)} {q(c, e)}")); pen.set_cubic_to_func(lambda a, b, c, e, f, g, _: d.append(f"C{q(a, b)} {q(c, e)} {q(f, g)}"))
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        font.draw_glyph(info.codepoint, pen, None); x += pos.x_advance * k + spacing
    return "".join(d)
def outline_text(svg):
    def one(m):
        a = {k: html.unescape(v) for k, v in re.findall(r'([\w-]+)="([^"]*)"', m.group(1))}
        d = outline(html.unescape(m.group(2)), a.pop("data-font"), a.pop("data-weight"), float(a.pop("font-size")), float(a.pop("letter-spacing", 0)), a.pop("text-anchor", "start"))
        x, y = a.pop("x", "0"), a.pop("y", "0")
        return f'<path transform="translate({x} {y})" d="{d}"' + "".join(f' {k}="{v}"' for k, v in a.items()) + "/>"
    return re.sub(r"<text([^>]*)>([^<]*)</text>", one, svg)

# ── The website, opened for a picture ──────────────────────────────────────
SEED = "(() => { let s = 20261223; Math.random = () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; })()"   # the same cars, ships and lights every time, by day and at night
ONLY_THE_HERO = ".site-header, .band-body, .sheet, .site-footer { visibility: hidden !important }"
# A door into scene-seabedai.js: what it has drawn, for hero-svg.js
FLOOR_AT = "  build();\n  if (!still) raf"
FLOOR = """  build();
  window.__floor = () => {
    const t = stillTime(), l = litA.getContext('2d');
    layLight(litA, caustic.a, 0.05 * t, 0.032 * t); layLight(litB, caustic.b, 0.37 - 0.037 * t, 0.21 + 0.046 * t);
    l.globalCompositeOperation = 'destination-in'; l.drawImage(litB, 0, 0); l.globalCompositeOperation = 'source-over';
    const forms = active(t).filter((q) => q.amp > 0.001).map(({ p, age, amp }) => { const [cx, cy] = screen(p.x, p.z, ground(p.x, p.z) + p.A * 0.35 * amp), rx = (f * p.Rx) / p.z;
      return { box: p.box, rows: rowsOf(p), age, amp, cx, cy, rx, ry: Math.min(rx, (f * CAM * p.Rz) / (p.z * p.z)), glow: smooth(0.1, RISE * 0.9, age) * (1 - smooth(RISE + HOLD, LIFE - 0.3, age)) * p.a * C.formAlpha }; });
    const flakes = snow.map((p) => { const y = (p.y + p.v * t) % (H + 10) - 5; return { x: p.x + Math.sin(t * 0.3 + p.ph) * p.sw, y, s: p.s, a: C.snowAlpha * p.a * (0.35 + 0.65 * smooth(0, H * 0.25, y)) }; });
    return { C, ripples, forms, snow: flakes, dpr, lit: l.getImageData(0, 0, litA.width, litA.height), mix: (v, q, age) => v * (0.4 + 0.6 * bell(q - (-0.2 + (1.4 * age) / LIFE), 0.3)) };
  };
  if (!still) raf"""
def patched(tab, file, *changes):
    text = (SITE / file).read_text(encoding="utf-8")
    for a, b in changes:
        if text.count(a) != 1: sys.exit(f"build_assets.py: {file} has changed; look for {a.strip()[:60]!r}")
        text = text.replace(a, b)
    tab.route(f"**/{file}", lambda r: r.fulfill(body=text, content_type="text/javascript"))
def open_page(browser, mode, page, before=lambda tab: None, **options):
    tab = browser.new_context(**options).new_page(); tab.add_init_script(SEED); before(tab); tab.goto(f"{URL}{page}#{mode}")
    if tab.evaluate("document.documentElement.dataset.colorMode") != mode: sys.exit(f"build_assets.py: {page} did not open in {mode}")
    return tab
def shot(tab, name, **where):
    im = Image.open(io.BytesIO(tab.screenshot(timeout=120000, **where) if "clip" in where else tab.locator(where["of"]).screenshot(timeout=120000))).convert("RGB")
    im.save(OUT / f"{name}.png"); return im
def render(browser, name, w, h, scale=2, ground=None):
    """The PNG of an SVG in img/."""
    tab = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=scale).new_page()
    tab.goto("about:blank"); tab.set_content(f'<style>html,body{{margin:0;background:none}}svg{{display:block}}</style>{(OUT / f"{name}.svg").read_text(encoding="utf-8")}')
    data = tab.screenshot(omit_background=True, timeout=120000); tab.context.close()
    im = Image.open(io.BytesIO(data)).convert("RGBA"); (im.convert("RGB") if im.getextrema()[3][0] == 255 else im).save(OUT / f"{name}.png")

def hero(browser, key, mode, word):
    name, moving = f"ash-hero-{key}-{word}", key == "sgr"
    def before(tab):
        if key == "seabedai": patched(tab, "assets/js/scene-seabedai.js", (FLOOR_AT, FLOOR))
        if moving: tab.clock.install(time=0)
    tab = open_page(browser, mode, f"{key}.html", before, viewport={"width": 1920, "height": 1080}, device_scale_factor=2, reduced_motion="no-preference" if moving else "reduce")
    tab.add_style_tag(content=ONLY_THE_HERO)
    if moving:                                                       # wait for two structures standing and a light on its way
        tab.wait_for_timeout(2500); tab.clock.pause_at(4000)
        for _ in range(900):
            tab.clock.run_for(100)
            if tab.evaluate("""() => { const on = (q, f) => [...document.querySelectorAll(q)].filter(f).length;
                return on('.glint-build', (b) => +b.style.opacity > .99 && +b.style.strokeDashoffset < .03) > 1 && on('.glint', (b) => +b.style.opacity > .9 && parseFloat(b.style.strokeDasharray) > 80) > 0; }"""): break
        else: sys.exit("build_assets.py: no good moment for Smart GeoRisk")
    else: tab.wait_for_timeout(2500)
    im = shot(tab, name, of=".band-view"); im.resize((960, round(im.height * 960 / im.width)), Image.LANCZOS).save(OUT / f"{name}.webp", quality=84, method=6)
    tab.add_script_tag(path=str(HERE / "hero-svg.js"))
    (OUT / f"{name}.svg").write_text(outline_text(tab.evaluate("heroSvg()")), encoding="utf-8")
    tab.context.close()

def grid(browser, mode, word, w=1920, h=1080):
    """The survey grid, measured on the website: .hero-grid says where its lines are and how strong, and holds the coordinates."""
    tab = open_page(browser, mode, "index.html", viewport={"width": w, "height": h}, reduced_motion="reduce")
    tab.add_style_tag(content=f".hero > .hero-grid {{ position: fixed !important; inset: 0 !important; width: {w}px; height: {h}px }}"); tab.wait_for_timeout(1200)
    g = tab.evaluate(r"""() => { const el = document.querySelector('.hero-grid'), s = getComputedStyle(el), px = (v) => { const d = el.appendChild(document.createElement('i')); d.style.cssText = `position:absolute;width:${v}`; const w = d.getBoundingClientRect().width; d.remove(); return w; }, ink = (v) => { const d = el.appendChild(document.createElement('i')); d.style.color = v; const c = getComputedStyle(d).color; d.remove(); return c; };
      return { cell: px('var(--cell)'), ox: px('var(--ox)'), oy: px('var(--oy)'), opacity: s.opacity, line: ink('var(--line)'), tick: ink('var(--tick)'), cross: ink('var(--cross)'), ice: ink('var(--color-ice)'), page: ink('var(--color-abyss)'), faint: +/([\d.]+)\)$/.exec(s.color)[1], weight: s.fontWeight, size: parseFloat(s.fontSize),
        words: [...el.children].filter((e) => getComputedStyle(e).display !== 'none').map((e) => { const r = document.createRange(); r.selectNodeContents(e); const b = r.getBoundingClientRect(), base = e.appendChild(document.createElement('b')); base.style.cssText = 'display:inline-block;width:0;height:0'; const y = base.getBoundingClientRect().bottom; base.remove(); return { t: e.textContent, x: b.left, y, r: b.right }; }).filter((b) => b.r > 0 && b.y > 12 && b.x < innerWidth) }; }""")
    tab.context.close()
    def colour(v):                                                   # rgb(30, 80, 140) or rgba(30, 80, 140, 0.06), as the browser says it
        r, gg, b, a = ([float(x) for x in re.findall(r"[\d.]+", v)] + [1])[:4]; return "#%02X%02X%02X" % (round(r), round(gg), round(b)), round(a, 3)
    c, ox, oy = g["cell"], g["ox"], g["oy"]
    xs = [w - ox + .5 - i * c for i in range(-1, 40) if 0 < w - ox + .5 - i * c < w]; ys = [h - oy + .5 - i * c for i in range(-1, 40) if 0 < h - oy + .5 - i * c < h]
    fine = lambda first, end: [v for i in range(-4, 160) if 0 < (v := first - i * c / 4) < end]
    f = lambda v: f"{v:g}"
    paths = {"lines": "".join(f"M{f(x)} 0V{h}" for x in xs) + "".join(f"M0 {f(y)}H{w}" for y in ys),
             "crosses": "".join(f"M{f(x - 6.5)} {f(y)}h13M{f(x)} {f(y - 6.5)}v13" for x in xs for y in ys)}
    ticks = "".join(f"M{f(x)} {h}v-14" for x in xs) + "".join(f"M0 {f(y)}h14M{w} {f(y)}h-14" for y in ys) + "".join(f"M{f(x)} {h}v-7" for x in fine(xs[0], w)) + "".join(f"M0 {f(y)}h7M{w} {f(y)}h-7" for y in fine(ys[0], h))
    words = "\n".join(f'<path transform="translate({b["x"]:.2f} {b["y"]:.2f})" d="{outline(b["t"], "Archivo", g["weight"], g["size"])}"/>' for b in g["words"])
    part = lambda i, d, v: f'<path id="{i}" d="{d}" stroke="{colour(v)[0]}" stroke-opacity="{colour(v)[1]:g}"/>'
    (OUT / f"ash-survey-grid-{word}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">\n<rect id="ground" width="{w}" height="{h}" fill="{colour(g["page"])[0]}"/>\n<g id="survey-grid" opacity="{g["opacity"]}">\n'
        f'{part("lines", paths["lines"], g["line"])}\n{part("ticks", ticks, g["tick"])}\n{part("crosses", paths["crosses"], g["cross"])}\n<g id="coordinates" fill="{colour(g["ice"])[0]}" fill-opacity="{g["faint"]:g}">\n{words}\n</g>\n</g>\n</svg>\n', encoding="utf-8")
    render(browser, f"ash-survey-grid-{word}", w, h)

# A door into block.js: draw only a part of the block, at any size (window.__part: left, top, width, height on the block, the width in pixels, and how much wider the hairlines)
PART = (("const dpr = density(w, h), W = Math.round(w * dpr), H = Math.round(h * dpr);",
         "const P = window.__part, dpr = P ? P[4] / P[2] : density(w, h), W = P ? P[4] : Math.round(w * dpr), H = P ? Math.round(P[3] * dpr) : Math.round(h * dpr);"),
        ("    gl.viewport(0, 0, W, H); gl.clearColor(0, 0, 0, 0); gl.depthMask(true);",
         "    if (P) { const kx = w / P[2], ky = h / P[3], tx = (w - 2 * P[0]) / P[2] - 1, ty = 1 - (h - 2 * P[1]) / P[3]; for (let i = 0; i < 4; i++) { M[4 * i] = M[4 * i] * kx + M[4 * i + 3] * tx; M[4 * i + 1] = M[4 * i + 1] * ky + M[4 * i + 3] * ty; } }\n"
         "    gl.viewport(0, 0, W, H); gl.clearColor(0, 0, 0, 0); gl.depthMask(true);"),
        # its hairlines are a pixel or so wide; on a larger picture they have to be as many times wider
        ("gl.shaderSource(sh, s);", "gl.shaderSource(sh, s.includes('fwidth(') ? s.replace(/fwidth\\(/g, 'wide(').replace(/(precision highp float;)/, '$1\\nuniform float uWide; float wide(float v){ return uWide*fwidth(v); } vec3 wide(vec3 v){ return uWide*fwidth(v); }') : s);"),
        ("f('uGrow', 0); f('uPart', 0);", "f('uWide', P ? P[5] : 1); f('uGrow', 0); f('uPart', 0);"),
        ("    gl.depthMask(true); gl.bindVertexArray(null);\n", "    gl.depthMask(true); gl.bindVertexArray(null); if (P) { window.__done = canvas.toDataURL(); window.__part = null; }\n"))
BLOCK_ONLY = """html,body,main,.hero{background:none!important}
.block-shot{position:fixed!important;top:0!important;left:0!important;right:auto!important;bottom:auto!important;width:2000px!important;height:1600px!important;max-height:none!important;margin:0!important;aspect-ratio:auto!important}"""
def closeups(browser, mode, word):
    tab = open_page(browser, mode, "index.html", lambda t: patched(t, "assets/js/block.js", *PART), viewport={"width": 1000, "height": 1600}, reduced_motion="reduce")
    tab.add_style_tag(content=BLOCK_ONLY); tab.wait_for_timeout(6000)
    for name, (x, y, w) in DETAILS.items():
        tab.evaluate(f"window.__done = null; window.__part = [{x}, {y}, {w}, {w * 10 / 16}, 3840, {3840 / (1.6 * w) * .8:.2f}]; dispatchEvent(new Event('resize'))")
        tab.wait_for_function("window.__done", timeout=120000)
        im = Image.open(io.BytesIO(base64.b64decode(tab.evaluate("window.__done").split(",")[1]))).convert("RGBA")
        flat = Image.new("RGB", im.size, GROUND[mode]); flat.paste(im, (0, 0), im)
        flat.resize((1920, 1200), Image.LANCZOS).save(OUT / f"ash-closeup-{name}-{word}.png")
    tab.context.close()

with sync_playwright() as p:
    chrome = next((c for c in ("/usr/bin/google-chrome",) if pathlib.Path(c).exists()), None)
    browser = p.chromium.launch(executable_path=chrome)
    if "heroes" in WHAT:
        for mode, word in MODES:
            for key in HEROES: hero(browser, key, mode, word)
    if "grid" in WHAT:
        for mode, word in MODES: grid(browser, mode, word)
    if "patterns" in WHAT:
        for name in ("ash-depth-lines", "ash-depth-lines-reversed", "ash-colours"):
            w, h = (int(v) for v in re.search(r'width="(\d+)" height="(\d+)"', (OUT / f"{name}.svg").read_text()).groups()); render(browser, name, w, h, 3840 / w if "lines" in name else 2)
    browser.close()
    if "close-ups" in WHAT:                                           # the block needs WebGL; without a graphics card this takes a minute or two
        browser = p.chromium.launch(executable_path=chrome, args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        for mode, word in MODES: closeups(browser, mode, word)
        browser.close()
print("assets: done")
