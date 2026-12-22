# ASH guidelines

ASH, the Advanced Surveillance Hub, is the parent brand of ARAH, AIROV, SeabedAI and Smart GeoRisk. Its website is the gateway: one page that leads to the login page of each product.

- **Name:** ASH, the Advanced Surveillance Hub
- **Tagline:** From maps to spatial intelligence
- **Products:** ARAH, AIROV, SeabedAI and Smart GeoRisk, always in order of depth
- **Look:** The four products side by side, each with the moving graphic of its own login page, in order of depth: from the road down to below the seabed
- **Personality:** Clear, calm, precise, dependable
- **Modes:** The gateway has one look, from daylight at the top to dark at the bottom. The tokens have a light and a dark set for ASH's next pages

## Products

- Always list the products in order of depth: **ARAH** on the road, **AIROV** in the water, **SeabedAI** on the seabed, **Smart GeoRisk** below it.
- Write the names exactly like that: ARAH and AIROV in capitals, SeabedAI as one word, Smart GeoRisk as two. Don't shorten Smart GeoRisk to SGR on screen; `sgr` is for file names and code.
- The line beside a product's logo is the first sentence of its login page, word for word, with its full stop, always on two rows. When the login page changes, change it here too.
- ASH and a product never share a line as equals: ASH is the parent, so its logo sits at the top of the page and is the larger one.
- Each product has its own login page, accounts, colour mode and design docs. ASH doesn't sign anyone in; it leads to the right place.
- All five brands share Signature Blue, Sea Blue, Electric Cyan and Aqua Teal, the two typefaces, the status colours and the component classes. Each has its own surfaces and its own login graphic.

## Colour

- The gateway has one look and no light and dark switch: it uses the light tokens, with `data-color-mode="dark"` on its two deep bands. A page that offers both modes swaps the same tokens under that attribute on `<html>`; never write a separate colour for one mode into a component.
- Token names describe a **role**, not a hue: `color-ice` is the text colour (deep navy in light mode, near-white in dark), `color-abyss` is the page (a pale daylight sky in light, an evening sky in dark).
- Grounds, from back to front: `color-abyss` page → `color-trench` panels and dialogs → `color-hull` menus, toasts and raised controls.
- **The four depths** are `color-road`, `color-water`, `color-seabed` and `color-subsurface`. They get darker from top to bottom, and are the same in both modes. Use them only for the depth they name, in that order, never as general surfaces.
- Text on the seabed and the subsurface is white, and logos are reversed.
- Text is `color-ice`. Secondary text is `color-ice` at reduced opacity: 70% for supporting lines, 60–65% for paragraphs, 50–55% for metadata. In light mode, use 72% or more for anything under 24px so it stays at least 4.5:1. On a band, use its own soft text colour.
- Hairlines and tints are `color-ice` at low opacity, never a grey: 7% panel borders, 8–10% control borders, 14% field borders; 3–6% fills on quiet buttons, 10% when pressed.
- One primary action per view, in `color-sea` with a white label.
- The logo's colours are the brand: **Sea Blue** (`color-sea`) letters with a **Signature Blue** (`color-signature`) descriptor by day, **Electric Cyan** (`#00CCFF`) letters with a near-white descriptor at night.
- **System colours are not brand colours.** Status uses only the four system colours: `color-ok` (green: done, valid, approved), `color-warn` (amber: needs attention, waiting), `color-alert` (red: blocked, missing, errors, destructive) and `color-info` (indigo: information, in review), plus grey for not started and a hatched fill for unknown. The brand colours never show a status.
- Solid state marks (`.state-done`, `.state-attention`, `.state-blocked`) use the brighter `color-*-mark` fills with a `color-on-mark` icon; the amber mark always takes an ink icon, never white.
- Status pills put the status colour on a 10% tint of itself with a 30% border (`.pill-live`, `.pill-warn`, `.pill-alert`, `.pill-info`).
- Tables never alternate row colours: rows are split by a hairline, and only hover and the selected row get a tint.

## Type

