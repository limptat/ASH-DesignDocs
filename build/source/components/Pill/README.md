# Pill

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
