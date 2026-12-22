"""Writes project/tokens.json and project/developers.md for the ASH design system.

Colour values are read from website/src/styles.css every run; usage notes, type, spacing, radius,
shadow and size come from the tables below (edit them here). Writes build/source/tokens.json and developers.md.
"""
import json, pathlib, re, sys

import datetime
HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "source"
PLATFORM = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent.parent / "website"
TODAY = datetime.date.today().isoformat()

# ── Colour ── (name, dark, light, usage)  — order as in src/styles.css
# {mode:colour/ground} in a usage note becomes the real contrast figure on every build, e.g. {light:color-sea/color-trench}.
# {mode:colour/ground@10} puts the colour on its own 10% tint over the ground (a pill).
COLORS = [
    ("color-signature", "#00338f", "#00338f",
     "Signature Blue, shared by every ASH product: large brand moments. It is the descriptor in the ASH logo, the label of the sign-in button on the two dark product headers and large mono readouts on `color-trench` ({light:color-signature/color-trench}). Never text in dark mode ({dark:color-signature/color-trench} on `color-trench`)."),
    ("color-sea", "#026be3", "#026be3",
     "Sea Blue, the ASH letters by day. Fills of primary buttons (white label, 4.98:1), avatars and the pressed mode switch in light mode; the current-page underline of `.nav-link` and `.tab` in light mode; the slider fill; the routes and lights of the login graphics by day. Not text in dark mode ({dark:color-sea/color-trench} on `color-trench`)."),
    ("color-electric", "#00ccff", "#0079a8",
     "Electric Cyan, the ASH letters at night. Focus outline on every control, selection, the current-page underline in dark mode, signal text, and the lights of the login graphics at night. As text it reads on every surface in both modes ({light:color-electric/color-abyss} on `color-abyss` by day). The two deepest grounds are always in dark mode, so they use the bright value."),
    ("color-aqua", "#45d6c5", "#00857a",
     "Aqua Teal, an ASH brand colour shared by every product. A brand colour only: never a status. Done, approved and healthy are `color-ok`. Text reads on `color-trench` and `color-hull` in both modes ({light:color-aqua/color-trench} light); in light mode it misses 4.5:1 on `color-abyss` ({light:color-aqua/color-abyss}), so keep it off the page ground there."),
    ("color-ice", "#edf3f8", "#0a1a25",
     "Near-white in dark mode, deep navy in light: the text and icon colour on `color-abyss`, `color-trench` and `color-hull` (at least {dark:color-ice/color-hull} in both modes). At low opacity it draws every hairline (7–15%) and tint (3–10%). Secondary text is this at 55–80%."),
    ("color-abyss", "#10253a", "#f4f8fa",
     "Page background: an evening sky in dark mode, a pale daylight sky in light. Lighter at night than any product's page, because ASH stands above them. Also the text colour on light fills: tooltips (on `color-ice`) and the switched-on toggle."),
    ("color-trench", "#142c44", "#ffffff",
     "Panels, dialogs and cards (`.panel`, `.dialog`)."),
    ("color-hull", "#1a3650", "#ffffff",
     "Raised layers: menus, toasts, raised controls."),
    ("color-road", "#10253a", "#f4f8fa",
     "The first depth, **ARAH**: the land. The same value as `color-abyss` in both modes, so ARAH's header and the page are one. It takes the page's own text colour."),
    ("color-water", "#0c3350", "#cdeaf7",
     "The second depth, **AIROV**: the water, light by day and deep blue at night. Dark text by day, near-white at night."),
    ("color-seabed", "#03253f", "#03253f",
     "The third depth, **SeabedAI**: the seabed, in the deep ocean blue of its login page, the same in both modes. Its header is lighter at the top, where the light comes down. It takes white text and the reversed logo."),
    ("color-subsurface", "#100a07", "#100a07",
     "The fourth depth, **Smart GeoRisk**: below the seabed, in the dark chocolate of its login page, the same in both modes. It takes white text and the reversed logo."),
    ("color-ok", "#4ade80", "#15803d",
     "Green: done, valid, approved, live. `.pill-live`, `.callout-ok`, the switched-on `.toggle` (80% fill at night, solid by day) and the success toast's tick. A system colour: never swap in a brand colour (Aqua Teal, Sea Blue, Electric Cyan) for it. Text reads on every surface in both modes (at least {dark:color-ok/color-hull} dark, {light:color-ok/color-abyss} light). By day it is {light:color-ok/color-trench@10} on its own 10% pill tint over white, just under 4.5:1: kept and flagged."),
    ("color-warn", "#fbbf24", "#b45309",
     "Amber: needs attention, waiting, caution (`.pill-warn`, `.callout-warn`, a figure in a summary card that needs a look). Text reads on every surface in both modes (at least {dark:color-warn/color-hull} dark, {light:color-warn/color-abyss} light). By day it is {light:color-warn/color-trench@10} on its own 10% pill tint over white, just under 4.5:1: kept and flagged."),
    ("color-alert", "#f87171", "#c8323f",
     "Red: blocked, missing, errors and destructive actions (`.btn-danger`, `.pill-alert`, `.callout-alert`, invalid fields, a summary card that needs action). Text reads on every surface in both modes (at least {dark:color-alert/color-hull} dark, {light:color-alert/color-abyss} light)."),
    ("color-info", "#a5b4fc", "#4f46e5",
     "Indigo: information and in review (`.pill-info`, `.callout-info`, the info toast's icon). A system colour, kept apart from the brand blues so information never reads as a brand moment or a selection. Text reads on every surface in both modes (at least {dark:color-info/color-hull} dark, {light:color-info/color-abyss} light)."),
    ("color-ok-mark", "#4ade80", "#16a34a",
     "Solid green mark: the `.state-done` circle, the done tone of `.progress` and live dots by day. Brighter than text-safe `color-ok` by day, because it is a shape, not text: {light:color-ok-mark/color-trench} on white. Its icon is `color-on-mark`."),
    ("color-warn-mark", "#fbbf24", "#f59e0b",
     "Solid amber mark: the `.state-attention` circle. Its icon is always ink (`#0B1220`), never white. By day the circle itself is {light:color-warn-mark/color-trench} on white, so the icon, not the fill, carries the meaning; never use it without one."),
    ("color-alert-mark", "#f87171", "#dc2626",
     "Solid red mark: the `.state-blocked` circle. {light:color-alert-mark/color-trench} on white by day. Its icon is `color-on-mark`."),
    ("color-on-mark", "#0b1220", "#ffffff",
     "The icon on a solid green or red mark: ink at night ({dark:color-on-mark/color-ok-mark} on `color-ok-mark`), white by day ({light:color-on-mark/color-ok-mark} on `color-ok-mark`, {light:color-on-mark/color-alert-mark} on `color-alert-mark`). Amber marks always take ink."),
    ("color-mist", "#9db0c4", "#566a7a",
     "Neutral metadata. Text reads on every surface in both modes (at least {light:color-mist/color-abyss} by day, {dark:color-mist/color-hull} at night)."),
    ("color-shade", "#000000", "rgba(10, 26, 37, 0.4)",
     "Drop-shadow colour, used through the `shadow-*` tokens. Light mode: deep navy at 40%."),
]


