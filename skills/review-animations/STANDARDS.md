# Animation standards reference

Precise values, curves, budgets, and rules for animation reviews. Cite these exact values in findings instead of approximating.

## Should it animate? (frequency table)

| Frequency | Decision |
| --- | --- |
| 100+ times/day (keyboard shortcuts, command palette toggle) | No animation. Ever. |
| Tens of times/day (hover effects, list navigation) | Remove or drastically reduce |
| Occasional (modals, drawers, toasts) | Standard animation |
| Rare / first-time (onboarding, feedback, celebrations) | Can add delight |

**Never animate keyboard-initiated actions.** They repeat hundreds of times daily, so animation makes them feel slow and disconnected (for example, Raycast has no open/close animation).

Valid purposes for motion: spatial consistency, state indication, explanation, feedback, preventing a jarring change. "It looks cool" on a frequently seen element is not a valid purpose.

## Easing

Decision order:
- Entering or exiting -> **`ease-out`** (starts fast, feels responsive)
- Moving / morphing on screen -> **`ease-in-out`**
- Hover / color change -> **`ease`**
- Constant motion (marquee, progress) -> **`linear`**
- Default -> **`ease-out`**

**Never `ease-in` on UI.** It starts slow, delaying the exact moment the user is watching. `ease-out` at 200ms feels faster than `ease-in` at 200ms.

Built-in CSS easings are too weak for deliberate UI motion. Use strong custom curves:

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);        /* strong ease-out for UI */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);    /* strong ease-in-out for on-screen movement */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);     /* iOS-like drawer curve (Ionic) */
```

Find curves at [easing.dev](https://easing.dev/) or [easings.co](https://easings.co/) instead of hand-rolling from scratch.

## Duration

| Element | Duration |
| --- | --- |
| Button press feedback | 100-160ms |
| Tooltips, small popovers | 125-200ms |
| Dropdowns, selects | 150-250ms |
| Modals, drawers | 200-500ms |
| Marketing / explanatory | Can be longer |

**Rule: UI animations stay under 300ms.** Modals, drawers, sheets, and toasts are the documented exceptions (modals and drawers up to 500ms; toasts can use 400ms `ease`, as in Sonner, see Cohesion). A 180ms dropdown feels more responsive than a 400ms one. Faster spinners make load feel faster for the same actual wait time. Instant tooltips after the first (skip delay and animation) make a toolbar feel faster.

## Physicality

- **Never `scale(0)`.** Start from `scale(0.9-0.97)` plus `opacity: 0`. Nothing in the real world appears from nothing.
- **Origin-aware popovers.** Scale from the trigger, not center. For example, with Base UI's origin variable:
  ```css
  .popover { transform-origin: var(--transform-origin); }
  ```
  Other headless primitives expose equivalent anchor-origin variables or placements; use whatever the project's component layer provides. **Modals are exempt** because they appear centered in the viewport and keep `transform-origin: center`.
- **Button press feedback.** Shared target lives in [ui-craft.md](../rules/ui-craft.md): `transform: scale(0.97)` on `:active` (`0.95-0.98`), `100-160ms` `var(--ease-out)`, symmetric on standard single-tap buttons; reserve asymmetric slow/fast timing for deliberate hold-to-confirm/delete actions.

## Springs

Springs feel natural because they simulate physics; they have no fixed duration and settle on parameters. Use for drag with momentum, alive elements (for example, Dynamic Island), interruptible gestures, and decorative mouse-tracking.

```js
// Perceptual duration spring (preserves release/interruption velocity)
{ type: "spring", visualDuration: 0.4, bounce: 0.2 }

// Traditional physics (full control and velocity handoff)
{ type: "spring", mass: 1, stiffness: 300, damping: 28 }
```

Use `visualDuration` + `bounce` or physics parameters (`stiffness`, `damping`, `mass`) wherever a spring must inherit velocity; Motion's `duration` spring starts at rest and ignores initial `velocity`. Keep bounce subtle (0.1-0.3); avoid bounce in most UI and reserve it for drag-to-dismiss and playful interactions. Springs maintain velocity when interrupted (keyframes restart from zero), so they fit gestures users may reverse mid-motion.

Mouse interactions: interpolate with `useSpring` rather than tying a value directly to mouse position (direct tracking feels artificial with no momentum). Only do this when the motion is decorative.

## Interruptibility

CSS **transitions** can be interrupted and retargeted mid-animation; **keyframes** restart from zero. For anything triggered rapidly (toasts being added, toggles), transitions are smoother.

```css
/* Interruptible: good for dynamic UI */
.toast { transition: transform 400ms ease; }

