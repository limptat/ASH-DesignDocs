ASH, the Advanced Surveillance Hub, is the parent brand of four products: ARAH, AIROV, SeabedAI and Smart GeoRisk. Its website has a home page and a page for each product, and each product page leads to that product's own login page. The visual direction is *one block of ground, cut from the road down to below the seabed*: every depth belongs to a product and is drawn in the style of its login page. Personality: clear, calm, precise, dependable. The website has a light and a dark mode; light is the default. Write the name in capitals, **ASH**. ASH shares its component classes and token roles with its products.

Developers: the **For developers** section has every token as copy-ready Tailwind, CSS, TypeScript and DTCG JSON.

## Products

- Always list the products in order of depth: **ARAH** on the road, **AIROV** in the water, **SeabedAI** on the seabed, **Smart GeoRisk** below it.
- Write the names exactly like that: ARAH and AIROV in capitals, SeabedAI as one word, Smart GeoRisk as two. Don't shorten Smart GeoRisk to SGR on screen; `sgr` is for file names and code.
- The line beside a product's logo is the first sentence of its login page, word for word, with its full stop, always on two rows. When the login page changes, change it here too.
- ASH and a product never share a line as equals: ASH is the parent, so its logo sits in the header, at the top of every page.
- Each product has its own page on the website, and its own login page, accounts, colour mode and design docs. ASH doesn't sign anyone in: the button on a product's page, *Sign in to* and its name, leads to its login page.
- All five brands share Signature Blue, Sea Blue, Electric Cyan and Aqua Teal, the two typefaces, the status colours and the component classes. Each has its own surfaces and its own login graphic.

## Colour