# ── Sync colour values with website/src/styles.css ─────────────────────────
def _norm(v):
    v = v.strip()
    m = re.fullmatch(r"#([0-9a-fA-F]{3})", v)
    if m: v = "#" + "".join(c * 2 for c in m.group(1))
    m = re.fullmatch(r"rgba?\(\s*([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)\s*(?:[/,]\s*([\d.]+))?\s*\)", v)
    if m:
        r, g, b, a = m.groups()
        return f"rgba({r}, {g}, {b}, {a})" if a else f"rgb({r}, {g}, {b})"
    return v.lower()
def _vars(block):
    return {k: _norm(v) for k, v in re.findall(r"(--color-[\w-]+)\s*:\s*([^;]+);", block)}
_css = (PLATFORM / "src/styles.css").read_text()
_dark_block = re.search(r"@theme static\s*\{(.*?)\n\}", _css, re.S)
_light_block = re.search(r'\[data-color-mode="light"\]\s*\{(.*?)\}', _css, re.S)
if not _dark_block or not _light_block: sys.exit("Could not find the colour blocks in website/src/styles.css")
_dark, _light = _vars(_dark_block.group(1)), _vars(_light_block.group(1))
_known = {n for n, *_ in COLORS}
for _n in sorted(set(k[2:] for k in _dark) - _known):
    print(f"NOTE: {_n} is in website/src/styles.css but has no row in COLORS: add one with a usage note.")
