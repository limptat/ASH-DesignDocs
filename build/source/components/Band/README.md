# Band

One product as one full-width link: its login graphic, its logo and one line about it. The gateway is four bands, stacked in order of depth.

## When to use

Only on the gateway, one per product. The order is the depth each product works at, so a new product goes where it belongs in that order, not at the end. For a list of anything else, use **Panel**.

## Markup

```html
<nav class="grid flex-1 auto-rows-fr grid-cols-2 lg:grid-cols-1" aria-label="ASH products">
  <a class="band band-seabed px-5 sm:px-10 lg:px-14 xl:px-20" data-color-mode="dark" href="…the product's login page…">
    <!-- The ground, cut to a wave at the top, and the login graphic on it -->
    <span class="band-view" aria-hidden="true">
      <span class="scene scene-seabedai">…</span>
    </span>
    <span class="band-body">
      <span class="band-logo"><img src="/img/seabedai-logo-reversed.svg" alt="SeabedAI"></span>
      <span class="band-about"><span>Seabed intelligence</span> <span>from every survey line.</span></span>
      <span class="sr-only">Sign in</span>
      <span class="band-go"><svg …>…</svg></span>
    </span>
  </a>
</nav>
```

Put `data-color-mode="dark"` on the two deep bands. The first two take the page's light mode.

## Depths

| Class | Product | Ground | Logo file | Logo height |
| --- | --- | --- | --- | --- |
| `band-road` | ARAH | `color-road` | `arah-logo` | 38px |
| `band-water` | AIROV | `color-water` | `airov-logo` | 22px |
| `band-seabed` | SeabedAI | `color-seabed` | `seabedai-logo-reversed` | 25px |
| `band-subsurface` | Smart GeoRisk | `color-subsurface` | `sgr-logo-reversed` | 44px |

The logos have different shapes, so each depth sets its own height in `--logo` to make them look the same size (80% of it on phones, below 640px). Never give them all one height: AIROV, the widest, would look much bigger than the rest.

## Look

**From 1024px wide**, four full-width rows. The words sit on the right, in a column of the same width on every band, so the four logos line up on their left edge; the login graphic is on the left and fades out before the logo. A row is at least 140px tall.

**Below 1024px**, two rows of two: ARAH and AIROV, then SeabedAI and Smart GeoRisk. The graphic fills the tile and fades out above the words, which sit at the bottom: the logo, then the line. A tile is at least 240px tall (216px on a phone held sideways). One curve cuts the second row, half of it on each tile.

At every size the four share the height of the window equally.

The line of text is always two rows, one `<span>` each, broken where the sentence pauses. It scales with the window (`--about`): 13 to 14px on a phone, up to 17px on a tablet, then 16px at 1024px to 18px at 1920px.

## States

- **At rest** a band shows only its logo and its line. There is no button and no arrow.
- **Hover, focus and tap**: the ground lifts one step (350ms) and the arrow fades in, in a filled circle in the ASH logo's colours: white on `color-sea` for the two light bands, `color-signature` on `color-electric` for the two dark ones. It sits at the end of the line, or beside the logo in a tile. Its place is always kept, so nothing moves.
- **Focus** also shows a 2px `color-electric` outline around the logo and text, 8px out.

## The consumer provides

The link, the logo with the product's name as its `alt`, and one line of up to about 50 characters: the first sentence of the product's login page, with its full stop. Keep the hidden *Sign in*: it tells screen readers where the link leads. The whole band is the link, so nothing inside it can be a button or another link.

Contrast: all text on the bands is at least 7:1.
