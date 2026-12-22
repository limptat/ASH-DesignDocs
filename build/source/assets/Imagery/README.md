# Imagery

- `gateway.webp`: a still of the gateway (1440 × 900 at 1.5×), with the four login graphics. Shown on **Login graphics** only. `build_gateway.py` takes it again when the website changes.

The website itself has no image files besides the logos: the login graphics are inline SVG in `website/index.html` and two canvases, moved by `scene-*.js`. If the website gets image files, list them in `IMAGERY` in `build_docs.py` and describe each one here: what it shows, which grounds it is for and where it is used.
