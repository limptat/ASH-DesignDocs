# Band

One product as one full-width link: its logo, one line about it and Sign in. The gateway is four bands, stacked in order of depth.

## When to use

Only on the gateway, one per product. The order is the depth each product works at, so a new product goes where it belongs in the cross-section, not at the end. For a list of anything else, use **Panel**.

## Markup

```html
<nav class="flex flex-1 flex-col" aria-label="ASH products">
  <a class="band band-seabed px-5 sm:px-10 lg:px-14 xl:px-20" href="…the product's login page…">
    <!-- The wavy top edge; the first band has none -->
    <svg class="band-edge" viewBox="0 0 1440 40" preserveAspectRatio="none" aria-hidden="true"><path d="…"/></svg>
    <span class="band-ground"></span>
    <!-- The picture: one .scene per band -->
    <svg class="scene scene-fade" viewBox="0 0 820 200" preserveAspectRatio="xMaxYMax meet" aria-hidden="true">…</svg>
    <span class="band-body">
      <span class="band-logo"><img src="/img/seabedai-logo-reversed.svg" alt="SeabedAI"></span>
      <span class="band-text">
        <span class="band-about">Seabed survey interpretation</span>
        <span class="band-go">Sign in <svg …>…</svg></span>
      </span>
    </span>
  </a>
</nav>
```

## Depths

| Class | Product | Ground | Logo file | Logo height |
| --- | --- | --- | --- | --- |
| `band-road` | ARAH | `color-road` | `arah-logo` by day, `arah-logo-reversed` at night | 56px |
| `band-water` | AIROV | `color-water` | `airov-logo` by day, `airov-logo-reversed` at night | 32px |
| `band-seabed` | SeabedAI | `color-seabed` | `seabedai-logo-reversed` in both modes | 36px |
| `band-subsurface` | Smart GeoRisk | `color-subsurface` | `sgr-logo-reversed` in both modes | 64px |

The logos have different shapes, so each depth sets its own height in `--logo` to make them look the same size (78% of it below 1024px). Never give them all one height: AIROV, the widest, would look much bigger than the rest.

## Look

The body sits on the right, 500px wide from 1024px, so the four logos line up on their left edge; the picture is on the left. Below 1024px the logo moves above its line of text. A band is at least 140px tall (168px below 1024px), and the four share the height of the window equally.

## States

- **Hover and focus**: the ground lifts one step, *Sign in* gets an underline and its arrow moves 6px. The ground and its edge change together, in 350ms.
- **Focus**: a 2px outline around the logo and text, 8px out: `color-electric` on the road and the water, `#00CCFF` on the two dark bands.

## The consumer provides

The link, the logo with the product's name as its `alt`, and one line of up to about 45 characters. The whole band is the link, so nothing inside it can be a button or another link.

Contrast: all text on the bands is at least 7:1 in both modes.
