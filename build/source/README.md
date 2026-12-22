ASH, the Advanced Surveillance Hub, is the parent brand of four products: ARAH, AIROV, SeabedAI and Smart GeoRisk. Its website is the gateway: one page that leads to the login page of each product. The visual direction is *a cross-section*: from the road, down through the water and the seabed, to the layers below it, with each product at the depth it works at. Personality: clear, calm, precise, dependable. The website is light by default, with a dark mode. Write the name in capitals, **ASH**. ASH shares its component classes and token roles with its products.

Developers: the **For developers** section has every token as copy-ready Tailwind, CSS, TypeScript and DTCG JSON.

## Products

- Always list the products in order of depth: **ARAH** on the road, **AIROV** in the water, **SeabedAI** on the seabed, **Smart GeoRisk** below it.
- Write the names exactly like that: ARAH and AIROV in capitals, SeabedAI as one word, Smart GeoRisk as two. Don't shorten Smart GeoRisk to SGR on screen; `sgr` is for file names and code.
- ASH and a product never share a line as equals: ASH is the parent, so its logo sits at the top of the page and is the larger one.
- Each product has its own login page, accounts, colour mode and design docs. ASH doesn't sign anyone in; it leads to the right place.
- All five brands share Signature Blue, Sea Blue, Electric Cyan and Aqua Teal, the two typefaces, the status colours and the component classes. Each has its own surfaces and its own picture.

## Colour

- Light mode is the default on the ASH website. Dark mode swaps the same tokens under `data-color-mode="dark"` on `<html>`; never write a separate colour for one mode into a component.
- Token names describe a **role**, not a hue: `color-ice` is the text colour (deep navy in light mode, near-white in dark), `color-abyss` is the page (a pale daylight sky in light, an evening sky in dark).
- Grounds, from back to front: `color-abyss` page → `color-trench` panels and dialogs → `color-hull` menus, toasts and raised controls.
- **The four depths** are `color-road`, `color-water`, `color-seabed` and `color-subsurface`. They get darker from top to bottom in both modes. Use them only for the depth they name, in that order, never as general surfaces.
- The seabed and the subsurface are dark in both modes. Text on them is white, logos are reversed, and the focus outline is the bright `#00CCFF`.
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
- The gateway has no headline: the ASH logo is its title, and the picture says the rest. Use `type-display` for the headline of a page that needs one.
- UI text is 14px (`type-body`); labels and pills 13px; metadata 12px. On the bands, the line about a product is 17px and *Sign in* 16px. Paragraphs of explanation take line height 1.625.
- A note (information that isn't an action) starts with **Note:** and stays in the caption size and colour (`.note`; the word *Note:* in `.note-label`, medium weight).
- Mono values are never truncated silently: wrap keys with `break-all` or truncate with a copy button next to them.
- Dates always carry the year: *22 Dec 2026, 10:40*. Times are 24-hour.

## Space, size and shape

- Everything sits on a 4px grid (the `space-*` tokens are Tailwind's steps).
- The gateway fills the window: the header takes what it needs and the four bands share the rest equally. From 1024px wide it is never shorter than 720px, like the products' login pages; a shorter window scrolls.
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
- **Hover**: raise the fill or text one step (`color-ice` 6% → 10% fill; 60% → 100% text). A band lifts its ground one step and underlines *Sign in*. Primary buttons go to `#0A78F2` on hover and `#0560C9` when pressed.
- **Current / selected**: full-strength text plus a 2px underline, `color-electric` in dark mode and `color-sea` in light (`.nav-link`, `.tab`).
- **Disabled**: 50% opacity and a not-allowed cursor. A disabled button shows no tooltip.
- **Invalid**: `color-alert` border and ring, with the message in words below the field.
- **On / off**: `.toggle` turns `color-ok` with the knob on the right.

## Logo

- Use the files on this page; never redraw or recolour them yourself. On white and light grounds use the colour logo `ash-logo` (Sea Blue letters, Signature Blue descriptor); on Signature Blue and dark grounds the reversed one, `ash-logo-reversed` (Electric Cyan letters, near-white descriptor).
- The logo is one piece: the three joined letters with *Advanced Surveillance Hub* beside them in three lines. On the gateway it is top left, 46px tall (36px on phones). Don't go under 32px, where the descriptor stops being readable.
- Smaller than that, use the letters alone (`ash-letters`, `ash-letters-reversed`): in these docs' top bar, for example.
- Use the one-colour logos only where colour isn't possible: `ash-logo-black` on light grounds, `ash-logo-white` on dark grounds and photos.
- **To confirm:** ASH has no symbol of its own yet, so the app icon and the favicon use the letters. Replace the `ash-icon` files and `favicon.svg` when there is one.
- Don't add a circle or rounded corners to the `ash-icon` files; the app store, the OS or the avatar slot applies its own shape.
- Every ASH file comes as SVG (for screens and code) and PNG (for documents, slides and places that don't take SVG).
- Swap logos with the mode by placing both and toggling with `.logo-for-dark` / `.logo-for-light`.
- **Product logos** have different shapes, so match them by eye, not by height: ARAH 56px, AIROV 32px, SeabedAI 36px and Smart GeoRisk 64px look the same size. Keep these proportions at any size.

## The picture

- One continuous cross-section, on the left of the gateway. Each band shows what its product does: the road and a route to its pin (ARAH); a ship and an ROV on its cable (AIROV); a survey vehicle that finds a boulder (SeabedAI); sediment layers, a fault, a gas pocket and a borehole (Smart GeoRisk).
- Flat shapes and lines in the brand's own blues. No outlines around filled shapes, no gradients except light (the ROV's lamp, the survey beam), no photos, no people.
- Things cross from one band to the next on purpose: the ship floats on the water's edge, its cable reaches the ROV, the rig stands on the seabed and its borehole goes below. That is what makes four products one picture.
- `#00CCFF` marks what a product finds or lights up. Sea Blue and white are for equipment.
- Motion is slow and has a reason: something travels, drifts or is found. Nothing blinks or bounces, and nothing moves faster than the eye can follow. With reduced motion the picture is still.
- The picture never carries information that isn't in words too, so it is hidden from screen readers.
- The scenes share one box and one scale (820 × 200 units each). Keep new parts on the outer 300 units, which are all a phone shows.

## Iconography

- Line icons on a 24px grid, 2px stroke, round caps and joins, no fill, drawn inline as SVG with `stroke="currentColor"` so they take the text colour. They come from Lucide (lucide.dev, ISC License): take any new icon from Lucide, so it matches.
- Default size 16px (`size-4`) beside 13–14px text, 20px (`size-5`) beside 16px text and in large buttons. A confirmation tick uses a 2.5px stroke.
- Icon-only buttons always have an `aria-label` and a tooltip with the same words (`data-tip`).
- *Sign in* on a band ends in an arrow: it leads somewhere else. Buttons that act in place take no arrow.