_synced = []
for _i, (_n, _d, _l, _u) in enumerate(COLORS):
    if "--" + _n not in _dark:
        print(f"NOTE: {_n} is not in website/src/styles.css any more; kept as it was."); continue
    _nd = _dark["--" + _n]; _nl = _light.get("--" + _n, _nd)
    if (_nd, _nl) != (_d, _l): print(f"UPDATED {_n}: dark {_d} -> {_nd}, light {_l} -> {_nl}. Check its usage note (contrast figures).")
    _synced.append((_n, _nd, _nl, _u))
# Contrast figures in the usage notes, worked out from the values themselves
_val = {n: {"dark": d, "light": l} for n, d, l, _ in _synced}
def _rgb(h): return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
def _lum(c):
    f = lambda x: x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])
def _figure(m):
    mode, fg, bg, tint = m.group(1), _rgb(_val[m.group(2)][m.group(1)]), _rgb(_val[m.group(3)][m.group(1)]), m.group(4)
    if tint: bg = [f * int(tint) / 100 + b * (1 - int(tint) / 100) for f, b in zip(fg, bg)]
    a, b = _lum(fg), _lum(bg)
    return f"{(max(a, b) + 0.05) / (min(a, b) + 0.05):.2f}:1"
COLORS = [(n, d, l, re.sub(r"\{(dark|light):([\w-]+)/([\w-]+)(?:@(\d+))?\}", _figure, u)) for n, d, l, u in _synced]

FONTS = [
    {"family": "Archivo", "file": "fonts/archivo-variable.woff2", "weight": "100 900", "style": "normal"},
    {"family": "JetBrains Mono", "file": "fonts/jetbrains-mono-variable.woff2", "weight": "100 800", "style": "normal"},
]
FAMILIES = {
    "sans": "\"Archivo\", ui-sans-serif, system-ui, sans-serif",
    "mono": "\"JetBrains Mono\", ui-monospace, SFMono-Regular, Menlo, monospace",
}

def st(name, size, lh, weight, sample, usage, ls=None, family=None):
    s = {"name": name, "fontSize": size, "lineHeight": lh, "fontWeight": weight}
    if ls: s["letterSpacing"] = ls
    if family: s["family"] = family
    s["sample"] = sample
    s["usage"] = usage
    return s

