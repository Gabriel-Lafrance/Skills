# Animation performance

Keep web animations inside the frame budget by animating composite-only properties, keeping motion off the main thread during heavy page work, and diagnosing frame drops by root cause. For choosing easing, duration, or whether to animate, see [animate](../animate/SKILL.md); for holistic motion review, see [review-animations](../review-animations/SKILL.md); for mobile WebView and touch constraints, see [mobile-web.md](mobile-web.md).

## Hard rules

1. **Animate `transform` and `opacity` by default.** Anything else requires a concrete reason. If a cheaper property produces the same visual, use it even when the expensive one looks fine on a fast laptop.
2. **Name the cause before changing code.** Every performance edit names which cause below it fixes. Adding `will-change` without diagnosing the cause is guesswork.
3. **Never conclude "it is fine" from a fast machine.** State which findings were verified from code and which require a DevTools recording on a mid-range real device.
4. **Never write `transition: all`.** Always list exact properties. `all` accidentally animates layout properties whenever styles change later.
5. **Do not trade correctness for a best-effort optimization.** Hardware acceleration is granted by the browser and varies by version; which properties you animate is always under your control.

## Symptom to fix

| Problem | Fix |
| --- | --- |
| Animation stutters | Animate `transform`/`opacity`, not `width`/`height`/`top`/`margin` |
| Long list scrolls slowly | Virtualize so only visible items render |
| Shadow animation is choppy | Use `filter: drop-shadow()` (composited in Chrome; measure elsewhere) or fade a pre-shadowed layer |
| Jank only during navigation or loading | Move the animation to CSS or WAAPI so it runs off the main thread |
| Motion `x`/`y` drops frames | Upgrade to `motion` 14.2+, or animate the full `transform` string |
| Hand-rolled animation drops frames in React | Write directly to `ref.current.style` (or a motion value), not React state |
| Drag gets laggier as content grows | Stop animating an inherited CSS variable; set `transform` directly on the element |
| Blur transition lags (especially Safari) | Keep animated `blur()` under `20px` |
| Unexpected properties animate | Replace `transition: all` with explicit properties |
| Element shifts 1px when motion starts or ends | Add `will-change: transform` only after observing the shift |

## Frame budget

60fps gives the browser **16.7ms** per frame. On 120Hz displays (most modern phones and many laptops), the budget is **8ms**. Design against 8ms. A single layout recalculation on a complex page can take over 100ms, dropping a dozen frames at once.

Staying inside the budget depends on two things: what each frame costs (what you animate) and whether main-thread work can block it (where it runs).

## Pipeline tiers: what you animate

| Tier | Properties | Cost |
| --- | --- | --- |
| Composite only | `transform`, `opacity` | Cheapest. Promoted to compositor layer; no re-measure or redraw. |
| Paint + composite | `box-shadow`, `border-radius`, `color` | No re-measure, but redraws pixels every frame. |
| Layout + paint + composite | `width`, `height`, `padding`, `margin`, `top`, `left`, `border-width` | Most expensive. Can reflow sibling and descendant geometry every frame. |

### Swapping down a tier

