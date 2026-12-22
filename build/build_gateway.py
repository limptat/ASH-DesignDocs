"""Photograph the gateway for the Login graphics page: designDocs/img/gateway.webp, a still of website/login.html.

Needs Playwright with Chromium (pip install playwright pillow; playwright install chromium). Without it the existing
picture is kept, and a NOTE says when the website has changed since it was taken."""
import hashlib, io, pathlib, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent.parent / "website"
KEEP = HERE / "source" / "assets" / "Imagery"
SHOT, MARK = KEEP / "gateway.webp", KEEP / "gateway.txt"
files = [SITE / "login.html", SITE / "assets/css/ash.css", *sorted((SITE / "assets/js").glob("scene-*.js"))]
now = hashlib.sha256(b"".join(f.read_bytes() for f in files)).hexdigest()[:16]
if not SHOT.exists() or not MARK.exists() or MARK.read_text().strip() != now:
    try:
        from PIL import Image
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1.5)
            page.goto((SITE / "login.html").as_uri())
            page.wait_for_timeout(7200)   # a route drawn, a ship pinged, a scan stopped, a structure built
            Image.open(io.BytesIO(page.screenshot())).convert("RGB").save(SHOT, quality=82, method=6)
            browser.close()
        MARK.write_text(now + "\n")
        print("gateway.webp taken again")
    except Exception as e:
        print(f"NOTE  the website changed, but gateway.webp could not be taken again ({type(e).__name__}): the Login graphics page shows the previous one")
(HERE.parent / "img").mkdir(exist_ok=True)
if SHOT.exists(): shutil.copy(SHOT, HERE.parent / "img" / "gateway.webp")