TYPE_GROUPS = [
    {"name": "Display", "family": "sans", "styles": [
        st("type-display", "2.75rem", 1.08, 600, "From the road to below the seabed",
           "A page's headline, at font-stretch 125%. The home page uses its own, larger size. Fluid on the page: clamp(1.75rem, 2.8vw, 2.75rem); 2.75rem is its largest size.", ls="-0.025em"),
        st("type-page-title", "2rem", 1.25, 600, "No requests yet",
           "The one headline of a page or empty state, at font-stretch 112%.", ls="-0.01em"),
        st("type-brand-title", "1.8rem", 1.25, 600, "ARAH",
           "A product's name at the top of its login page, at font-stretch 112%. The website itself doesn't use it.", ls="-0.01em"),
    ]},
    {"name": "Headings", "family": "sans", "styles": [
        st("type-title-xl", "20px", "28px", 600, "Products", "Heading of a main area of a page."),
        st("type-title-lg", "18px", "28px", 600, "Remove access?", "Dialog titles, state headings, names on cards."),
        st("type-title", "16px", "24px", 600, "Choose a product", "`.panel-title`: panel and step headings."),
    ]},
    {"name": "Text", "family": "sans", "styles": [
        st("type-lead", "17px", 1.375, 400, "Road navigation and live traffic.",
           "The line about a product. In a product header it is larger and fluid (`.band-about`, `--about`): 20px on a phone to 24px on a large screen, in the header's `--soft` text colour."),
        st("type-body-lg", "16px", 1.625, 400, "One page that leads to every ASH product.",
           "Paragraph under a page title, `color-ice` at 65%."),
        st("type-body", "14px", "20px", 400, "Each product has its own login page and its own accounts.",
           "Default UI text: fields, list rows, menu items (500), toasts. Explanatory paragraphs in panels and dialogs use line height 1.625."),
        st("type-button", "14px", "20px", 600, "Request access", "`.btn` labels; `.btn-sm` is 13px, `.btn-lg` 16px."),
        st("type-label", "13px", 1.5, 500, "Work email", "`.field-label`, `.pill` text, `.btn-sm` labels."),
        st("type-caption", "12px", "16px", 400, "Approved by your administrator",
           "Stat labels (`.eyebrow-stat`), definition labels in the account menu, tooltip text (500)."),
        st("type-micro", "11px", 1.5, 500, "Auto", "Toggle labels (`.toggle`)."),
    ]},
    {"name": "Mono", "family": "mono", "styles": [
        st("type-mono", "13px", 1.5, 400, "REQ-2026-0412",
           "Read-only values in `.value-box`: request IDs, addresses, coordinates, API keys."),
        st("type-mono-data", "18px", "28px", 400, "128",
           "Large counters and readouts (people, products, requests): `color-electric` in dark mode, `color-signature` in light."),
        st("type-mono-overlay", "11px", 1.5, 400, "-42.5 m · 98%",
           "Small labels on a map or a login graphic: depths, distances, confidence."),
    ]},
]

SPACING = [
    ("space-0_5", "2px", "Inset of the mode switch and the account button (`p-0.5`)."),
    ("space-1", "4px", "Value-box inset; gap between nav links."),
    ("space-1_5", "6px", "Icon–label gap in `.btn-sm` and `.tab`; gap from a field label to its field; tooltip offset."),
    ("space-2", "8px", "Icon–label gap in buttons and pills; gap between header controls on phones."),
    ("space-2_5", "10px", "Menu-item padding and icon gap; toggle label padding."),
    ("space-3", "12px", "Side padding of fields, `.btn-sm` and nav links; gap between cards and between dialog buttons."),
    ("space-4", "16px", "Side padding of `.btn` and toasts; page gutter on phones; gap between form rows."),
    ("space-5", "20px", "Panel padding (`.panel p-5`)."),
    ("space-6", "24px", "Dialog padding; `.btn-lg` side padding; page gutter from 1024px; gap above dialog buttons."),
    ("space-8", "32px", "Gap between large page blocks."),
    ("space-10", "40px", "Gap between page sections."),
    ("space-12", "48px", "Gap from a page intro to its content (`mt-12`)."),
    ("space-14", "56px", "Top and bottom padding of a page section on phones (`py-14`)."),
    ("space-24", "96px", "Top and bottom padding of a page section from 1024px (`lg:py-24`)."),
]