| Instead of | Animate |
| --- | --- |
| `width`, `height`, `padding` to grow or shrink | `scale()` |
| `top`, `left`, `margin` to move | `translate()` (percentages are relative to the element's own size) |
| `display` or `visibility` toggles | `opacity`, then set `visibility: hidden` after exit so it stops taking clicks |
| `box-shadow` | `filter: drop-shadow(...)` (composited in Chrome; verify elsewhere) or opacity on a static shadow layer |

Layout properties also push neighboring content on every frame (for example, animating a sidebar's `margin-left` re-lays-out an entire dashboard 60 times a second, whereas `translateX` moves only the sidebar layer).

## Execution thread: where it runs

| Driver | Thread |
| --- | --- |
| JS + `requestAnimationFrame` (GSAP, Motion layout animations) | Main thread, always |
| Web Animations API (`element.animate()`, Motion `animate()` and `motion/react`) | Can be hardware-accelerated on compositor |
| CSS transitions and keyframes | Can be hardware-accelerated on compositor |

Reliably compositor-accelerated properties: `transform` and `opacity` (with growing support for `filter`, `clip-path`, and `background-color`).

Watch for animations that play while the main thread is busy (route transitions, tab indicators during navigation, hydration, data fetching). Move these to CSS or WAAPI so main-thread work cannot stall them.

### Motion (`motion/react`) shorthand caveat

- From `motion` **14.2+**, shorthand properties (`x`, `y`, `scale`, `rotate`) on HTML elements are combined into a hardware-accelerated `transform` animation.
- Before `motion` 14.2, shorthands ran on the main thread via `requestAnimationFrame`; on older versions, animate the full `transform` string (`animate={{ transform: "translateX(100px)" }}`) when motion must survive a busy main thread.
- In every version, these stay on the main thread: `layout` / `layoutId`, animations with `onUpdate` or `transformTemplate`, drag inertia, and values updated every frame by a motion value (drag, `useTransform`).

Treat hardware acceleration as progressive enhancement. Never abandon `translateY(100%)` for elements of unknown height just because an older browser declined to accelerate percentage transforms; correctness beats best-effort optimization.

## React: never animate through state

Never call `setState` inside `requestAnimationFrame`, `pointermove`, `scroll`, or drag handlers. One React re-render per frame blows the 16.7ms/8ms budget.

```jsx
// Bad: triggers a React re-render every frame
setY(nextY);

// Good: updates DOM directly with zero React re-renders
ref.current.style.transform = `translateY(${nextY}px)`;
// Or update a motion value: y.set(nextY)
```

## Two subtle `transform` traps

1. **Inherited CSS variables.** Updating a CSS custom property on a container (for example `--swipe-amount`) triggers style recalculation for every descendant on every frame, causing drag lag to scale linearly with child count. Write `transform` directly to the moving element instead:

```js
// Bad: recalculates styles on all descendants every frame
element.style.setProperty('--swipe-amount', `${distance}px`);

// Good: affects only this element
element.style.transform = `translateY(${distance}px)`;
```

2. **Expensive `blur()`.** `filter: blur()` becomes costly quickly, especially in Safari. Keep animated `blur()` strictly under `20px` (`2-5px` is enough for crossfades).

## `will-change` discipline

`will-change: transform` promotes an element to a GPU layer up front, preventing a 1px shift caused by mid-flight CPU-to-GPU hand-off.

- Add it **only after** observing a 1px shift or measuring dropped frames.
- Browsers already promote elements animating `transform` or `opacity`, and each promoted layer consumes GPU memory.
- Apply it only to the specific animating element, never on `*` or large page containers. Keep promoted layers as small as possible.

## CSS vs JS working split

Do not avoid JS animation unconditionally; main-thread animation only drops frames when the page is busy during playback.

- **Use CSS or WAAPI** for predetermined motion and anything that plays while the page is loading, navigating, or hydrating.
- **Use Motion / JS** for interruptible springs, shared layout transitions, unmount exit animations, and momentum-driven gestures.

## Diagnostic sequence

1. **Inventory what animates.** List each animating element, its driver (CSS, WAAPI, rAF/Motion), animated properties (expanding `transition: all` and shorthands), and whether it runs during navigation or loading.
2. **Check causes in frequency order:**
   1. Any property outside `transform` and `opacity` (layout properties first, then `box-shadow` and `border-radius`).
   2. Jank coincides with navigation, fetching, hydration, or long main-thread tasks -> move to CSS or WAAPI.
   3. React `setState` inside rAF, `pointermove`, `scroll`, or drag handlers -> write to `ref.current.style` or a motion value.
   4. Lag scales with DOM size -> inherited CSS variable on a parent, or unvirtualized long list.
   5. Pre-14.2 Motion `x`/`y`/`scale` shorthand under load -> upgrade to 14.2+ or use `transform` string.
   6. Animated `blur()` at or above `20px`.
   7. Still seeing a 1px shift or stutter -> apply `will-change: transform` to the animating element.
3. **Verify with a recording.** Use DevTools Performance panel for dropped frames and long tasks, and the Animations panel to scrub in slow motion. Profile on a real mid-range phone over remote debugging; desktop CPU throttling does not model mobile GPUs or memory budgets.
