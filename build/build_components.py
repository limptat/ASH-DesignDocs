"""Writes project/components/<Comp>/README.md and preview.html for the ASH design system.
Markup and icons follow the website prototype pages. Edit the components here, then run build.py."""
import shutil, pathlib, sys, textwrap

ROOT = pathlib.Path(__file__).resolve().parent / "source" / "components"

def icon(body, sw="2", fill=False, cls=""):
    c = f' class="{cls}"' if cls else ""
    if fill:
        return f'<svg{c} viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{body}</svg>'
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

COPY = icon('<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>')
EYE = icon('<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>')
PLAY = icon('<path d="M8 5.5v13a1 1 0 0 0 1.5.86l11-6.5a1 1 0 0 0 0-1.72l-11-6.5A1 1 0 0 0 8 5.5Z"/>', fill=True)
SUN = icon('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>')
MOON = icon('<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>')
CHEVRON = icon('<path d="m6 9 6 6 6-6"/>', cls="chevron")
LOGOUT = icon('<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/>')
INFO = icon('<path d="M12 16v-4M12 8h.01"/><circle cx="12" cy="12" r="10"/>')
ARROW = icon('<path d="M5 12h14M13 6l6 6-6 6"/>')
TICK = icon('<path d="M20 6 9 17l-5-5"/>')
ALERT = icon('<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>')

# The previews use the icons the way website's pages do: sized with utilities
def sized(svg, cls): return svg.replace("<svg ", f'<svg class="{cls}" ', 1)
COPY4, EYE4, SUN4, MOON4, LOGOUT4 = (sized(x, "size-4") for x in (COPY, EYE, SUN, MOON, LOGOUT))
PLAY5 = sized(PLAY, "size-5")
ARROW5 = sized(ARROW, "size-5")
ALERT4 = sized(ALERT, "size-4 shrink-0")
CHEVRON_UI = CHEVRON.replace('class="chevron"', 'class="chevron size-4 shrink-0 text-ice/50 transition-transform"')

def page(group, height, title, body, script=""):
    s = f"<script>\n{textwrap.dedent(script).strip()}\n</script>\n" if script else ""
    return (f'<!-- @dsCard group="{group}" height={height} -->\n<!doctype html>\n<html lang="en">\n'
            f'<head><meta charset="utf-8"><title>{title} — preview</title></head>\n<body>\n'
            f'{textwrap.dedent(body).strip()}\n{s}</body>\n</html>\n')

C = {}

# ── Band: ASH's own component, one product as one link ──
GO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def band(depth, file, name, about, dark):
    mode = "dark" if dark else "light"   # the gateway has one look, so a preview keeps it in both modes of these docs
    return (f'<a class="band band-{depth} px-5 sm:px-10" data-color-mode="{mode}" href="#c-band"><span class="band-view" aria-hidden="true"></span><span class="band-body">'
            f'<span class="band-logo"><img src="img/{file}.svg" alt="{name}"></span><span class="band-about"><span>{about[0]}</span> <span>{about[1]}</span></span>'
            f'<span class="sr-only">Sign in</span><span class="band-go">{GO}</span></span></a>')
C["Band"] = (page("Gateway", 620, "Product band", f"""
<div class="grid auto-rows-fr grid-cols-2 overflow-hidden lg:grid-cols-1">
  {band("road", "arah-logo", "ARAH", ("Road navigation", "and live traffic."), False)}
  {band("water", "airov-logo", "AIROV", ("Run offshore missions", "from shore."), False)}
  {band("seabed", "seabedai-logo-reversed", "SeabedAI", ("Seabed intelligence", "from every survey line."), True)}
  {band("subsurface", "sgr-logo-reversed", "Smart GeoRisk", ("Offshore geohazard risk", "in one GIS-native platform."), True)}
</div>
"""), """# Band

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
""")

# ── Button ──────────────────────────────────────────────────────────────────
C["Button"] = (page("Actions", 196, "Button", f"""
<div class="ds-stage ds-col">
  <div class="ds-row">
    <button type="button" class="btn btn-primary btn-lg">{ARROW5}Open ARAH</button>
    <button type="button" class="btn btn-primary">Request access</button>
    <button type="button" class="btn btn-secondary">Keep access</button>
    <button type="button" class="btn btn-ghost">Cancel</button>
    <button type="button" class="btn btn-danger">Remove access</button>
  </div>
  <div class="ds-row">
    <button type="button" class="btn btn-secondary btn-sm">Edit</button>
    <button type="button" class="btn btn-ghost btn-sm aria-pressed:bg-ice/10 aria-pressed:text-ice" aria-pressed="true">Waiting</button>
    <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy request ID" data-tip="Copy request ID">{COPY4}</button>
    <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Show API key" data-tip="Show key">{EYE4}</button>
    <button type="button" class="btn btn-primary" disabled>Send request</button>
  </div>
</div>
"""), """# Button

Buttons start, confirm and cancel things; `.btn` plus one colour variant and, if needed, a size.

## When to use

- **`btn-primary`** (Sea Blue, white label): the one action the view is for. One per view.
- **`btn-secondary`**: the other choices beside it, and the safe choice in a confirmation ("Keep access").
- **`btn-ghost`**: quiet actions in toolbars, panels and value boxes (Copy, Show, Cancel).
- **`btn-danger`**: actions that delete or withdraw something ("Remove access"). Always behind a confirmation dialog.
- Sizes: default 40px (`size-control`); `btn-sm` 32px for dense toolbars; `btn-lg` 48px only for the main action of an empty state. `btn-icon` makes it square.

## Markup

```html
<button type="button" class="btn btn-primary btn-lg">
  <svg class="size-5" viewBox="0 0 24 24" …>…</svg>
  Open ARAH
</button>
<button type="button" class="btn btn-secondary">Keep access</button>
<button type="button" class="btn btn-danger">Remove access</button>

<!-- Icon only: aria-label and a tooltip with the same words -->
<button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy request ID" data-tip="Copy request ID">
  <svg class="size-4" …>…</svg>
</button>
```

## The consumer provides

A verb-first label in sentence case, an optional 16px icon (20px in `btn-lg`) before it, and `type="button"` unless it submits a form. Icon-only buttons need `aria-label` and `data-tip`. Toggle-style ghost buttons use `aria-pressed`; add `aria-pressed:bg-ice/10 aria-pressed:text-ice` for the pressed look.

## States

Hover raises the fill one step; primary goes to `#0A78F2`, pressed `#0560C9`. Keyboard focus: 2px `color-electric` outline, 2px offset. Disabled: 50% opacity, not-allowed cursor, no tooltip.

## Don't

- Don't put two primary buttons in one view, or a primary button inside a dialog that destroys something (use `btn-danger`).
- Don't use `btn-danger` as a red "primary": it is for stop and delete only.

Contrast: the white label on `#0A78F2` (hover) is 4.22:1, just under 4.5:1. That is the source value, kept; the resting state is 4.98:1.
""")