RADIUS = [
    ("radius-sm", "4px", "Focus outline of the logo link; small inline marks."),
    ("radius-md", "6px", "`.btn-sm`, tooltips, the role chip."),
    ("radius-lg", "8px", "`.btn`, `.field`, `.value-box`, `.menu-item`, `.nav-link`, the focus outline of a band."),
    ("radius-xl", "12px", "`.menu` and toasts."),
    ("radius-2xl", "16px", "`.panel` and `.dialog`."),
    ("radius-full", "9999px", "`.pill`, `.toggle`, `.mode-switch`, avatars, live dots."),
]

SIZE = [
    ("size-toggle", "24px", "Height of `.toggle`."),
    ("size-pill", "28px", "Height of `.pill`; avatars and mode-switch buttons."),
    ("size-control-sm", "32px", "Height of `.btn-sm` (and width of `.btn-sm.btn-icon`)."),
    ("size-control", "40px", "Default height of `.btn`, `.field`, `.value-box` and `.tab`."),
    ("size-control-lg", "48px", "Height of `.btn-lg`: the one main action of an empty state."),
    ("size-header", "64px", "Height of a page header with navigation. The website's own header is a pill in an open strip (`--header`): 76px, 96px from 1024px wide."),
]

def sh(alpha_dark, alpha_light, parts):
    d = ", ".join(p.format(c=f"rgba(0, 0, 0, {alpha_dark})") for p in parts)
    l = ", ".join(p.format(c=f"rgba(10, 26, 37, {alpha_light})") for p in parts)
    return d, l
SM = ["0 1px 3px 0 {c}", "0 1px 2px -1px {c}"]
LG = ["0 10px 15px -3px {c}", "0 4px 6px -4px {c}"]
XL = ["0 20px 25px -5px {c}", "0 8px 10px -6px {c}"]
X2 = ["0 25px 50px -12px {c}"]
tip = sh(0.3, 0.12, LG)
dlg = sh(0.5, 0.2, X2)
toast = sh(0.4, 0.16, X2)
SHADOW = [
    ("shadow-panel", "none", ", ".join(p.format(c="rgba(10, 26, 37, 0.04)") for p in SM),
     "`.panel` in light mode (Tailwind `shadow-sm shadow-shade/10`). Dark mode separates panels with a hairline only."),
    ("shadow-tip", tip[0], tip[1], "Tooltips (`shadow-lg shadow-shade/30`)."),
    ("shadow-menu", X2[0].format(c="rgba(0, 0, 0, 0.4)"), ", ".join(p.format(c="rgba(10, 26, 37, 0.1)") for p in XL),
     "`.menu` (dark `shadow-2xl shadow-shade/40`, light `shadow-xl shadow-shade/25`)."),
    ("shadow-toast", toast[0], toast[1], "Toasts (`shadow-2xl shadow-shade/40`)."),
    ("shadow-dialog", dlg[0], dlg[1], "`.dialog` (`shadow-2xl shadow-shade/50`)."),
]

tokens = {
    "name": "ASH",
    "version": 1,
    "meta": {"source": "website", "paths": {"tokens": ["website/src/styles.css"], "fonts": ["website/assets/fonts"], "assets": ["website/assets/img"]}, "synced": TODAY},
    "color": {
        "note": "The ASH website uses both sets: light by default, dark at night, and always dark on its two deepest grounds and the footer. Names match the Tailwind v4 theme in src/styles.css, so `--color-sea` here is `bg-sea` there. Names describe a role, so in light mode `color-ice` is the dark text colour and `color-abyss` the light page.",
        "themes": [{"id": "dark", "name": "Dark"}, {"id": "light", "name": "Light"}],
        "tokens": [{"name": n, "value": {"dark": d, "light": l}, "usage": u} for n, d, l, u in COLORS],
    },
    "type": {"fonts": FONTS, "families": FAMILIES, "groups": TYPE_GROUPS},
    "spacing": {"note": "Tailwind's 4px scale (`--spacing: 0.25rem`). A token's number is the Tailwind step, with `_` for the point: `space-1_5` is `gap-1.5`, 6px.",
                "tokens": [{"name": n, "value": v, "usage": u} for n, v, u in SPACING]},
    "radius": {"note": "Tailwind v4's radius scale, same names.", "tokens": [{"name": n, "value": v, "usage": u} for n, v, u in RADIUS]},
    "shadow": {"note": "Only floating layers cast shadows. Shadow colour is `color-shade` at the strength each note gives.",
               "tokens": [{"name": n, "value": {"dark": d, "light": l}, "usage": u} for n, d, l, u in SHADOW]},
    "size": {"note": "Fixed heights of controls and the header.", "tokens": [{"name": n, "value": v, "usage": u} for n, v, u in SIZE]},
}

