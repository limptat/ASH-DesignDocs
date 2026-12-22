# Dialog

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
