# Imagery

- `gateway.webp`: a still of the four product headers (2160 × 912), two by two in order of depth, with their login graphics. Shown on **Login graphics** only. `build_gateway.py` takes it again when the website changes.

The website's own pictures are stills too, and its build scripts make them: `menu-*.webp` for the Products menu and `block-home*.webp`, which stand in for the hero's 3D block where WebGL 2 is missing. The login graphics are inline SVG in the product pages and two canvases, moved by `scene-*.js`. If the website gets image files that others can use, list them in `IMAGERY` in `build_docs.py` and describe each one here: what it shows, which grounds it is for and where it is used.