proj = SOURCE
proj.mkdir(parents=True, exist_ok=True)
(proj / "tokens.json").write_text(json.dumps(tokens, indent=2, ensure_ascii=False) + "\n")

# ── developers.md: copy-ready snippets generated from the same data ──
def up(h):  # keep hex uppercase in code, as in styles.css
    return h.upper() if h.startswith("#") else h
def short(n): return n[len("color-"):]
def ts_key(n):   # quote keys that aren't plain identifiers (ok-mark), so the file is valid TypeScript
    k = short(n); return k if re.fullmatch(r"[A-Za-z_$][\w$]*", k) else f"'{k}'"

w = max(len(n) for n, *_ in COLORS)
ROLE = {"color-signature": "Signature Blue", "color-sea": "Sea Blue: primary actions", "color-electric": "Electric Cyan: focus, selection",
        "color-aqua": "Aqua Teal: brand, never a status", "color-ice": "text; hairlines and tints at low opacity", "color-abyss": "page background",
        "color-road": "first depth: ARAH", "color-water": "second depth: AIROV", "color-seabed": "third depth: SeabedAI", "color-subsurface": "fourth depth: Smart GeoRisk",
        "color-trench": "panels, dialogs", "color-hull": "menus, toasts, raised controls",
        "color-ok": "done, valid, approved",
        "color-warn": "needs attention, waiting", "color-alert": "blocked, errors, destructive actions",
        "color-info": "information, in review", "color-ok-mark": "solid mark: done", "color-warn-mark": "solid mark: needs attention",
        "color-alert-mark": "solid mark: blocked", "color-on-mark": "icon on a solid mark", "color-mist": "neutral metadata", "color-shade": "shadow colour"}
dark_vars = "\n".join(f"  --{n}: {up(d)};{' ' * (w - len(n))} /* {ROLE[n]} */" for n, d, l, u in COLORS)
light_vars = "\n".join(f"  --{n}: {up(l)};" for n, d, l, u in COLORS if l != d)
dark_restore = "\n".join(f"  --{n}: {up(d)};" for n, d, l, u in COLORS if l != d)
shadow_dark = "\n".join(f"  --{n}: {d};" for n, d, l, u in SHADOW)
shadow_light = "\n".join(f"  --{n}: {l};" for n, d, l, u in SHADOW)
radius_css = "\n".join(f"  --{n}: {v};" for n, v, u in RADIUS)
space_css = "\n".join(f"  --{n}: {v};" for n, v, u in SPACING)
size_css = "\n".join(f"  --{n}: {v};" for n, v, u in SIZE)

ts_dark = ",\n".join(f"    {ts_key(n)}: '{up(d)}'" for n, d, l, u in COLORS)
ts_light = ",\n".join(f"    {ts_key(n)}: '{up(l)}'" for n, d, l, u in COLORS)

def dtcg_colors(idx):
    return {short(c[0]): {"$type": "color", "$value": up(c[idx])} for c in COLORS}