# ── Panel ───────────────────────────────────────────────────────────────────
C["Panel"] = (page("Surfaces", 236, "Panel", """
<div class="ds-stage ds-col">
  <ol class="grid gap-3 sm:grid-cols-2" aria-label="How to get in">
    <li class="panel p-5">
      <span class="grid size-8 place-items-center rounded-full border border-electric/40 font-mono text-sm text-electric">1</span>
      <h2 class="mt-4 text-base font-semibold">Choose a product</h2>
      <p class="mt-1 text-sm leading-relaxed text-ice/60">Each product has its own login page.</p>
    </li>
    <li class="panel p-5">
      <span class="grid size-8 place-items-center rounded-full border border-electric/40 font-mono text-sm text-electric">2</span>
      <h2 class="mt-4 text-base font-semibold">Sign in</h2>
      <p class="mt-1 text-sm leading-relaxed text-ice/60">Use the username and password from your administrator.</p>
    </li>
  </ol>
  <dl class="grid grid-cols-2 gap-3 sm:grid-cols-4">
    <div class="panel px-4 py-3"><dt class="eyebrow-stat">Products</dt><dd class="mt-1 font-mono text-lg text-electric light:text-signature">4</dd></div>
    <div class="panel px-4 py-3"><dt class="eyebrow-stat">People</dt><dd class="mt-1 font-mono text-lg text-electric light:text-signature">128</dd></div>
    <div class="panel px-4 py-3"><dt class="eyebrow-stat">Requests</dt><dd class="mt-1 font-mono text-lg text-electric light:text-signature">6</dd></div>
    <div class="panel px-4 py-3"><dt class="eyebrow-stat">Waiting</dt><dd class="mt-1 font-mono text-lg text-electric light:text-signature">2</dd></div>
  </dl>
</div>
"""), """# Panel

The basic container: a `color-trench` card with a 7% `color-ice` hairline and `radius-2xl` corners.

## When to use

Group one topic on a page: a step, a settings block, a person's details, a list of requests. Panels sit on `color-abyss`. Don't nest panels; inside a panel, separate parts with a 1px `color-ice` 7–8% rule.

## Markup

```html
<section class="panel p-5">
  <h2 class="panel-title">Choose a product</h2>
  <p class="mt-1 text-sm leading-relaxed text-ice/60">Each product has its own login page.</p>
</section>

<!-- Stat tiles: a small label (.eyebrow-stat) over a value in the logo colours -->
<dl class="grid grid-cols-2 gap-3 sm:grid-cols-4">
  <div class="panel px-4 py-3">
    <dt class="eyebrow-stat">Products</dt>
    <dd class="mt-1 font-mono text-lg text-electric light:text-signature">4</dd>
  </div>
</dl>
```

## The consumer provides

Padding (`p-5`, 20px, is standard; `p-4` in tight side panels), a `.panel-title` heading (16px, 600) and the content. Secondary text inside is `color-ice` at 60–65%.

## Modes

Dark: border only, no shadow. Light: a 10% border and the faint `shadow-panel`.
""")

