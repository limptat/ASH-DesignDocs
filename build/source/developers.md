# For developers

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

Colour mode is an attribute on `<html>`: `data-color-mode="light"` (the ASH website's default) or `"dark"`. Put `data-color-mode="dark"` on any element to keep it dark inside a light page.

## Tailwind v4 (`src/styles.css`)

Paste after `@import "tailwindcss";`. This gives you `bg-sea`, `text-ice/70`, `border-electric`, `rounded-2xl` and so on. Tailwind's default spacing and radius scales already match the ASH ones, so only colours and fonts are declared. Shadows stay Tailwind utilities tinted with `shade`, e.g. `shadow-2xl shadow-shade/50`.

```css
@custom-variant light (&:where([data-color-mode="light"], [data-color-mode="light"] *):not(:where([data-color-mode="dark"], [data-color-mode="dark"] *)));

@font-face {
  font-family: "Archivo";
  src: url("/fonts/archivo-variable.woff2") format("woff2");
  font-weight: 100 900;
  font-stretch: 62% 125%;
  font-display: swap;
}
@font-face {
  font-family: "JetBrains Mono";
  src: url("/fonts/jetbrains-mono-variable.woff2") format("woff2");
  font-weight: 100 800;
  font-display: swap;
}

/* Dark-mode values. "static" keeps every variable in the CSS, so scripts can read them. */
@theme static {
  --color-signature: #00338F;  /* Signature Blue */
  --color-sea: #026BE3;        /* Sea Blue: primary actions */
  --color-electric: #00CCFF;   /* Electric Cyan: focus, selection */
  --color-aqua: #45D6C5;       /* Aqua Teal: brand, never a status */
  --color-ice: #EDF3F8;        /* text; hairlines and tints at low opacity */
  --color-abyss: #10253A;      /* page background */
  --color-trench: #142C44;     /* panels, dialogs */
  --color-hull: #1A3650;       /* menus, toasts, raised controls */
  --color-road: #10253A;       /* first depth: ARAH */
  --color-water: #0A2E4C;      /* second depth: AIROV */
  --color-seabed: #001F5C;     /* third depth: SeabedAI */
  --color-subsurface: #030D14; /* fourth depth: Smart GeoRisk */
  --color-ok: #4ADE80;         /* done, valid, approved */
  --color-warn: #FBBF24;       /* needs attention, waiting */
  --color-alert: #F87171;      /* blocked, errors, destructive actions */
  --color-info: #A5B4FC;       /* information, in review */
  --color-ok-mark: #4ADE80;    /* solid mark: done */
  --color-warn-mark: #FBBF24;  /* solid mark: needs attention */
  --color-alert-mark: #F87171; /* solid mark: blocked */
  --color-on-mark: #0B1220;    /* icon on a solid mark */
  --color-mist: #9DB0C4;       /* neutral metadata */
  --color-shade: #000000;      /* shadow colour */
}

@theme {
  --font-sans: "Archivo", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
}

@layer base {
  html { color-scheme: dark; }
  [data-color-mode="light"] {
    color-scheme: light;
    --color-electric: #0079A8;
    --color-aqua: #00857A;
    --color-ice: #0A1A25;
    --color-abyss: #F4F8FA;
    --color-trench: #FFFFFF;
    --color-hull: #FFFFFF;
    --color-road: #F4F8FA;
    --color-water: #CDEAF7;
    --color-seabed: #00338F;
    --color-subsurface: #04111A;
    --color-ok: #15803D;
    --color-warn: #B45309;
    --color-alert: #C8323F;
    --color-info: #4F46E5;
    --color-ok-mark: #16A34A;
    --color-warn-mark: #F59E0B;
    --color-alert-mark: #DC2626;
    --color-on-mark: #FFFFFF;
    --color-mist: #566A7A;
    --color-shade: rgba(10, 26, 37, 0.4);
  }
  [data-color-mode="dark"] {
    color-scheme: dark;
    --color-electric: #00CCFF;
    --color-aqua: #45D6C5;
    --color-ice: #EDF3F8;
    --color-abyss: #10253A;
    --color-trench: #142C44;
    --color-hull: #1A3650;
    --color-road: #10253A;
    --color-water: #0A2E4C;
    --color-seabed: #001F5C;
    --color-subsurface: #030D14;
    --color-ok: #4ADE80;
    --color-warn: #FBBF24;
    --color-alert: #F87171;
    --color-info: #A5B4FC;
    --color-ok-mark: #4ADE80;
    --color-warn-mark: #FBBF24;
    --color-alert-mark: #F87171;
    --color-on-mark: #0B1220;
    --color-mist: #9DB0C4;
    --color-shade: #000000;
    color: var(--color-ice);
  }
  body { @apply bg-abyss font-sans text-ice antialiased; }
}
```

## Plain CSS variables (no Tailwind)

```css
:root,
[data-color-mode="dark"] {
  --color-signature: #00338F;  /* Signature Blue */
  --color-sea: #026BE3;        /* Sea Blue: primary actions */
  --color-electric: #00CCFF;   /* Electric Cyan: focus, selection */
  --color-aqua: #45D6C5;       /* Aqua Teal: brand, never a status */
  --color-ice: #EDF3F8;        /* text; hairlines and tints at low opacity */
  --color-abyss: #10253A;      /* page background */
  --color-trench: #142C44;     /* panels, dialogs */
  --color-hull: #1A3650;       /* menus, toasts, raised controls */
  --color-road: #10253A;       /* first depth: ARAH */
  --color-water: #0A2E4C;      /* second depth: AIROV */
  --color-seabed: #001F5C;     /* third depth: SeabedAI */
  --color-subsurface: #030D14; /* fourth depth: Smart GeoRisk */
  --color-ok: #4ADE80;         /* done, valid, approved */
  --color-warn: #FBBF24;       /* needs attention, waiting */
  --color-alert: #F87171;      /* blocked, errors, destructive actions */
  --color-info: #A5B4FC;       /* information, in review */
  --color-ok-mark: #4ADE80;    /* solid mark: done */
  --color-warn-mark: #FBBF24;  /* solid mark: needs attention */
  --color-alert-mark: #F87171; /* solid mark: blocked */
  --color-on-mark: #0B1220;    /* icon on a solid mark */
  --color-mist: #9DB0C4;       /* neutral metadata */
  --color-shade: #000000;      /* shadow colour */
  --shadow-panel: none;
  --shadow-tip: 0 10px 15px -3px rgba(0, 0, 0, 0.3), 0 4px 6px -4px rgba(0, 0, 0, 0.3);
  --shadow-menu: 0 25px 50px -12px rgba(0, 0, 0, 0.4);
  --shadow-toast: 0 25px 50px -12px rgba(0, 0, 0, 0.4);
  --shadow-dialog: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
}

[data-color-mode="light"] {
  --color-electric: #0079A8;
  --color-aqua: #00857A;
  --color-ice: #0A1A25;
  --color-abyss: #F4F8FA;
  --color-trench: #FFFFFF;
  --color-hull: #FFFFFF;
  --color-road: #F4F8FA;
  --color-water: #CDEAF7;
  --color-seabed: #00338F;
  --color-subsurface: #04111A;
  --color-ok: #15803D;
  --color-warn: #B45309;
  --color-alert: #C8323F;
  --color-info: #4F46E5;
  --color-ok-mark: #16A34A;
  --color-warn-mark: #F59E0B;
  --color-alert-mark: #DC2626;
  --color-on-mark: #FFFFFF;
  --color-mist: #566A7A;
  --color-shade: rgba(10, 26, 37, 0.4);
  --shadow-panel: 0 1px 3px 0 rgba(10, 26, 37, 0.04), 0 1px 2px -1px rgba(10, 26, 37, 0.04);
  --shadow-tip: 0 10px 15px -3px rgba(10, 26, 37, 0.12), 0 4px 6px -4px rgba(10, 26, 37, 0.12);
  --shadow-menu: 0 20px 25px -5px rgba(10, 26, 37, 0.1), 0 8px 10px -6px rgba(10, 26, 37, 0.1);
  --shadow-toast: 0 25px 50px -12px rgba(10, 26, 37, 0.16);
  --shadow-dialog: 0 25px 50px -12px rgba(10, 26, 37, 0.2);
}

:root {
  --font-sans: "Archivo", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
  --radius-sm: 4px;
  --radius-md: 6px;
  --radius-lg: 8px;
  --radius-xl: 12px;
  --radius-2xl: 16px;
  --radius-full: 9999px;
  --size-toggle: 24px;
  --size-pill: 28px;
  --size-control-sm: 32px;
  --size-control: 40px;
  --size-control-lg: 48px;
  --size-header: 64px;
  /* spacing: Tailwind's 4px scale; space-1_5 = gap-1.5 = 6px */
  --space-0_5: 2px;
  --space-1: 4px;
  --space-1_5: 6px;
  --space-2: 8px;
  --space-2_5: 10px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;
  --space-14: 56px;
  --space-24: 96px;
}
```

## TypeScript (canvas, D3, WebGL)

Canvas drawings can't read CSS variables, so maps and charts drawn on a canvas keep their own palette. Use this object and redraw when the mode changes.

```ts
export type ColorMode = 'dark' | 'light';

export const ASH_COLORS = {
  dark: {
    signature: '#00338F',
    sea: '#026BE3',
    electric: '#00CCFF',
    aqua: '#45D6C5',
    ice: '#EDF3F8',
    abyss: '#10253A',
    trench: '#142C44',
    hull: '#1A3650',
    road: '#10253A',
    water: '#0A2E4C',
    seabed: '#001F5C',
    subsurface: '#030D14',
    ok: '#4ADE80',
    warn: '#FBBF24',
    alert: '#F87171',
    info: '#A5B4FC',
    'ok-mark': '#4ADE80',
    'warn-mark': '#FBBF24',
    'alert-mark': '#F87171',
    'on-mark': '#0B1220',
    mist: '#9DB0C4',
    shade: '#000000',
  },
  light: {
    signature: '#00338F',
    sea: '#026BE3',
    electric: '#0079A8',
    aqua: '#00857A',
    ice: '#0A1A25',
    abyss: '#F4F8FA',
    trench: '#FFFFFF',
    hull: '#FFFFFF',
    road: '#F4F8FA',
    water: '#CDEAF7',
    seabed: '#00338F',
    subsurface: '#04111A',
    ok: '#15803D',
    warn: '#B45309',
    alert: '#C8323F',
    info: '#4F46E5',
    'ok-mark': '#16A34A',
    'warn-mark': '#F59E0B',
    'alert-mark': '#DC2626',
    'on-mark': '#FFFFFF',
    mist: '#566A7A',
    shade: 'rgba(10, 26, 37, 0.4)',
  },
} as const satisfies Record<ColorMode, Record<string, string>>;

// Live dots by day use the solid mark green, brighter than text-safe ok.
export const LIVE_MARK_LIGHT = ASH_COLORS.light['ok-mark'];

export const colorsFor = (mode: ColorMode) => ASH_COLORS[mode];
```

## Design-token JSON (W3C DTCG)

For Style Dictionary, or Tokens Studio if the team ever wants the same values in Figma. `dark` and `light` are token sets; `global` holds the values shared by both.

```json
{
  "dark": {
    "color": {
      "signature": { "$type": "color", "$value": "#00338F" },
      "sea": { "$type": "color", "$value": "#026BE3" },
      "electric": { "$type": "color", "$value": "#00CCFF" },
      "aqua": { "$type": "color", "$value": "#45D6C5" },
      "ice": { "$type": "color", "$value": "#EDF3F8" },
      "abyss": { "$type": "color", "$value": "#10253A" },
      "trench": { "$type": "color", "$value": "#142C44" },
      "hull": { "$type": "color", "$value": "#1A3650" },
      "road": { "$type": "color", "$value": "#10253A" },
      "water": { "$type": "color", "$value": "#0A2E4C" },
      "seabed": { "$type": "color", "$value": "#001F5C" },
      "subsurface": { "$type": "color", "$value": "#030D14" },
      "ok": { "$type": "color", "$value": "#4ADE80" },
      "warn": { "$type": "color", "$value": "#FBBF24" },
      "alert": { "$type": "color", "$value": "#F87171" },
      "info": { "$type": "color", "$value": "#A5B4FC" },
      "ok-mark": { "$type": "color", "$value": "#4ADE80" },
      "warn-mark": { "$type": "color", "$value": "#FBBF24" },
      "alert-mark": { "$type": "color", "$value": "#F87171" },
      "on-mark": { "$type": "color", "$value": "#0B1220" },
      "mist": { "$type": "color", "$value": "#9DB0C4" },
      "shade": { "$type": "color", "$value": "#000000" }
    }
  },
  "light": {
    "color": {
      "signature": { "$type": "color", "$value": "#00338F" },
      "sea": { "$type": "color", "$value": "#026BE3" },
      "electric": { "$type": "color", "$value": "#0079A8" },
      "aqua": { "$type": "color", "$value": "#00857A" },
      "ice": { "$type": "color", "$value": "#0A1A25" },
      "abyss": { "$type": "color", "$value": "#F4F8FA" },
      "trench": { "$type": "color", "$value": "#FFFFFF" },
      "hull": { "$type": "color", "$value": "#FFFFFF" },
      "road": { "$type": "color", "$value": "#F4F8FA" },
      "water": { "$type": "color", "$value": "#CDEAF7" },
      "seabed": { "$type": "color", "$value": "#00338F" },
      "subsurface": { "$type": "color", "$value": "#04111A" },
      "ok": { "$type": "color", "$value": "#15803D" },
      "warn": { "$type": "color", "$value": "#B45309" },
      "alert": { "$type": "color", "$value": "#C8323F" },
      "info": { "$type": "color", "$value": "#4F46E5" },
      "ok-mark": { "$type": "color", "$value": "#16A34A" },
      "warn-mark": { "$type": "color", "$value": "#F59E0B" },
      "alert-mark": { "$type": "color", "$value": "#DC2626" },
      "on-mark": { "$type": "color", "$value": "#FFFFFF" },
      "mist": { "$type": "color", "$value": "#566A7A" },
      "shade": { "$type": "color", "$value": "rgba(10, 26, 37, 0.4)" }
    }
  },
  "global": {
    "spacing": {
      "0_5": { "$type": "dimension", "$value": "2px" },
      "1": { "$type": "dimension", "$value": "4px" },
      "1_5": { "$type": "dimension", "$value": "6px" },
      "2": { "$type": "dimension", "$value": "8px" },
      "2_5": { "$type": "dimension", "$value": "10px" },
      "3": { "$type": "dimension", "$value": "12px" },
      "4": { "$type": "dimension", "$value": "16px" },
      "5": { "$type": "dimension", "$value": "20px" },
      "6": { "$type": "dimension", "$value": "24px" },
      "8": { "$type": "dimension", "$value": "32px" },
      "10": { "$type": "dimension", "$value": "40px" },
      "12": { "$type": "dimension", "$value": "48px" },
      "14": { "$type": "dimension", "$value": "56px" },
      "24": { "$type": "dimension", "$value": "96px" }
    },
    "radius": {
      "sm": { "$type": "dimension", "$value": "4px" },
      "md": { "$type": "dimension", "$value": "6px" },
      "lg": { "$type": "dimension", "$value": "8px" },
      "xl": { "$type": "dimension", "$value": "12px" },
      "2xl": { "$type": "dimension", "$value": "16px" },
      "full": { "$type": "dimension", "$value": "9999px" }
    },
    "size": {
      "toggle": { "$type": "dimension", "$value": "24px" },
      "pill": { "$type": "dimension", "$value": "28px" },
      "control-sm": { "$type": "dimension", "$value": "32px" },
      "control": { "$type": "dimension", "$value": "40px" },
      "control-lg": { "$type": "dimension", "$value": "48px" },
      "header": { "$type": "dimension", "$value": "64px" }
    },
    "font": {
      "sans": {
        "$type": "fontFamily",
        "$value": ["Archivo", "ui-sans-serif", "system-ui", "sans-serif"]
      },
      "mono": {
        "$type": "fontFamily",
        "$value": ["JetBrains Mono", "ui-monospace", "SFMono-Regular", "Menlo", "monospace"]
      }
    }
  }
}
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
  (function () {
    var m = null;
    try { m = localStorage.getItem('ash.colorMode'); } catch (e) {}
    document.documentElement.dataset.colorMode = m === 'dark' ? 'dark' : 'light';
  })();
</script>
```