dtcg = {
    "dark": {"color": dtcg_colors(1)},
    "light": {"color": dtcg_colors(2)},
    "global": {
        "spacing": {n.replace("space-", ""): {"$type": "dimension", "$value": v} for n, v, u in SPACING},
        "radius": {n.replace("radius-", ""): {"$type": "dimension", "$value": v} for n, v, u in RADIUS},
        "size": {n.replace("size-", ""): {"$type": "dimension", "$value": v} for n, v, u in SIZE},
        "font": {
            "sans": {"$type": "fontFamily", "$value": ["Archivo", "ui-sans-serif", "system-ui", "sans-serif"]},
            "mono": {"$type": "fontFamily", "$value": ["JetBrains Mono", "ui-monospace", "SFMono-Regular", "Menlo", "monospace"]},
        },
    },
}

import re
dtcg_text = re.sub(r'\{\n\s+("\$type": [^\n]+),\n\s+("\$value": [^\n]+)\n\s+\}', r'{ \1, \2 }', json.dumps(dtcg, indent=2))
dtcg_text = re.sub(r'\[\n\s+([^\]]+?)\n\s+\]', lambda m: '[' + ' '.join(x.strip() for x in m.group(1).splitlines()) + ']', dtcg_text)
dev = f"""# For developers

Everything on this page is ready to copy. The values match `website/src/styles.css`; rebuild with `build/build.py` when website changes.

## What to take

| You need | Take |
| --- | --- |
| Every token as data (for scripts, Style Dictionary, a Figma plugin) | `project/tokens.json`, or the DTCG block below |
| CSS variables for a Tailwind v4 app (the ASH stack) | The `@theme` block below → your `src/styles.css` |
| CSS variables without Tailwind | The plain CSS block below, or `project/tokens.css` (the page builds it; it uses `data-theme` instead of `data-color-mode`) |
| Colours in canvas, D3 or WebGL code (maps and charts) | The TypeScript block below |
| Component styles without Tailwind | `project/components/bundle.css` (plain CSS, light mode included) |
| Fonts | `project/fonts/archivo-variable.woff2`, `project/fonts/jetbrains-mono-variable.woff2` (both SIL Open Font License) |
| Logos | The **Assets** page → Logos |

Colour mode is an attribute on `<html>`: `data-color-mode="light"` (the default) or `"dark"`. Put `data-color-mode="dark"` on any element to keep it dark inside a light page.

## Tailwind v4 (`src/styles.css`)

Paste after `@import "tailwindcss";`. This gives you `bg-sea`, `text-ice/70`, `border-electric`, `rounded-2xl` and so on. Tailwind's default spacing and radius scales already match the ASH ones, so only colours and fonts are declared. Shadows stay Tailwind utilities tinted with `shade`, e.g. `shadow-2xl shadow-shade/50`.

```css
@custom-variant light (&:where([data-color-mode="light"], [data-color-mode="light"] *):not(:where([data-color-mode="dark"], [data-color-mode="dark"] *)));

@font-face {{
  font-family: "Archivo";
  src: url("/fonts/archivo-variable.woff2") format("woff2");
  font-weight: 100 900;
  font-stretch: 62% 125%;
  font-display: swap;
}}
@font-face {{
  font-family: "JetBrains Mono";
  src: url("/fonts/jetbrains-mono-variable.woff2") format("woff2");
  font-weight: 100 800;
  font-display: swap;
}}

/* Dark-mode values. "static" keeps every variable in the CSS, so scripts can read them. */
@theme static {{
{dark_vars}
}}

@theme {{
  --font-sans: {FAMILIES['sans']};
  --font-mono: {FAMILIES['mono']};
}}

@layer base {{
  html {{ color-scheme: dark; }}
  [data-color-mode="light"] {{
    color-scheme: light;
{chr(10).join('  ' + l for l in light_vars.splitlines())}
  }}
  [data-color-mode="dark"] {{
    color-scheme: dark;
{chr(10).join('  ' + l for l in dark_restore.splitlines())}
    color: var(--color-ice);
  }}
  body {{ @apply bg-abyss font-sans text-ice antialiased; }}
}}
```

## Plain CSS variables (no Tailwind)

```css
:root,
[data-color-mode="dark"] {{
{dark_vars}
{shadow_dark}
}}

[data-color-mode="light"] {{
{light_vars}
{shadow_light}
}}

:root {{
  --font-sans: {FAMILIES['sans']};
  --font-mono: {FAMILIES['mono']};
{radius_css}
{size_css}
  /* spacing: Tailwind's 4px scale; space-1_5 = gap-1.5 = 6px */
{space_css}
}}
```

## TypeScript (canvas, D3, WebGL)

Canvas drawings can't read CSS variables, so maps and charts drawn on a canvas keep their own palette. Use this object and redraw when the mode changes.

```ts
export type ColorMode = 'dark' | 'light';

export const ASH_COLORS = {{
  dark: {{
{ts_dark},
  }},
  light: {{
{ts_light},
  }},
}} as const satisfies Record<ColorMode, Record<string, string>>;

// Live dots by day use the solid mark green, brighter than text-safe ok.
export const LIVE_MARK_LIGHT = ASH_COLORS.light['ok-mark'];

export const colorsFor = (mode: ColorMode) => ASH_COLORS[mode];
```

## Design-token JSON (W3C DTCG)

For Style Dictionary, or Tokens Studio if the team ever wants the same values in Figma. `dark` and `light` are token sets; `global` holds the values shared by both.

```json
{dtcg_text}
```

## Which class uses which token

| Class | Uses |
| --- | --- |
| `.band` | `color-road`, `color-water`, `color-seabed` or `color-subsurface` as its ground, from `.band-road`, `.band-water`, `.band-seabed`, `.band-subsurface` |
| `.btn-primary` | `color-sea` fill, white label; hover `#0A78F2`, pressed `#0560C9` |
| `.btn-secondary` | `color-ice` at 6% fill, 10% border (light: `color-trench` fill, 15% border) |
| `.btn-ghost` | `color-ice` at 70% text (light 80%); 6% fill on hover |
| `.btn-danger` | `color-alert` text, 10% fill, 35% border |
| `.panel` | `color-trench`, `radius-2xl`, `color-ice` 7% border, `shadow-panel` |
| `.field` | `color-abyss` at 70%, `radius-lg`, `size-control`; focus `color-electric` border + 4px ring at 15% |
| `.pill-live` / `-warn` / `-alert` / `-info` | `color-ok` / `color-warn` / `color-alert` / `color-info` as text, 10% fill, 30% border |
| `.nav-link`, `.tab` | current item underline `color-electric` (dark) / `color-sea` (light) |
| `.toggle` | on: `color-ok` fill (80% at night), `color-abyss` label |
| `.state-done` / `-attention` / `-blocked` | `color-ok-mark` / `color-warn-mark` / `color-alert-mark` fill; icon `color-on-mark` (always ink on amber) |
| `.callout-ok` / `-warn` / `-info` / `-alert` | a soft fill of that status colour, no border; `.callout-alert` is warmed toward `color-warn` |
| `.menu`, toast | `color-hull`, `radius-xl`, `shadow-menu` / `shadow-toast` |
| `.dialog` | `color-trench`, `radius-2xl`, `shadow-dialog` |
| Focus (every control) | 2px solid `color-electric` outline, 2px offset |

## Colour mode

In any framework, keep the mode in your state or a small service that writes `data-color-mode` on `<html>` and saves the choice under `ash.colorMode`. Keep this in the `<head>` of `index.html` so the first paint is already in the right mode:

```html
<script>
  (function () {{
    var m = null;
    try {{ m = localStorage.getItem('ash.colorMode'); }} catch (e) {{}}
    document.documentElement.dataset.colorMode = m === 'dark' ? 'dark' : 'light';
  }})();
</script>
```
"""
(proj / "developers.md").write_text(dev)
print("ok", len(json.dumps(tokens)), len(dev))
