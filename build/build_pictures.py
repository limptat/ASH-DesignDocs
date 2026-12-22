"""Take the pictures of these docs from the website. Run it by hand after the block or the look of a page has changed:

    python3 designDocs/build/build_pictures.py            # everything
    python3 designDocs/build/build_pictures.py pages      # only the pictures of pages
    python3 designDocs/build/build_pictures.py block      # only the block and its close-ups

Writes img/ash-block-day.png and -night.png (2400 x 1920, transparent), img/detail-*.webp (one close-up for each depth,
day and night) and img/site-*.webp (the home page and a platform page). Needs Playwright with Chromium and Pillow
(pip install playwright pillow, playwright install chromium). Without a graphics card it takes a few minutes.
"""
import functools, http.server, io, pathlib, sys, threading
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent.parent / "website"
OUT = HERE.parent / "img"
WHAT = sys.argv[1] if len(sys.argv) > 1 else "all"
GROUND = {"light": "#f4f8fa", "dark": "#020a1c"}
# The close-ups: left, top and width on a picture of the block 2000 wide; they are 16 to 10
DETAILS = {"land": (500, 236, 480), "water": (1110, 330, 400), "seabed": (980, 690, 380), "ground": (222, 600, 340)}
PAGES = {"home": "index.html", "platform": "seabedai.html"}

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=server.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{server.server_address[1]}/"
ONLY_THE_BLOCK = """html,body,main,.hero{background:none!important}
.site-header,.hero-words,.hero-grid,.sheet,.site-footer,.block-mark,.block-tools,.compass,.block-hold,.sr-only{visibility:hidden!important}
.block-shot{position:fixed!important;top:0!important;left:var(--off,0px)!important;right:auto!important;bottom:auto!important;width:2000px!important;height:1600px!important;max-height:none!important;margin:0!important;aspect-ratio:auto!important;z-index:99}"""

def open_page(browser, mode, page, **options):
    context = browser.new_context(**options)
    tab = context.new_page(); tab.goto(f"{URL}{page}#{mode}")            # every visit opens in light; a link with #dark opens it in dark
    if tab.evaluate("document.documentElement.dataset.colorMode") != mode: sys.exit(f"build_pictures.py: {page} did not open in {mode}")
    return tab

def block(browser, mode):
    """The block in two halves: below 1024px wide the page draws it in one piece, and a half is 1000 wide."""
    for _ in range(4):
        tab = open_page(browser, mode, "index.html", viewport={"width": 1000, "height": 1600}, device_scale_factor=1.6, reduced_motion="reduce")
        tab.add_style_tag(content=ONLY_THE_BLOCK); tab.wait_for_timeout(4000)
        tab.evaluate("dispatchEvent(new Event('resize'))"); tab.wait_for_timeout(16000)
        w, h = tab.evaluate("(() => { const c = document.querySelector('.block-shot canvas'); return [c.width, c.height]; })()")
        if w > 2800 and abs(w / h - 1.25) < .01: break                 # it has drawn the block at its full size
        tab.context.close()
    whole = Image.new("RGBA", (3200, 2560))
    for i in range(2):
        tab.evaluate(f"document.documentElement.style.setProperty('--off','{-1000 * i}px')"); tab.wait_for_timeout(3000)
        whole.paste(Image.open(io.BytesIO(tab.screenshot(omit_background=True, timeout=120000))), (1600 * i, 0))
    tab.context.close()
    return whole

with sync_playwright() as p:
    chrome = next((c for c in ("/usr/bin/google-chrome",) if pathlib.Path(c).exists()), None)
    browser = p.chromium.launch(executable_path=chrome, args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    plain = p.chromium.launch(executable_path=chrome)      # the software graphics that the 3D block needs draw specks on a flat drawing
    for mode, end in (("light", ""), ("dark", "-dark")):
        if WHAT in ("all", "block"):
            whole = block(browser, mode)
            whole.resize((2400, 1920), Image.LANCZOS).save(OUT / f"ash-block-{'day' if mode == 'light' else 'night'}.png")
            flat = Image.new("RGB", whole.size, GROUND[mode]); flat.paste(whole, (0, 0), whole)
            for name, (x, y, w) in DETAILS.items():
                box = [round(v * 1.6) for v in (x, y, x + w, y + w * 10 / 16)]
                flat.crop(box).resize((960, 600), Image.LANCZOS).save(OUT / f"detail-{name}{end}.webp", quality=84, method=6)
        if WHAT in ("all", "pages"):
            for name, page in PAGES.items():
                tab = open_page(browser if name == "home" else plain, mode, page, viewport={"width": 1440, "height": 900}, device_scale_factor=1.25)
                tab.wait_for_timeout(9000)
                Image.open(io.BytesIO(tab.screenshot(timeout=120000))).convert("RGB").save(OUT / f"site-{name}{end}.webp", quality=84, method=6)
                tab.context.close()
    browser.close(); plain.close()
print("pictures: done")