# ── Field ───────────────────────────────────────────────────────────────────
C["Field"] = (page("Forms", 268, "Field", f"""
<div class="ds-stage grid items-start gap-6 sm:grid-cols-2">
  <div>
    <label class="field-label" for="op">Full name</label>
    <input id="op" class="field mt-1.5" placeholder="e.g. Aisha Rahman" value="Aisha Rahman">
    <p class="mt-2 text-sm text-ice/50">Shown to your administrator.</p>
  </div>
  <div>
    <label class="field-label" for="op2">Full name</label>
    <input id="op2" class="field mt-1.5" aria-invalid="true" aria-describedby="op2-error" placeholder="e.g. Aisha Rahman">
    <p id="op2-error" class="mt-2 flex items-center gap-1.5 text-sm text-alert" role="alert">{ALERT4}<span>Enter a full name to continue.</span></p>
  </div>
  <div>
    <label class="field-label" for="q">Search products</label>
    <input id="q" type="search" class="field mt-1.5" placeholder="Name or what it does">
  </div>
</div>
"""), """# Field

A single-line text input: `.field` with a `.field-label` above it, and a hint or an error below.

## When to use

Any typed value: names, search, email addresses, notes. For a value the user only reads and copies, use **ValueBox**. For on/off, use **Toggle**.

## Markup

```html
<label class="field-label" for="fullName">Full name</label>
<input id="fullName" class="field mt-1.5" autocomplete="off"
       aria-describedby="fullName-hint fullName-error">
<p id="fullName-hint" class="mt-2 text-sm text-ice/50">Shown to your administrator.</p>

<!-- On error: set aria-invalid="true" on the input and show the message -->
<p id="fullName-error" class="mt-2 flex items-center gap-1.5 text-sm text-alert" role="alert">
  <svg class="size-4 shrink-0" …>…</svg><span>Enter a full name to continue.</span>
</p>
```

## The consumer provides

A visible label (never a placeholder alone), an `id` that ties label, hint and error together, `aria-invalid="true"` when the value is wrong, and an error message that says how to fix it ("Enter a full name to continue.").

## States

Hover: border to 25% (light 35%). Focus: `color-electric` border plus a 4px ring at 15%. Invalid: `color-alert` border; the ring turns `color-alert` on focus. Placeholder: `color-ice` at 35% (light 55%), for examples only.

## Notes

- The products' login pages use a larger field: 48px tall, 16px side padding, 16px text (`h-12 px-4 text-base`).
- The hint and the error message are plain utilities, not component classes.
""")

# ── ValueBox ────────────────────────────────────────────────────────────────
C["ValueBox"] = (page("Forms", 200, "ValueBox", f"""
<div class="ds-stage ds-col max-w-[520px]">
  <div>
    <span class="field-label" id="rtmp-label">Request ID</span>
    <div class="value-box mt-1.5">
      <span class="min-w-0 flex-1 truncate" aria-labelledby="rtmp-label">REQ-2026-0412</span>
      <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy request ID" data-tip="Copy request ID">{COPY4}</button>
    </div>
  </div>
  <div>
    <span class="field-label" id="key-label">API key</span>
    <div class="value-box mt-1.5">
      <span class="min-w-0 flex-1 break-all" aria-labelledby="key-label">••••••••••••••••••••••••</span>
      <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-pressed="false" aria-label="Show API key" data-tip="Show key">{EYE4}</button>
      <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy API key" data-tip="Copy API key">{COPY4}</button>
    </div>
  </div>
</div>
"""), """# ValueBox

A read-only machine value in mono type, with ghost icon buttons to copy or reveal it.

## When to use

Request IDs, addresses, coordinates, API keys: anything the user copies into another tool. Never for editable input (use **Field**).

## Markup

```html
<span class="field-label" id="key-label">API key</span>
<div class="value-box mt-1.5">
  <span class="min-w-0 flex-1 break-all" aria-labelledby="key-label">…</span>
  <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-pressed="false"
          aria-label="Show API key" data-tip="Show key">…eye icon…</button>
  <button type="button" class="btn btn-ghost btn-sm btn-icon"
          aria-label="Copy API key" data-tip="Copy API key">…copy icon…</button>
</div>
```

## The consumer provides

A label, the value, and the buttons. Secrets (API keys) are hidden by default with a Show button (`aria-pressed`). Long keys wrap with `break-all`; addresses truncate. After a copy, the icon turns into a `color-ok` tick for 1.6s and the label and tooltip say "Copied".
""")

# ── Tooltip ─────────────────────────────────────────────────────────────────
C["Tooltip"] = (page("Surfaces", 132, "Tooltip", f"""
<div class="ds-stage ds-row" style="padding-bottom:56px;justify-content:space-around">
  <button type="button" class="btn btn-ghost btn-sm btn-icon ds-tip-open" aria-label="Copy request ID" data-tip="Copy request ID">{COPY4}</button>
  <button type="button" class="btn btn-secondary btn-sm ds-tip-open" data-tip="Change who can sign in" data-tip-center>Edit</button>
</div>
"""), """# Tooltip

A short label that appears under an icon-only control on hover and keyboard focus, written in `data-tip`.

## When to use

Every icon-only button gets one, with the same words as its `aria-label`. Also for a one-line explanation of a compact control ("Email updates: one message a day"). Never for information the user must read to finish a task.

## Markup

```html
<button type="button" class="btn btn-ghost btn-sm btn-icon"
        aria-label="Copy request ID" data-tip="Copy request ID">…</button>

<!-- Centred under a wide control -->
<button … data-tip="Change who can sign in" data-tip-center>Edit</button>
<!-- Opens upwards, for controls near the bottom edge -->
<button … data-tip="Clear log" data-tip-up>…</button>
```

## Look

`color-abyss` text on `color-ice` (light on dark, dark on light), 12px medium, `radius-md`, `shadow-tip`. It opens below the control, aligned to its right edge, 6px away. A disabled control shows no tooltip.
""")