/* Not interruptible: avoid for dynamic UI */
@keyframes slideIn { from { transform: translateY(100%); } to { transform: translateY(0); } }
```

Use `@starting-style` for entry without JS:

```css
.toast {
  opacity: 1; transform: translateY(0);
  transition: opacity 400ms ease, transform 400ms ease;
  @starting-style { opacity: 0; transform: translateY(100%); }
}
```

Legacy fallback: `useEffect(() => setMounted(true), [])` plus a `data-mounted` attribute.

## Asymmetric timing

Slow where the user is deciding, fast where the system responds.

```css
.overlay { transition: clip-path 200ms var(--ease-out); }            /* release: fast */
.button:active .overlay { transition: clip-path 2s linear; }         /* press: slow, deliberate */
```

## Performance

- **Prefer `transform` and `opacity`.** They skip layout and paint and run on the GPU; `clip-path` and measured height (accordions) are the documented exceptions. `padding`, `margin`, `height`, `width`, `top`, and `left` trigger layout, paint, and composite.
- **Do not drive child transforms via a CSS variable on the parent.** Updating a parent variable recalculates styles for all children. Set `transform` directly on the element:
  ```js
  element.style.setProperty('--swipe-amount', `${d}px`); // bad: recalc on all children
  element.style.transform = `translateY(${d}px)`;        // good: only this element
  ```
- **Motion shorthands are hardware-accelerated from `motion` 14.2.** Before 14.2, `x`, `y`, and `scale` run on the main thread via rAF and drop frames under load, so on older versions upgrade or use the full transform string. Layout animations (`layout`, `layoutId`) run on the main thread in every version:
  ```jsx
  <motion.div animate={{ x: 100 }} />                          // motion 14.2+: hardware accelerated
  <motion.div animate={{ transform: "translateX(100px)" }} />  // hardware accelerated in every version
  ```
- **CSS animations beat JS under load.** They run off the main thread; rAF-based animations stutter while the browser loads, scripts, or paints. Use CSS for predetermined motion and JS for dynamic or interruptible motion.
- **WAAPI** gives JS control with CSS performance (hardware-accelerated, interruptible, no library):
  ```js
  element.animate([{ clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0 0)' }],
    { duration: 1000, fill: 'forwards', easing: 'cubic-bezier(0.77, 0, 0.175, 1)' });
  ```

## Transforms and clip-path

- **`translate` percentages** are relative to the element's own size: `translateY(100%)` moves by the element's height regardless of dimensions (as seen in libraries like Sonner for toasts and Vaul for drawers). Prefer percentages over hardcoded pixels.
- **`scale()` scales children too** (font, icons, content), which is desirable for press feedback.
- **3D**: `rotateX`/`rotateY` plus `transform-style: preserve-3d` for depth, orbit, or flip without JS.
- **`clip-path: inset(t r b l)`**: each value clips inward from that side. Uses: reveal-on-scroll (`inset(0 0 100% 0)` -> `inset(0 0 0 0)`), hold-to-delete overlay, seamless tab color transitions (clip a decorative, non-interactive active copy; see [ui-craft.md](../rules/ui-craft.md)), comparison sliders.

## Gestures and drag

- **Momentum dismissal**: do not require crossing a distance threshold alone. Evaluate signed displacement and **signed release velocity in px/s toward the configured dismissal edge** (for example `info.offset.y >= threshold || info.velocity.y > 500`, never total-drag average speed or `Math.abs(...)`, so reversed flicks do not dismiss and hold-then-flicks still do; see [animate/RECIPES.md](../animate/RECIPES.md#drag-to-dismiss) and [gestures/SKILL.md](../gestures/SKILL.md)). A flick toward the exit edge should be enough.
- **Damping at boundaries**: dragging past a natural edge moves less the further you go.
- **Pointer capture** once dragging starts, so the drag continues when the pointer leaves bounds.
- **Multi-touch protection**: ignore extra touch points after the drag begins (`if (isDragging) return`) to prevent jumps.
- **Friction over hard stops**: allow over-drag with rising resistance rather than an invisible wall.

## Masking imperfect crossfades

When a crossfade shows two overlapping states despite tuning easing and duration, add subtle `filter: blur(2px)` during the transition to blend them into one perceived transformation. Keep blur under 20px because heavy blur is expensive, especially in Safari.

## Stagger

Stagger group entrances at 30-80ms between items. Longer delays feel slow. Stagger is decorative and must never block interaction while it plays. For group entrances, follow [`../choreograph/SKILL.md`](../choreograph/SKILL.md) (one entrance per container, non-uniform delays).

```css
.item { opacity: 0; transform: translateY(8px); animation: fadeIn 300ms var(--ease-out) forwards; }
.item:nth-child(2) { animation-delay: 50ms; }
.item:nth-child(3) { animation-delay: 90ms; }
@keyframes fadeIn { to { opacity: 1; transform: translateY(0); } }
```

## Accessibility

```css
@media (prefers-reduced-motion: reduce) {
  .element { animation: fade 0.2s ease; } /* keep opacity/color, drop transform-based motion */
}
@keyframes fade { from { opacity: 0; } }
@media (hover: hover) and (pointer: fine) {
  .element:hover { transform: scale(1.05); } /* gate hover motion: touch fires false hovers on tap */
}
```

```jsx
const reduce = useReducedMotion();
const closedX = reduce ? 0 : '-100%';
```

Reduced motion means fewer and gentler animations, not zero: keep transitions that aid comprehension, remove movement and position changes.

## Debugging

Recommend these checks in reviews when feel is uncertain:

- **Slow motion**: bump duration 2-5x or use the DevTools animation inspector. Check that colors crossfade cleanly, easing does not stop abruptly, `transform-origin` is right, and coordinated properties stay in sync.
- **Frame-by-frame**: the Chrome DevTools Animations panel reveals timing drift between coordinated properties.
- **Real devices** for gestures (drawers, swipe): connect a phone, hit the dev server by IP, and use Safari remote devtools.
- **Fresh eyes next day**: imperfections invisible during development surface later.

## Cohesion

Match motion to the component's personality: playful can be bouncier; a professional dashboard should be crisp and fast. For example, toast systems like Sonner feel cohesive when easing, duration, and visual weight align (slightly slower, `ease` rather than `ease-out`, for a calmer feel). Opacity plus height in entering and exiting lists is trial and error; adjust until it feels right.
