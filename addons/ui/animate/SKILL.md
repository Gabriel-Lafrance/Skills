---
name: animate
description: Use when the user asks to build or fix motion: an animation or transition, several elements moving together, or drag, swipe, hold, and sheet gestures that track the pointer. Reviewing, auditing, finding, or stripping motion goes to review-animations.
category: Design
---

# Building motion

Turn a motion request into an implementation that passes [review-animations](../review-animations/SKILL.md) the first time. Make the call, state the reason in one line, write the code; "this should not animate" is a valid result.

## Read when

- Before editing: `rules/user-experience.md` and [ui-craft.md](../rules/ui-craft.md).
- Two or more things move on one event (stagger, view swap, hero, layout morph): [choreography.md](choreography.md).
- Drag, swipe, fling, hold, or sheet tracking the pointer: [gestures.md](gestures.md).
- A common component (press, dropdown, modal, drawer, toast, accordion, tabs, scroll reveal): [RECIPES.md](RECIPES.md); multi-element ones: [choreography-recipes.md](choreography-recipes.md).
- Performance or jank: [animation-performance.md](../rules/animation-performance.md). Mobile web or Tauri WebViews: [mobile-web.md](../rules/mobile-web.md).

## 1. Should it animate?

| Frequency | Decision |
| --- | --- |
| 100+ times/day, or keyboard-initiated (shortcuts, command palette) | No animation |
| Tens of times/day (hover, list navigation) | Near-imperceptible, or nothing |
| Occasional (modals, drawers, toasts) | Standard animation |
| Rare or first-time (onboarding, success) | Room for delight |

## 2. Name the purpose

Feedback, spatial consistency, state indication, preventing a jarring change, explanation (marketing or onboarding), or delight (rare tier only). Data the user is reading or acting on stays still.

## 3. Cheapest tool that works

| Need | Tool |
| --- | --- |
| Hover, press, color, a class or attribute toggle | CSS transition |
| Entry on mount without JS state | CSS `@starting-style` |
| Predetermined motion that stays smooth under load | CSS animation on `transform`/`opacity` |
| Programmatic control without a library | WAAPI (`element.animate()`) |
| Springs, layout, exit, gesture-driven values | Motion (`motion.dev`) or the project's library |

For a component (toast, drawer, menu), reuse the project's UI and motion libraries; with none chosen, use an established primitive (Base UI, Motion) so focus management comes with it. Extend the codebase's motion tokens.

## 4. Properties

- `transform` and `opacity`; `clip-path` and accordion `height` are the exceptions.
- Enter from `scale(0.9-0.97)` plus `opacity: 0`.
- `transform-origin` at the trigger for popovers, menus, tooltips (`var(--transform-origin)`); modals stay centered.
- Percentage `translate()` is relative to the element's own size; prefer it to pixels.
- Motion 14.2+ hardware accelerates `x`/`y`/`scale`/`rotate`; before that, animate a full `transform` string.
- Set `transform` on the moving element; a CSS variable on a parent recalculates every child.

## 5. Easing and duration

| Situation | Easing |
| --- | --- |
| Entering or exiting (default) | `ease-out` |
| Moving or morphing on screen | `ease-in-out` |
| Hover or color | `ease` |
| Constant motion | `linear` |

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1); /* iOS-like sheet */
```

Values come from the codebase's tokens, these, or [easing.dev](https://easing.dev/). `ease-in` delays the moment the user watches, so keep it off UI.

| Element | Duration |
| --- | --- |
| Press feedback | 100-160ms |
| Tooltips, small popovers | 125-200ms |
| Dropdowns, selects | 150-250ms |
| Modals, drawers | 200-500ms |
| Marketing, explanatory | May be longer |

UI stays under 300ms; modals, drawers, sheets, and toasts are the exceptions.

**Springs** for momentum, interruptible gestures, and alive or decorative motion:

```js
{ type: "spring", visualDuration: 0.4, bounce: 0.2 }      // preserves velocity on handoff
{ type: "spring", mass: 1, stiffness: 300, damping: 28 }  // full physics control
```

Motion's `duration` spring ignores initial `velocity`. Keep bounce 0.1-0.3, mostly for drag-to-dismiss and playful moments.

## 6. Interruption and exit

Rapidly triggered motion (toasts, toggles) uses transitions that retarget, not keyframes that restart. Exit the way it entered. Asymmetric where the user is deciding: a slow hold (2s linear), a snappy release (200ms ease-out).

## 7. Accessibility ships with it

```css
@media (prefers-reduced-motion: reduce) { .element { animation-name: fade; } } /* fewer and gentler: opacity, no movement */
@keyframes fade { from { opacity: 0; } }
@media (hover: hover) and (pointer: fine) { .element:hover { transform: scale(1.05); } }
```

In React, `useReducedMotion()` and zero the movement.

## Output

The code, then the final report (`rules/writing-style.md#final-report`) with the gate result (tier, purpose, anything rejected), the ingredients (tool, properties, curve, duration or spring), and what to feel-check: play at 2-5x duration, step through frames, test gestures on a real device.