# ── Pill ────────────────────────────────────────────────────────────────────
C["Pill"] = (page("Status", 196, "Pill", """
<div class="ds-stage ds-col">
  <div class="ds-row">
    <span class="pill pill-live"><span class="live-dot"></span>Available</span>
    <span class="pill pill-idle">Not set up yet</span>
    <span class="pill pill-warn">Awaiting approval</span>
    <span class="pill pill-info">In review</span>
    <span class="pill pill-alert">Unavailable</span>
  </div>
  <div class="ds-row">
    <span class="pill pill-live"><span class="live-dot"></span>4 products available</span>
    <span class="pill pill-idle">No requests</span>
    <span class="pill pill-live h-6 px-2.5 text-xs">Approved</span>
    <span class="pill pill-warn h-6 px-2.5 text-xs">Maintenance</span>
    <span class="pill pill-alert h-6 px-2.5 text-xs">Declined</span>
  </div>
</div>
"""), """# Pill

A status label: one or two words on a 10% tint of the status colour, with a 30% border. `.live-dot` adds a pulsing dot.

## When to use

- **`pill-live`** (`color-ok`): done, approved, healthy, running. Add a `.live-dot` while something is running.
- **`pill-info`** (`color-info`): information or in review ("In review").
- **`pill-idle`**: nothing happening yet ("Not set up yet").
- **`pill-warn`** (`color-warn`): needs attention or waiting ("Awaiting approval").
- **`pill-alert`** (`color-alert`): blocked, missing or failed ("Unavailable").
- Status pills use only the system colours (`color-ok`, `color-warn`, `color-alert`, `color-info`), never a brand colour.

## In use

- **Products**: whether a product is up, beside its name (*SeabedAI* · Maintenance), compact (`h-6 px-2.5 text-xs`).
- **Requests**: *Awaiting approval*, *Approved* or *Declined*, with the date in its `title`.

## Markup

```html
<span class="pill pill-live"><span class="live-dot"></span>Available</span>
<span class="pill pill-warn">Awaiting approval</span>

<!-- Compact, on a card -->
<span class="pill pill-alert h-6 px-2.5 text-xs" title="Declined on 22 Dec 2026">Declined</span>
```

## Rules

- A pill always has words; colour is never the only signal.
- The live dot pulses a beacon ring every 2.4s; with reduced motion it stays still.
- In light mode the dot inside `pill-live` is `color-ok-mark` (`#16A34A`), brighter than the text (it is a mark, not text).

Contrast: in light mode `pill-live` and `pill-warn` text on their own tint over white are 4.39:1 and 4.38:1, just under 4.5:1. Those are the source values, kept and flagged; the other pills pass in both modes.
""")

# ── NavLink ─────────────────────────────────────────────────────────────────
C["NavLink"] = (page("Navigation", 104, "NavLink", f"""
<header class="flex h-16 items-center gap-3 border-b border-ice/[0.07] bg-abyss/85 px-4 backdrop-blur-md sm:gap-6 lg:px-6">
  <nav aria-label="Main" class="flex gap-1 self-stretch">
    <a href="#" class="nav-link">Products</a>
    <a href="#" class="nav-link" aria-current="page">Access</a>
    <a href="#" class="nav-link">Support</a>
  </nav>
</header>
"""), """# NavLink

The main navigation in the app header: full-height links, the current page in full-strength text with a 2px underline on the header's bottom edge.

## When to use

Only for the top-level areas of a site with more than one page (Products, Access and Support here are examples). The gateway is one page, so it has no navigation. Use the short labels at every width. For switching views inside a page, use **Tab**.

## Markup

```html
<header class="sticky top-0 z-40 flex h-16 items-center gap-3 border-b border-ice/[0.07] bg-abyss/85 px-4 backdrop-blur-md sm:gap-6 lg:px-6">
  <!-- logo -->
  <nav aria-label="Main" class="flex gap-1 self-stretch">
    <a href="/" class="nav-link">Products</a>
    <a href="/access" class="nav-link" aria-current="page">Access</a>
    <a href="/support" class="nav-link">Support</a>
  </nav>
</header>
```

## The consumer provides

The header (64px, `size-header`), and `aria-current="page"` on the current link. Most routers can set it for you: React Router `NavLink` and Vue Router `RouterLink` add it on their own, and Angular's `routerLinkActive` does with `ariaCurrentWhenActive="page"`. In SvelteKit, Astro or plain HTML, set it from the current URL.

## Look

16px medium, `color-ice` at 60% (light 72%). Hover: full text and a 20% underline. Current: full text, underline `color-electric` (dark) or `color-sea` (light). Focus outline sits inside the link.
""")

# ── Tab ─────────────────────────────────────────────────────────────────────
C["Tab"] = (page("Navigation", 92, "Tab", """
<div class="ds-stage">
  <div role="tablist" aria-label="Request" class="flex gap-5 border-b border-ice/[0.07] px-4">
    <button type="button" role="tab" class="tab" aria-selected="false">Products <span class="rounded-full bg-ice/10 px-1.5 font-mono text-[11px]">3</span></button>
    <button type="button" role="tab" class="tab" aria-selected="false">Notes</button>
    <button type="button" role="tab" class="tab" aria-selected="true">Audit trail <span class="rounded-full bg-ice/10 px-1.5 font-mono text-[11px]">14</span></button>
  </div>
</div>
""", script="""
document.querySelectorAll('[role=tab]').forEach(function (t) {
  t.addEventListener('click', function () {
    document.querySelectorAll('[role=tab]').forEach(function (o) { o.setAttribute('aria-selected', String(o === t)); });
  });
});
"""), """# Tab

Switches between views of one panel: a row of text tabs on a hairline, the selected tab underlined.

## When to use

Views of the same thing: a request's Products, Notes and Audit trail. Not for page navigation (use **NavLink**).

## Markup

```html
<div role="tablist" aria-label="Request" class="flex gap-5 border-b border-ice/[0.07] px-4">
  <button type="button" role="tab" class="tab" aria-selected="false" aria-controls="request-products">Products</button>
  <button type="button" role="tab" class="tab" aria-selected="true" aria-controls="request-audit">
    Audit trail <span class="rounded-full bg-ice/10 px-1.5 font-mono text-[11px]">14</span>
  </button>
</div>
<div id="request-audit" role="tabpanel">…</div>
```

## The consumer provides

`role="tablist"` with an `aria-label`, `aria-selected` on each tab, the panels, and arrow-key movement between tabs. A count goes in a mono 11px chip after the label.

## Look

14px medium, `color-ice` at 55% (light 68%); hover and selected at full strength. The selected underline is 2px, `color-electric` in dark mode and `color-sea` in light, sitting on the list's bottom hairline.
""")

