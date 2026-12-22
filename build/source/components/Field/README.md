# Field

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
