# Switch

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