# ── Toggle ──────────────────────────────────────────────────────────────────
C["Toggle"] = (page("Actions", 92, "Toggle", """
<div class="ds-stage ds-row" style="gap:24px">
  <button type="button" role="switch" aria-checked="false" aria-label="Email updates" class="toggle"><span aria-hidden="true" class="toggle-knob"></span><span class="toggle-off" aria-hidden="true">Off</span><span class="toggle-on" aria-hidden="true">On</span></button>
  <button type="button" role="switch" aria-checked="true" aria-label="Email updates" class="toggle"><span aria-hidden="true" class="toggle-knob"></span><span class="toggle-off" aria-hidden="true">Off</span><span class="toggle-on" aria-hidden="true">On</span></button>
  <button type="button" role="switch" aria-checked="true" aria-label="Follow the system's mode" class="toggle" data-tip="Auto: follow this device's light or dark mode" data-tip-center><span aria-hidden="true" class="toggle-knob"></span>Auto</button>
</div>
""", script="""
document.querySelectorAll('.toggle').forEach(function (t) {
  t.addEventListener('click', function () { t.setAttribute('aria-checked', String(t.getAttribute('aria-checked') !== 'true')); });
});
"""), """# Toggle

An on/off switch with its label inside: a 24px pill whose knob slides across and turns `color-ok` when on.

## When to use

A setting that takes effect at once: Email updates On/Off, Auto. For choices that need a Save, use a checkbox in a form instead.

## Markup

```html
<!-- On / Off label -->
<button type="button" role="switch" aria-checked="false" aria-label="Email updates" class="toggle">
  <span aria-hidden="true" class="toggle-knob"></span>
  <span class="toggle-off" aria-hidden="true">Off</span><span class="toggle-on" aria-hidden="true">On</span>
</button>

<!-- Named setting, explained by a tooltip -->
<button type="button" role="switch" aria-checked="true" aria-label="Follow the system's mode" class="toggle"
        data-tip="Auto: follow this device's light or dark mode">
  <span aria-hidden="true" class="toggle-knob"></span>Auto
</button>
```

## The consumer provides

`role="switch"`, `aria-checked`, an accessible name (`aria-label` when the visible label is just On/Off), and the click handler that flips `aria-checked`.

Contrast: the "On" label (`color-abyss` on `color-ok`) is 4.58:1 in light mode and 7.6:1 in dark mode.
""")

# ── ModeSwitch ──────────────────────────────────────────────────────────────
C["ModeSwitch"] = (page("Actions", 88, "ModeSwitch", f"""
<div class="ds-stage ds-row">
  <div class="mode-switch" role="group" aria-label="Colour mode">
    <button type="button" data-set-mode="light" aria-pressed="false" aria-label="Light mode">{SUN4}</button>
    <button type="button" data-set-mode="dark" aria-pressed="true" aria-label="Dark mode">{MOON4}</button>
  </div>
</div>
""", script="""
var b = document.querySelectorAll('[data-set-mode]');
b.forEach(function (x) {
  x.addEventListener('click', function () { b.forEach(function (o) { o.setAttribute('aria-pressed', String(o === x)); }); });
});
"""), """# ModeSwitch

The light/dark switch: two round icon buttons in a pill, the current mode pressed.

## When to use

Top right of the page, in line with the ASH logo. One per screen area; any number of switches stay in step.

## Markup

```html
<div class="mode-switch mode-switch-compact" role="group" aria-label="Colour mode">
  <button type="button" data-set-mode="light" aria-pressed="false" aria-label="Light mode" data-tip="Light mode">…sun…</button>
  <button type="button" data-set-mode="dark" aria-pressed="true" aria-label="Dark mode" data-tip="Dark mode">…moon…</button>
</div>
```

## The consumer provides

Nothing else: `js/color-mode.js` runs every switch on the page. It sets `data-color-mode` on `<html>`, saves the choice (`ash.colorMode`), updates `aria-pressed` on every switch and the `theme-color` meta. See **Dark and light mode**.

## Look

Dark: the pressed button gets a 10% `color-ice` fill. Light: the pressed button is `color-sea` with a white icon. `mode-switch-compact` (header on phones, under 640px) hides the pressed button, leaving one button for the other mode.
""")

