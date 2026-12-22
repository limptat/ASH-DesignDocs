"""Photograph the four product headers for the Login graphics page: designDocs/img/gateway.webp, two by two in order of depth.

Needs Playwright with Chromium (pip install playwright pillow; playwright install chromium). Without it the existing
picture is kept, and a NOTE says when the website has changed since it was taken."""
import hashlib, io, pathlib, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent.parent / "website"
KEEP = HERE / "source" / "assets" / "Imagery"
SHOT, MARK = KEEP / "gateway.webp", KEEP / "gateway.txt"
PAGES = [("arah", 5200), ("airov", 4300), ("seabedai", 7000), ("sgr", 6600)]   # and how long each graphic runs first, in ms
W, H = 1440, 608
files = [*(SITE / f"{k}.html" for k, _ in PAGES), SITE / "assets/css/ash.css", *sorted((SITE / "assets/js").glob("scene-*.js"))]
now = hashlib.sha256(b"".join(f.read_bytes() for f in files)).hexdigest()[:16]
if not SHOT.exists() or not MARK.exists() or MARK.read_text().strip() != now:
    try:
        from PIL import Image
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            still = Image.new("RGB", (W * 3 // 2, H * 3 // 2))
            for i, (key, wait) in enumerate(PAGES):
                page = browser.new_page(viewport={"width": W, "height": 900})
                page.goto((SITE / f"{key}.html").as_uri())
                page.wait_for_timeout(wait)
                shot = Image.open(io.BytesIO(page.screenshot(clip={"x": 0, "y": 0, "width": W, "height": H}))).convert("RGB")
                still.paste(shot.resize((W * 3 // 4, H * 3 // 4), Image.LANCZOS), (i % 2 * W * 3 // 4, i // 2 * H * 3 // 4))
                page.close()
            still.save(SHOT, quality=82, method=6)
            browser.close()
        MARK.write_text(now + "\n")
        print("gateway.webp taken again")
    except Exception as e:
        print(f"NOTE  the website changed, but gateway.webp could not be taken again ({type(e).__name__}): the Login graphics page shows the previous one")
(HERE.parent / "img").mkdir(exist_ok=True)
if SHOT.exists(): shutil.copy(SHOT, HERE.parent / "img" / "gateway.webp")
