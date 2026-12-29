# Building ASH Design Docs

ded for ASH is a **corporate identity**. ASH is a company, not a product: no tokens, components or code here. Each solution has its own ded, and the overview links to them.

```bash
pip install markdown                      # once
python3 designDocs/build/build.py         # the website folder is found next to designDocs
```

| To change | Edit |
| --- | --- |
| The words | `source/guidelines.md`. `## Page {#id Group}` starts a page and its first line is the intro; `### ` starts a section; `{{name}}` puts in a picture or table |
| A picture, a table or an example | `visuals.py`: the function with that name |
| A colour, its CMYK or what it is for | `BRAND` and `NEUTRAL` at the top of `visuals.py`. The swatches, the pairs, `ash-colours.svg` and `guidelines.md` follow |
| The address, the email or the tagline | `ADDRESS`, `EMAIL` and `TAGLINE` in `visuals.py`, and the footer of the website |
| A solution, its line or the link to its Design Docs | `PLATFORMS` in `visuals.py`; the field it works in is `FIELD` |
| The overview or the downloads | `build_docs.py`. Every file on the Downloads page gets the same row: SVG, PNG, open |
| The logo | `website/assets/img/ash-logo.svg` and `-reversed.svg`. `build_logos.py` makes every other version and the PNGs (Node and npm needed) |
| An icon on the Graphics page | `source/icons.txt`: a name and its Lucide drawing on each line |
| The look of these pages | `docs.css`, `docs.js` |

**When the website changes.** The logos, the fonts and the still of the block are copied from the website on every build. The large block, the close-ups and the pictures of pages are not: run `python3 designDocs/build/build_pictures.py` first (Playwright and Pillow needed), then build.

**When a solution's hero, the survey grid, the block or the depth lines change.** Run `python3 designDocs/build/build_assets.py` before you build. It makes the files that only the Downloads page has: the four heroes and the survey grid as SVG and PNG, the close-ups as large PNGs, and a PNG of the depth lines and the colour sheet. `hero-svg.js` draws the heroes' SVGs from the website's own pages. It says so when a script it relies on has changed (also needs fonttools, brotli and uharfbuzz).

`build.py` runs `build_logos.py` and `build_docs.py`. It prints a `NOTE` when a file is missing, a picture isn't used, or a pair of colours is too hard to read.

**Publish.** Republish the changed files to the designDocs artifact at the same paths. It can't hold a `.zip`: there, the page makes the brand kit in the browser from the same files.