- Two families, the same as every product: **Archivo** (`--font-sans`) for everything, **JetBrains Mono** (`--font-mono`) for machine values: IDs, keys, coordinates, depths, distances and times. Both are variable fonts in `fonts/`.
- Archivo's width axis echoes the wide ASH letters: set `type-display` at `font-stretch: 125%`, `type-page-title` and `type-brand-title` at 112%. Everything else stays at 100%.
- Weights: 400 for reading, 500 for labels and navigation, 600 for buttons and headings.
- Headlines tighten slightly (`-0.01em`; `-0.025em` for `type-display`) and use line height 1.25 or less.
- The gateway has no headline: the ASH logo is its title, and the login graphics say the rest. Use `type-display` for the headline of a page that needs one.
- UI text is 14px (`type-body`); labels and pills 13px; metadata 12px. On the bands, the line about a product scales with the window, from 13px on a small phone to 18px on a large screen. Paragraphs of explanation take line height 1.625.
- A note (information that isn't an action) starts with **Note:** and stays in the caption size and colour (`.note`; the word *Note:* in `.note-label`, medium weight).
- Mono values are never truncated silently: wrap keys with `break-all` or truncate with a copy button next to them.
- Dates always carry the year: *22 Dec 2026, 10:40*. Times are 24-hour.

## Space, size and shape

- Everything sits on a 4px grid (the `space-*` tokens are Tailwind's steps).
- The gateway fills the window: the header takes what it needs and the four bands share the rest equally, as four rows from 1024px wide and as two rows of two below that. From 1024px wide it is never shorter than 720px, like the products' login pages; a shorter window scrolls.
- Page gutters grow with the window: 20px on phones, 40px from 640px, 56px from 1024px, 80px from 1280px.
- Controls share fixed heights: `size-control` 40px for buttons, fields, value boxes and tabs; `size-control-sm` 32px in dense toolbars; `size-control-lg` 48px for the one main action of a form or an empty state.
- Panels pad `space-5`; dialogs `space-6`.
- Corners grow with the size of the surface: `radius-md` small controls and tooltips, `radius-lg` buttons and fields, `radius-xl` menus and toasts, `radius-2xl` panels and dialogs, `radius-full` pills, toggles, avatars and dots. The bands have no corners: they run from edge to edge.
- The layout works from 360px wide.

## Surfaces and elevation

- On the gateway, depth is the ground itself: no panels, borders or shadows. A band ends in a soft wave, not a line.
- On other pages in dark mode, depth comes from the three grounds and hairlines, not shadows. Panels have a 7% `color-ice` border and no shadow.
- Only floating layers cast shadows: `shadow-tip`, `shadow-menu`, `shadow-toast`, `shadow-dialog`. In light mode panels get the faint `shadow-panel`.
- Dialogs dim the page with a 4px blur (deep navy at 72% in dark mode, 32% in light).
- Toasts and a sticky header are slightly translucent (`color-hull` at 95%, `color-abyss` at 85%) with a backdrop blur.

## States

- **Focus**: every interactive element shows a solid 2px `color-electric` outline with a 2px offset on keyboard focus (`:focus-visible`). A band shows it 8px around its logo and text. Fields show focus with a `color-electric` border and a 4px ring at 15%.
- **Hover**: raise the fill or text one step (`color-ice` 6% → 10% fill; 60% → 100% text). A band lifts its ground one step and shows its arrow. Primary buttons go to `#0A78F2` on hover and `#0560C9` when pressed.
- **Current / selected**: full-strength text plus a 2px underline, `color-electric` in dark mode and `color-sea` in light (`.nav-link`, `.tab`).
- **Disabled**: 50% opacity and a not-allowed cursor. A disabled button shows no tooltip.
- **Invalid**: `color-alert` border and ring, with the message in words below the field.
- **On / off**: `.toggle` turns `color-ok` with the knob on the right.

## Logo

- Use the files on this page; never redraw or recolour them yourself. On white and light grounds use the colour logo `ash-logo` (Sea Blue letters, Signature Blue descriptor); on Signature Blue and dark grounds the reversed one, `ash-logo-reversed` (Electric Cyan letters, near-white descriptor).
- The logo is one piece: the three joined letters with *Advanced Surveillance Hub* beside them in three lines. On the gateway it is top left, 40px tall (32px on phones and tablets). Don't go under 32px, where the descriptor stops being readable.
- Smaller than that, use the letters alone (`ash-letters`, `ash-letters-reversed`): in these docs' top bar, for example.
- Use the one-colour logos only where colour isn't possible: `ash-logo-black` on light grounds, `ash-logo-white` on dark grounds and photos.
- **To confirm:** ASH has no symbol of its own yet, so the app icon and the favicon use the letters. Replace the `ash-icon` files and `favicon.svg` when there is one.
- Don't add a circle or rounded corners to the `ash-icon` files; the app store, the OS or the avatar slot applies its own shape.
- Every ASH file comes as SVG (for screens and code) and PNG (for documents, slides and places that don't take SVG).
- Swap logos with the mode by placing both and toggling with `.logo-for-dark` / `.logo-for-light`.
- **Product logos** have different shapes, so match them by eye, not by height: ARAH 38px, AIROV 22px, SeabedAI 25px and Smart GeoRisk 44px look the same size, and are their sizes on the gateway. Keep these proportions at any size.

## Login graphics

- Each band shows the graphic behind the headline of its product's login page. Use the product's own drawing, colours and movement; never redraw it or make up a new one for ASH.
- The first two bands use the products' daylight colours, the last two their night colours, so the page goes from light to dark on the way down.
- Only the crop changes. A row is low and wide, so it shows a strip of the graphic, on the left, that fades out before the logo. A tile on a small screen shows a taller part that fades out above the words. What moves stays inside the clear part.
- The graphics carry no information that isn't in words too, so they are hidden from screen readers. With reduced motion they hold still.
- The graphics belong on the gateway. The cover of these docs is plain.

## Iconography

- Line icons on a 24px grid, 2px stroke, round caps and joins, no fill, drawn inline as SVG with `stroke="currentColor"` so they take the text colour. They come from Lucide (lucide.dev, ISC License): take any new icon from Lucide, so it matches.
- Default size 16px (`size-4`) beside 13–14px text, 20px (`size-5`) beside 16px text and in large buttons. A confirmation tick uses a 2.5px stroke.
- Icon-only buttons always have an `aria-label` and a tooltip with the same words (`data-tip`).
- A band shows an arrow on hover, focus or a tap: it leads somewhere else. Buttons that act in place take no arrow.