# ── ProfileDropdown: the account button and the menu it opens (website's app-user-menu) ──
C["ProfileDropdown"] = (page("Navigation", 300, "Profile dropdown", f"""
<div class="ds-stage">
  <div class="ml-auto w-64">
    <div class="flex justify-end">
      <button type="button" class="user-chip" aria-haspopup="menu" aria-expanded="true" aria-controls="pd-menu">
        <span class="grid size-7 shrink-0 place-items-center rounded-full bg-sea text-xs font-semibold text-white" aria-hidden="true">AR</span>
        <span class="max-w-32 truncate text-sm font-medium">Aisha Rahman</span>
        {CHEVRON_UI}
      </button>
    </div>
    <div id="pd-menu" class="menu mt-2 w-64" role="menu" aria-label="Account">
      <dl class="grid grid-cols-[auto_minmax(0,1fr)] items-center gap-x-3 gap-y-2 px-4 pt-3.5 pb-3">
        <dt class="text-xs text-ice/55">Name</dt>
        <dd class="truncate text-sm font-semibold">Aisha Rahman</dd>
        <dt class="text-xs text-ice/55">Role</dt>
        <dd><span class="inline-flex items-center gap-1.5 rounded-md border border-ice/10 bg-ice/[0.05] px-2 py-0.5 text-xs font-medium text-ice/85">Administrator</span></dd>
      </dl>
      <div class="h-px bg-ice/[0.08]" role="separator"></div>
      <div class="p-1.5">
        <button type="button" role="menuitem" class="menu-item">{LOGOUT4}Sign out</button>
      </div>
    </div>
  </div>
</div>
"""), """# ProfileDropdown

The account button at the right of the app header, and the menu it opens with the user's name, role and Sign out. The button shows an initials avatar, the user's name and a chevron. The menu (`role="menu"`) sits on `color-hull` with `radius-xl` and `shadow-menu`, and fades and drops 4px into place in 150ms.

## Markup

```html
<div class="relative">
  <button type="button" class="user-chip" aria-haspopup="menu" aria-expanded="false" aria-controls="user-menu">
    <span class="grid size-7 place-items-center rounded-full bg-sea text-xs font-semibold text-white" aria-hidden="true">AR</span>
    <span class="hidden max-w-32 truncate text-sm font-medium md:block">Aisha Rahman</span>
    <span class="sr-only md:hidden">Account menu</span>
    <svg class="chevron hidden size-4 text-ice/50 sm:block" …>…</svg>
  </button>
  <div id="user-menu" class="menu absolute top-full right-0 z-50 mt-2 w-64" role="menu" aria-label="Account" tabindex="-1" hidden>
    <dl class="grid grid-cols-[auto_minmax(0,1fr)] items-center gap-x-3 gap-y-2 px-4 pt-3.5 pb-3">…</dl>
    <div class="h-px bg-ice/[0.08]" role="separator"></div>
    <div class="p-1.5">
      <button type="button" role="menuitem" class="menu-item"><svg class="size-4" …>…</svg>Sign out</button>
    </div>
  </div>
</div>
```

## The consumer provides

The user's initials, name and role; `aria-expanded` on the button kept in step with the menu; and keyboard behaviour: arrow keys move between items, Escape and an outside click close the menu and return focus to the button. Any headless menu does this for you: Radix or Headless UI (React), Headless UI (Vue), Angular CDK Menu, or a few lines of plain JavaScript.

## Responsive

The button is the same height as the mode switch (34px). Under 768px only the avatar shows (the name moves into the menu); the chevron hides under 640px. The chevron turns 180° while the menu is open.

## Menu items

`.menu-item`: 14px medium, `color-ice` at 80% (light 85%), a 16px icon first, 6% fill on hover, 8% on keyboard focus. Keep the menu to a handful of items.

## Other dropdowns

The same `.menu` and `.menu-item` classes make any other dropdown, such as a product picker or a filter. For a choice inside one, use `role="menuitemradio"` (one of several) or `role="menuitemcheckbox"` (any number) with `aria-checked`, and show the state with a tick that is only visible when checked:

```html
<button type="button" role="menuitemradio" aria-checked="true" class="menu-item">
  <svg class="size-4 shrink-0 text-electric light:text-sea" …>…tick…</svg>
  <span class="truncate">All products</span>
</button>
<button type="button" role="menuitemradio" aria-checked="false" class="menu-item">
  <svg class="invisible size-4 shrink-0 text-electric light:text-sea" …>…tick…</svg>
  <span class="truncate">Only mine</span>
</button>
```
""")

# ── Dialog ──────────────────────────────────────────────────────────────────
C["Dialog"] = (page("Surfaces", 300, "Dialog", """
<div class="grid min-h-[300px] place-items-center p-6 ds-backdrop">
  <div class="dialog" role="dialog" aria-labelledby="end-title">
    <form method="dialog" class="p-6">
      <h2 id="end-title" class="text-lg font-semibold">Remove access to SeabedAI?</h2>
      <p class="mt-2 text-sm leading-relaxed text-ice/65">Aisha Rahman can no longer sign in to SeabedAI. Her work there stays, and you can give access back at any time.</p>
      <div class="mt-6 flex flex-col-reverse gap-3 sm:flex-row sm:justify-end">
        <button value="cancel" class="btn btn-secondary">Keep access</button>
        <button value="end" class="btn btn-danger">Remove access</button>
      </div>
    </form>
  </div>
</div>
"""), """# Dialog

A modal on `color-trench` (`radius-2xl`, `shadow-dialog`, up to 32rem wide) over a dimmed, blurred page.

## When to use

Confirm something with consequences ("Remove access to SeabedAI?"), or a short focused task (approve a request with a note). Not for messages that need no decision (use **Toast**).

## Markup

```html
<dialog class="dialog" aria-labelledby="end-title">
  <form method="dialog" class="p-6">
    <h2 id="end-title" class="text-lg font-semibold">Remove access to SeabedAI?</h2>
    <p class="mt-2 text-sm leading-relaxed text-ice/65">Aisha Rahman can no longer sign in to SeabedAI. Her work there stays, and you can give access back at any time.</p>
    <div class="mt-6 flex flex-col-reverse gap-3 sm:flex-row sm:justify-end">
      <button value="cancel" class="btn btn-secondary" autofocus>Keep access</button>
      <button value="end" class="btn btn-danger">Remove access</button>
    </div>
  </form>
</dialog>
```

## The consumer provides

Opening it with `showModal()`, a question as the title, the consequence in the body, and two buttons: the safe choice first in the code (it gets `autofocus`, and sits on the left on wide screens, at the bottom on phones), the action last. The native `<dialog>` works in every framework; a framework dialog (Radix, Headless UI, Angular CDK) is fine too.

## Backdrop

`color-abyss` at 72% with a 4px blur; light mode navy at 32%.
""")

