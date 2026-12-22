"""Make every logo file the Logo page offers, from the website's own logo SVGs, as SVG and PNG.

From website/assets/img (ash-logo.svg, ash-logo-reversed.svg):
- the letters alone, without the full name, for small sizes (colour, reversed, black and white)
- the logo in one colour: black and white
- site icon / profile picture: the letters centred on a transparent square, in the same four colourways as the logo
  (colour, reversed, black, white). ASH has no symbol yet; when it has one, use it here.
- favicon: the website's favicon as it is, the letters on a Signature Blue tile
- a PNG of every ASH file (logos 1648px wide, letters 1024px wide, icons 1024 x 1024), all transparent

Writes designDocs/img/. PNGs are rendered with resvg (Node; npm installs it in a temporary folder). If Node
or npm is missing, the existing PNGs are kept, and a NOTE says when one no longer matches its SVG.
"""
import hashlib, json, pathlib, re, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
PLATFORM = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent.parent / "website"
SRC = PLATFORM / "assets" / "img"
OUT = HERE.parent / "img"
MANIFEST = HERE / "source" / "assets" / "Logos" / "png-sources.json"   # which SVG each PNG was made from
OUT.mkdir(exist_ok=True)

MONO_BLACK = "#181818"    # one-colour logo on light grounds
MONO_WHITE = "#FFFFFF"    # one-colour logo on dark grounds

def clean(svg):
    """The website file without metadata, so derived files stay small."""
    svg = re.sub(r"<metadata>.*?</metadata>\s*", "", svg, flags=re.S)
    return re.sub(r'\s+xmlns:c2pa="[^"]*"', "", svg)

def mono(svg, colour):
    """The logo in one colour. The colour logo is drawn as separate shapes that meet edge to edge; in one colour,
    browsers and resvg would show a faint line along every join, so the shapes become one path. Shapes with their
    own fill-rule (letters with holes, like the O and R) stay apart: they don't touch the others."""
    svg = re.sub(r'fill="#[0-9A-Fa-f]{3,8}"', f'fill="{colour}"', svg)
    shape = re.compile(r'(\s*)<path d="([^"]+)" fill="' + re.escape(colour) + r'"\s*/>')
    found = shape.findall(svg)
    if len(found) < 2: return svg
    one = '<path d="' + " ".join(d for _, d in found) + f'" fill="{colour}"/>'
    first = [True]
    def put(m):                                  # the joined path where the first shape was, the others removed
        if not first[0]: return ""
        first[0] = False
        return m.group(1) + one
    return shape.sub(put, svg)

def inner(svg):
    """The drawing inside an <svg> element, and its viewBox."""
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    body = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1).strip()
    return body, vb

def letters(logo_svg):
    """The three joined letters: the logo's first shape, without the descriptor beside it."""
    d = re.search(r'<path d="(M100\.415 0[^"]+)" fill="(#[0-9A-Fa-f]{6})"', logo_svg)
    if not d: sys.exit("build_logos.py: the letters are no longer the first shape in ash-logo.svg; update letters()")
    return ('<svg width="104" height="32" viewBox="0 0 104.155 31.3" fill="none" xmlns="http://www.w3.org/2000/svg">\n'
            f'<path d="{d.group(1)}" fill="{d.group(2)}"/>\n</svg>\n')

def icon(letters_svg):
    """The letters centred on a transparent 512 x 512 square, 68% of its width, so a circle or rounded mask never cuts them."""
    body, (_, _, w, h) = inner(letters_svg)
    k = 512 * 0.68 / w
    x, y = (512 - w * k) / 2, (512 - h * k) / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512" fill="none">'
            f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.4f})">{body}</g></svg>\n')

logo = clean((SRC / "ash-logo.svg").read_text())
logo_rev = clean((SRC / "ash-logo-reversed.svg").read_text())
mark, mark_rev = letters(logo), letters(logo_rev)

