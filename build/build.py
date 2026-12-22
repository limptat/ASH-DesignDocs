"""Rebuild ASH Design Docs, the corporate identity of ASH.

    python3 designDocs/build/build.py              # website is the folder next to designDocs
    python3 designDocs/build/build.py /path/to/website

Needs Python 3.10+ with markdown (pip install markdown), and Node with npm when a logo has changed.
The pictures of the website are taken separately: see build_pictures.py.
"""
import pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
PLATFORM = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent.parent / "website"
if not (PLATFORM / "src" / "styles.css").exists():
    sys.exit(f"No website/src/styles.css at {PLATFORM}. Pass the website folder: build.py /path/to/website")

for step in ("build_logos.py", "build_docs.py"):
    print(f"── {step}")
    subprocess.run([sys.executable, str(HERE / step), str(PLATFORM)], check=True)
print("Done. Open designDocs/index.html to check, then publish the changed files.")
