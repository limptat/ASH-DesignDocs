# Tooltip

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