MADE = {
    "ash-logo-black.svg": mono(logo, MONO_BLACK),
    "ash-logo-white.svg": mono(logo, MONO_WHITE),
    "ash-letters.svg": mark,
    "ash-letters-reversed.svg": mark_rev,
    "ash-letters-black.svg": mono(mark, MONO_BLACK),
    "ash-letters-white.svg": mono(mark, MONO_WHITE),
    "ash-icon.svg": icon(mark),
    "ash-icon-reversed.svg": icon(mark_rev),
    "ash-icon-black.svg": icon(mono(mark, MONO_BLACK)),
    "ash-icon-white.svg": icon(mono(mark, MONO_WHITE)),
    "favicon.svg": clean((SRC / "favicon.svg").read_text()),
}
for name, svg in MADE.items():
    (OUT / name).write_text(svg)

# Files this script made before and no longer does
RETIRED = []
for base in RETIRED:
    for f in (OUT / f"{base}.svg", OUT / f"{base}.png"):
        if f.exists():
            try: f.unlink(); print(f"logos: removed img/{f.name}")
            except OSError: print(f"NOTE  img/{f.name} is no longer used: delete it")

# PNG of every logo file: (svg, png, width in px)
PNG = [("ash-logo.svg", 1648), ("ash-logo-reversed.svg", 1648), ("ash-logo-black.svg", 1648), ("ash-logo-white.svg", 1648),
       ("ash-letters.svg", 1024), ("ash-letters-reversed.svg", 1024), ("ash-letters-black.svg", 1024), ("ash-letters-white.svg", 1024),
       ("ash-icon.svg", 1024), ("ash-icon-reversed.svg", 1024), ("ash-icon-black.svg", 1024), ("ash-icon-white.svg", 1024), ("favicon.svg", 512)]
def svg_text(name):
    return MADE[name] if name in MADE else clean((SRC / name).read_text())
def digest(name, width):
    return hashlib.sha256((svg_text(name) + str(width)).encode()).hexdigest()[:16]

manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
todo = [(n, w) for n, w in PNG if manifest.get(n) != digest(n, w) or not (OUT / n.replace(".svg", ".png")).exists()]
if not todo:
    print(f"logos: {len(MADE)} variants, PNGs up to date"); sys.exit(0)

npm = shutil.which("npm"); node = shutil.which("node")
if not (npm and node):
    for n, _ in todo: print(f"NOTE  img/{n.replace('.svg', '.png')} doesn't match its SVG any more: install Node to render it")
    sys.exit(0)
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    (tmp / "package.json").write_text(json.dumps({"private": True}))
    r = subprocess.run([npm, "install", "--silent", "--no-audit", "--no-fund", "@resvg/resvg-js@2"], cwd=tmp, capture_output=True, text=True)
    if r.returncode != 0:
        print("WARNING: could not install resvg; kept the existing PNGs.\n" + r.stderr[-400:]); sys.exit(0)
    jobs = []
    for n, w in todo:
        (tmp / n).write_text(svg_text(n))
        jobs.append({"svg": str(tmp / n), "png": str(OUT / n.replace(".svg", ".png")), "width": w})
    (tmp / "jobs.json").write_text(json.dumps(jobs))
    (tmp / "render.js").write_text(
        "const fs = require('fs'); const { Resvg } = require('@resvg/resvg-js');\n"
        "for (const j of JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))) {\n"
        "  const png = new Resvg(fs.readFileSync(j.svg, 'utf8'), { fitTo: { mode: 'width', value: j.width } }).render().asPng();\n"
        "  fs.writeFileSync(j.png, png);\n}\n")
    r = subprocess.run([node, "render.js", "jobs.json"], cwd=tmp, capture_output=True, text=True)
    if r.returncode != 0:
        print("WARNING: resvg failed; kept the existing PNGs.\n" + r.stderr[-400:]); sys.exit(0)
for n, w in todo: manifest[n] = digest(n, w)
MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
print(f"logos: {len(MADE)} variants, rendered {len(todo)} PNG{'s' if len(todo) != 1 else ''}")
