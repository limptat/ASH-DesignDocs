# Band

The header of a product page: the ground of the product's own depth, its login graphic, its logo, one line about it and the button to its login page.

## When to use

At the top of a product page, once. For a list of products use the Products menu or the block on the home page; for anything else, use **Panel**.

## Markup

```html
<section class="band band-seabed" data-color-mode="dark" aria-label="SeabedAI">
  <!-- The ground and the login graphic on it -->
  <span class="band-view" aria-hidden="true">
    <span class="scene scene-seabedai">…</span>
  </span>
  <div class="band-body">
    <h1 class="band-logo"><img src="/img/seabedai-logo-reversed.svg" alt="SeabedAI"></h1>
    <p class="band-about"><span>Seabed intelligence</span> <span>from every survey line.</span></p>
    <a class="btn btn-lg btn-depth" href="…the product's login page…">Sign in to SeabedAI</a>
  </div>
</section>
```

Put `data-color-mode="dark"` on the two deep ones. The first two follow the page: place both logos and swap them with `.logo-for-light` and `.logo-for-dark`.

## Depths

| Class | Product | Ground | Logo file | Logo height |
| --- | --- | --- | --- | --- |
| `band-road` | ARAH | `color-road` | `arah-logo`, `arah-logo-reversed` | 38px |
| `band-water` | AIROV | `color-water` | `airov-logo`, `airov-logo-reversed` | 22px |
| `band-seabed` | SeabedAI | `color-seabed` | `seabedai-logo-reversed` | 25px |
| `band-subsurface` | Smart GeoRisk | `color-subsurface` | `sgr-logo-reversed` | 44px |

The logos have different shapes, so each depth sets its own height in `--logo` to make them look the same size. The header shows them at 170% of it, 125% below 1024px. Never give them all one height: AIROV, the widest, would look much bigger than the rest.

## Look

**From 1024px wide** the words sit on the right, in a column of the same width on every page, so the four logos start on the same line; the login graphic is on the left and fades out before the logo.

**Below 1024px** the graphic fills the header and fades out above the words, which sit at the bottom: the logo, the line, then the button. The header is never under 448px tall, so the graphic still shows on a phone held sideways.

It starts at the top of the page, behind the site header (`--header`), and the next section laps over it with a soft wave.

The line of text is always two rows, one `<span>` each, broken where the sentence pauses. It scales with the window (`--about`): 20px on a phone to 24px on a large screen.

## States

- The button is the only control. `btn-depth` takes the ASH logo's colours: white on `color-sea` by day, `color-signature` on `color-electric` on dark ground. Hover lifts it one step.
- **Focus** shows a 2px outline in the header's own text colour.

## The consumer provides

The product's logo with its name as the `alt`, one line of up to about 50 characters (the first sentence of the product's login page, with its full stop), and the address of its login page.

Contrast: all text is at least 7:1.