# ── Toast ───────────────────────────────────────────────────────────────────
C["Toast"] = (page("Status", 228, "Toast", f"""
<div class="ds-stage ds-col" style="align-items:center">
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur" role="status">{sized(TICK, 'mt-px size-4 shrink-0 text-ok')}<span>Access approved</span></div>
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur" role="status">{sized(INFO, 'mt-px size-4 shrink-0 text-info')}<span>Request sent. Your administrator will reply.</span></div>
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur" role="status">{sized(ALERT, 'mt-px size-4 shrink-0 text-alert')}<span>Can't reach SeabedAI</span></div>
</div>
"""), """# Toast

A short message that confirms something happened, at the bottom centre of the screen; it leaves by itself after 3.6s.

## When to use

Results of the user's own actions ("Access approved"), and background events worth a glance. Never for errors that need a decision (use **Dialog**) or that belong to a field (use the field's error).

## Tones

`toast-info` (`color-info` icon), `toast-success` (`color-ok` tick), `toast-alert` (`color-alert` icon). The text stays `color-ice`; only the icon carries the tone.

## Markup

```html
<div class="pointer-events-none fixed inset-x-4 bottom-6 z-[100] flex flex-col items-center gap-2" role="status" aria-live="polite">
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur">
    <svg class="mt-px size-4 shrink-0 text-ok" …>…</svg><span>Access approved</span>
  </div>
</div>
```

## The consumer provides

One outlet per page (`role="status"`, `aria-live="polite"`) and a `toast(message, { tone, duration })` call: a small toast helper or service in whatever framework you use. Toasts rise 8px and fade in over 300ms.

Toasts are built from utilities only; there is no component class.
""")

# ── Switch (compact on/off for lists of settings) ──
C["Switch"] = (page("Actions", 300, "Switch", """
<div class="ds-stage" style="max-width:360px">
  <div class="rounded-2xl border border-ice/10 bg-trench px-2 pt-1 pb-2">
    <p class="group-label px-2 pt-2 pb-1">Products</p>
    <div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]" data-row>
      <button type="button" role="switch" aria-checked="true" class="switch" aria-labelledby="sw-arah" aria-describedby="sw-arah-hint"></button>
      <span class="min-w-0 flex-1 leading-tight"><span id="sw-arah" class="block truncate text-sm font-medium">ARAH</span><span id="sw-arah-hint" class="mt-0.5 block truncate text-xs text-ice/50">Road navigation and live traffic.</span></span>
      <span class="shrink-0 font-mono text-xs text-ice/55">42</span>
    </div>
    <div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]" data-row>
      <button type="button" role="switch" aria-checked="true" class="switch" aria-labelledby="sw-seabed" aria-describedby="sw-seabed-hint"></button>
      <span class="min-w-0 flex-1 leading-tight"><span id="sw-seabed" class="block truncate text-sm font-medium">SeabedAI</span><span id="sw-seabed-hint" class="mt-0.5 block truncate text-xs text-ice/50">Seabed intelligence from every survey line.</span></span>
      <span class="shrink-0 font-mono text-xs text-ice/55">17</span>
    </div>
    <p class="group-label px-2 pt-2 pb-1">Messages</p>
    <div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]" data-row>
      <button type="button" role="switch" aria-checked="false" class="switch" aria-labelledby="sw-mail" aria-describedby="sw-mail-hint"></button>
      <span class="min-w-0 flex-1 leading-tight"><span id="sw-mail" class="block truncate text-sm font-medium">Email updates</span><span id="sw-mail-hint" class="mt-0.5 block truncate text-xs text-ice/50">One message a day</span></span>
    </div>
  </div>
</div>
""", script="""
document.querySelectorAll('[data-row]').forEach(function (row) {
  row.addEventListener('click', function () {
    var s = row.querySelector('.switch');
    s.setAttribute('aria-checked', String(s.getAttribute('aria-checked') !== 'true'));
  });
});
"""), """# Switch

A compact on/off control for a list of settings: a 32 × 18 track whose knob slides right and turns the track `color-sea` when on. The row's own text names it.

## When to use

Many settings in one list, each taking effect at once, such as the products a person can open. For a single live setting with its state written inside (On/Off), use **Toggle**, which turns green (`color-ok`). For a choice that waits for Save, use a checkbox in a form.

## Markup

```html
<div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]">
  <button type="button" role="switch" aria-checked="true" class="switch"
          aria-labelledby="product-arah" aria-describedby="product-arah-hint"></button>
  <span class="min-w-0 flex-1 leading-tight">
    <span id="product-arah" class="block truncate text-sm font-medium">ARAH</span>
    <span id="product-arah-hint" class="mt-0.5 block truncate text-xs text-ice/50">Road navigation and live traffic.</span>
  </span>
  <span class="shrink-0 font-mono text-xs text-ice/55">42</span>
</div>
```

Group rows under a `.group-label` (11px, uppercase, `color-ice` at 45%). The hint says what the setting does. A count on the right is optional.

## The consumer provides

`role="switch"`, `aria-checked` kept in step, the name through `aria-labelledby` (and a hint through `aria-describedby`), and the click handler. Let the whole row toggle the switch, not only the track. Remember the choices if they should outlast the visit.

## Look

Off: a 10% `color-ice` track with a 15% border and an 80% `color-ice` knob. On: `color-sea` track and border with a white knob; hover lightens the blue. The knob slides in 150ms (none with reduced motion). Focus shows the 2px Electric Cyan outline.
""")

