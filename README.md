# ASH Design Docs

The corporate identity of **ASH**, the Advanced Surveillance Hub: logo, colour, typography, graphics and writing, and how they look on cards, letters, slides, the website and social profiles.

ASH is a company, not a product, so there are no design tokens, components or code here. Those belong to the four solutions, and each has its own Design Docs. The overview links to all four.

## Put it online

The site is static: upload everything except `build/` to any web host. `index.html` is the home page.

## What's here

```
designDocs/
├─ index.html          the site
├─ ash-brand-kit.zip   every logo, the colours, the fonts, the pictures, the backgrounds, the solution heroes and the guidelines in one file
├─ guidelines.md       the guidelines as plain text
├─ fonts/              Archivo and JetBrains Mono (SIL Open Font License)
├─ img/                the ASH logo, letters and icon (SVG and PNG), the colour sheet, the block, its close-ups, the depth lines,
│                       the survey grid, the heroes of the four solutions, pictures of the website, and the solution logos these pages show
└─ build/              the scripts and the text that make everything above (see build/README.md). Leave it out of the upload.
```

Everything outside `build/` is generated, last on 24 December 2026. To change it, edit the text or the pictures in `build/` and rebuild. Don't edit the generated files by hand.