- Every page has a light and a dark mode; light is the default. Both swap the same tokens under `data-color-mode` on `<html>`, so never write a separate colour for one mode into a component. The two deepest grounds and the footer keep `data-color-mode="dark"` in both modes.
- Token names describe a **role**, not a hue: `color-ice` is the text colour (deep navy in light mode, near-white in dark), `color-abyss` is the page (a pale daylight sky in light, an evening sky in dark).
- Grounds, from back to front: `color-abyss` page → `color-trench` panels and dialogs → `color-hull` menus, toasts and raised controls.
- **The four depths** are `color-road`, `color-water`, `color-seabed` and `color-subsurface`. They get darker from top to bottom. The road and the water follow the page's mode; the seabed and the subsurface are the same dark ground in both. Use them only for the depth they name, in that order, never as general surfaces.
- Text on the seabed and the subsurface is white, and logos are reversed.
- Text is `color-ice`. Secondary text is `color-ice` at reduced opacity: 70% for supporting lines, 60–65% for paragraphs, 50–55% for metadata. In light mode, use 72% or more for anything under 24px so it stays at least 4.5:1. On a product header, use its own soft text colour.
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
- The home page has one headline, in the hero: 40px on a phone to 72px on a large screen, at `font-stretch: 112%`. A product page has none at the top: the product's logo is its title.
- UI text is 14px (`type-body`); labels and pills 13px; metadata 12px. In a product header, the line about the product scales with the window, from 20px on a phone to 24px on a large screen. Paragraphs of explanation take line height 1.625.
- A note (information that isn't an action) starts with **Note:** and stays in the caption size and colour (`.note`; the word *Note:* in `.note-label`, medium weight).
- Mono values are never truncated silently: wrap keys with `break-all` or truncate with a copy button next to them.
- Dates always carry the year: *22 Dec 2026, 10:40*. Times are 24-hour.

## Space, size and shape

- Everything sits on a 4px grid (the `space-*` tokens are Tailwind's steps).
- From 1024px wide the hero fills the window, with the words on the left and the block on the right; below that the block goes under the words. In a product header the graphic is on the left and the words on the right, and below 1024px the graphic goes above the words. A product header is never under 448px tall, so its graphic still shows on a phone held sideways.
- Page gutters grow with the window: 20px on phones, 40px from 640px, 56px from 1024px, 80px from 1280px.
- Controls share fixed heights: `size-control` 40px for buttons, fields, value boxes and tabs; `size-control-sm` 32px in dense toolbars; `size-control-lg` 48px for the one main action of a form or an empty state.
- Panels pad `space-5`; dialogs `space-6`.
- Corners grow with the size of the surface: `radius-md` small controls and tooltips, `radius-lg` buttons and fields, `radius-xl` menus and toasts, `radius-2xl` panels and dialogs, `radius-full` pills, toggles, avatars and dots. The site header is a pill. Product headers have no corners: they run from edge to edge.
- The layout works from 320px wide, upright and sideways, in Chrome, Safari and Firefox. On touch screens text fields are 16px, or Safari on iPhone zooms the page in, and small links and switches take a tap up to 8px around them.

## Surfaces and elevation

- On a product header, depth is the ground itself: no panels, borders or shadows. It ends in a soft wave, not a line.
- The site header is one see-through pill with a blur, so the page shows behind it. Over dark ground it takes the dark colours.
- On other pages in dark mode, depth comes from the three grounds and hairlines, not shadows. Panels have a 7% `color-ice` border and no shadow.
- Only floating layers cast shadows: `shadow-tip`, `shadow-menu`, `shadow-toast`, `shadow-dialog`. In light mode panels get the faint `shadow-panel`.
- Dialogs dim the page with a 4px blur (deep navy at 72% in dark mode, 32% in light).
- Toasts and a sticky header are slightly translucent (`color-hull` at 95%, `color-abyss` at 85%) with a backdrop blur.

## States

- **Focus**: every interactive element shows a solid 2px `color-electric` outline with a 2px offset on keyboard focus (`:focus-visible`). Fields show focus with a `color-electric` border and a 4px ring at 15%.
- **Hover**: raise the fill or text one step (`color-ice` 6% → 10% fill; 60% → 100% text). In the Products menu, a product's picture grows a little and its arrow shows. On the block, the depth you point at comes forward and the others fade. Primary buttons go to `#0A78F2` on hover and `#0560C9` when pressed.
- **Current / selected**: full-strength text plus a 2px underline, `color-electric` in dark mode and `color-sea` in light (`.nav-link`, `.tab`).
- **Disabled**: 50% opacity and a not-allowed cursor. A disabled button shows no tooltip.
- **Invalid**: `color-alert` border and ring, with the message in words below the field.
- **On / off**: `.toggle` turns `color-ok` with the knob on the right.

## Logo

- Use the files on this page; never redraw or recolour them yourself. On white and light grounds use the colour logo `ash-logo` (Sea Blue letters, Signature Blue descriptor); on Signature Blue and dark grounds the reversed one, `ash-logo-reversed` (Electric Cyan letters, near-white descriptor).
- The logo is one piece: the three joined letters with *Advanced Surveillance Hub* beside them in three lines. On the website it is 27px tall in the header (22px on tablets, 19px on phones) and 40px in the footer. Under 32px the descriptor gets hard to read, so give the logo more room wherever you can.
- Smaller than that, use the letters alone (`ash-letters`, `ash-letters-reversed`): in these docs' top bar, for example.
- Use the one-colour logos only where colour isn't possible: `ash-logo-black` on light grounds, `ash-logo-white` on dark grounds and photos.
- **To confirm:** ASH has no symbol of its own yet, so the app icon and the favicon use the letters. Replace the `ash-icon` files and `favicon.svg` when there is one.
- Don't add a circle or rounded corners to the `ash-icon` files; the app store, the OS or the avatar slot applies its own shape.
- Every ASH file comes as SVG (for screens and code) and PNG (for documents, slides and places that don't take SVG).
- Swap logos with the mode by placing both and toggling with `.logo-for-dark` / `.logo-for-light`.
- **Product logos** have different shapes, so match them by eye, not by height: ARAH 38px, AIROV 22px, SeabedAI 25px and Smart GeoRisk 44px look the same size. A product header shows them at 170% of that (125% below 1024px), the Products menu at 95%. Keep these proportions at any size.

## Login graphics

- The header of each product page shows the graphic behind the headline of that product's login page. Use the product's own drawing, colours and movement; never redraw it or make up a new one for ASH.
- ARAH and AIROV follow the light and dark switch. SeabedAI and Smart GeoRisk always use their night colours.
- Only the crop changes. From 1024px wide the graphic is on the left and fades out before the logo; on smaller screens it fills the header and fades out above the words. What moves stays inside the clear part.
- The block on the home page brings the four together in 3D: ARAH's city on the land, AIROV's contours on the water, SeabedAI's sand on the seabed and Smart GeoRisk's relief on the cut face. Each depth carries its product's symbol, which links to that product's page.
- The graphics carry no information that isn't in words too, so they are hidden from screen readers. With reduced motion they hold still.
- The graphics belong on the website. The cover of these docs is plain.

## Iconography

- Line icons on a 24px grid, 2px stroke, round caps and joins, no fill, drawn inline as SVG with `stroke="currentColor"` so they take the text colour. They come from Lucide (lucide.dev, ISC License): take any new icon from Lucide, so it matches.
- Default size 16px (`size-4`) beside 13–14px text, 20px (`size-5`) beside 16px text and in large buttons. A confirmation tick uses a 2.5px stroke.
- Icon-only buttons always have an `aria-label` and a tooltip with the same words (`data-tip`).
- In the Products menu a product shows an arrow on hover and focus: it leads to another page. Buttons that act in place take no arrow.