# ── Progress (uploads, exports) ────────────────────────────────────
C["Progress"] = (page("Status", 170, "Progress", """
<div class="ds-stage ds-col" style="max-width:420px">
  <div><div class="flex justify-between text-[13px]"><span>Uploading documents</span><span class="font-mono text-ice/60">64%</span></div>
    <div class="progress mt-2" role="progressbar" aria-label="Uploading documents" aria-valuemin="0" aria-valuemax="100" aria-valuenow="64"><span style="width:64%"></span></div></div>
  <div><div class="flex justify-between text-[13px]"><span>People list</span><span class="font-mono text-ice/60">Up to date</span></div>
    <div class="progress mt-2" data-tone="done" role="progressbar" aria-label="People list" aria-valuemin="0" aria-valuemax="100" aria-valuenow="100"><span style="width:100%"></span></div></div>
  <div><div class="flex justify-between text-[13px]"><span>Activity export</span><span class="font-mono text-ice/60">Paused · 37%</span></div>
    <div class="progress mt-2" data-tone="warn" role="progressbar" aria-label="Activity export" aria-valuemin="0" aria-valuemax="100" aria-valuenow="37"><span style="width:37%"></span></div></div>
</div>
"""), """# Progress

A 6px bar that fills to show how far something has got: documents uploading, a report exporting.

## Markup

```html
<div class="progress" role="progressbar" aria-label="Uploading documents"
     aria-valuemin="0" aria-valuemax="100" aria-valuenow="64">
  <span style="width: 64%"></span>
</div>

<!-- Finished, paused or failed -->
<div class="progress" data-tone="done">…</div>
<div class="progress" data-tone="warn">…</div>
<div class="progress" data-tone="alert">…</div>
```

## Tones

| Tone | Fill | Means |
| --- | --- | --- |
| (none) | `color-electric` (dark), `color-sea` (light) | In progress |
| `done` | `color-ok-mark` | Complete, up to date |
| `warn` | `color-warn` | Paused or waiting |
| `alert` | `color-alert` | Failed |

## The consumer provides

The width of the inner `span` (0–100%), `aria-valuenow` kept in step, and an accessible name. Put the number or state in text beside the bar too, such as *Uploading · 64%*: the bar alone isn't enough. The fill eases to its new width over 700ms (none with reduced motion).
""")

# ── Range ────────────────────────────
C["Range"] = (page("Forms", 96, "Range", """
<div class="ds-stage" style="max-width:340px">
  <label class="flex items-center gap-3 text-xs text-ice/60">
    <span class="shrink-0">Text size</span>
    <input type="range" class="range" min="10" max="100" step="5" value="70" style="--value:66.7%" aria-label="Text size" data-range />
    <span class="w-9 shrink-0 text-right font-mono text-ice/70" data-range-value>70%</span>
  </label>
</div>
""", script="""
var r = document.querySelector('[data-range]'), out = document.querySelector('[data-range-value]');
r.addEventListener('input', function () {
  r.style.setProperty('--value', ((r.value - r.min) / (r.max - r.min)) * 100 + '%');
  out.textContent = r.value + '%';
});
"""), """# Range

A slider for a value on a scale, such as the text size of a page. A 6px track filled in `color-sea` up to the thumb, and a 16px Sea Blue thumb with a white ring.

## Markup

```html
<label class="flex items-center gap-3 text-xs text-ice/60">
  <span class="shrink-0">Text size</span>
  <input type="range" class="range" min="10" max="100" step="5" value="70"
         style="--value: 66.7%" aria-label="Text size" />
  <span class="w-9 shrink-0 text-right font-mono text-ice/70">70%</span>
</label>
```

## The consumer provides

`--value`, the filled share of the track, kept in step on `input`: `(value − min) / (max − min) × 100%`. Show the current value as text beside the slider, in mono. The native input gives keyboard support (arrow keys, Home, End).
""")

# Components that were merged into others: their old folders go
RETIRED = ["UserChip", "Menu"]   # now ProfileDropdown
for name in RETIRED:
    old = ROOT / name
    if old.is_dir():
        try: shutil.rmtree(old); print(f"components: removed {name}/ (now part of another component)")
        except OSError: print(f"NOTE  source/components/{name}/ is no longer used: delete it")
for name, (preview, readme) in C.items():
    d = ROOT / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "preview.html").write_text(preview)
    (d / "README.md").write_text(readme)
print(len(C), "components")
