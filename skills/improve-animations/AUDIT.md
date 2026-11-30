# Animation audit playbook

The eight audit categories, what to look for in each, and the exact target values to cite in findings and plans. Never approximate a value that appears here: copy it verbatim.

## 1. Purpose and frequency

Every animation must answer "why does this animate?": spatial consistency, state indication, feedback, explanation, or preventing a jarring change. "It looks cool" on a frequently seen element is not a valid purpose.

| Frequency | Decision |
| --- | --- |
| 100+ times/day (keyboard shortcuts, command palette toggle) | No animation. Ever. |
| Tens of times/day (hover effects, list navigation) | Remove or drastically reduce |
| Occasional (modals, drawers, toasts) | Standard animation |
| Rare / first-time (onboarding, feedback, celebrations) | Can add delight |

Hunt for: animations on keyboard-initiated actions, command palettes with open/close transitions (for example, Raycast has none), decorative motion on list items or hover states hit constantly. The strongest fix is often **delete the animation**.

## 2. Easing and duration

Decision order for easing:

- Entering or exiting -> **`ease-out`** (starts fast, feels responsive)
- Moving / morphing on screen -> **`ease-in-out`**
- Hover / color change -> **`ease`**
- Constant motion (marquee, progress) -> **`linear`**
- Default -> **`ease-out`**

**`ease-in` on UI is always a finding** because it starts slow, delaying the exact moment the user is watching. Built-in CSS easings are too weak for deliberate motion; plans should introduce strong custom curves (as tokens matching repo conventions):

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);        /* strong ease-out for UI */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);    /* strong ease-in-out for on-screen movement */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);     /* iOS-like drawer curve */
```

Duration budgets: **UI animations stay under 300ms.** Modals, drawers, sheets, and toasts are the documented exceptions (modals and drawers up to 500ms; toasts can use 400ms `ease`, as in Sonner):

| Element | Duration |
| --- | --- |
| Button press feedback | 100-160ms |
| Tooltips, small popovers | 125-200ms |
| Dropdowns, selects | 150-250ms |
| Modals, drawers | 200-500ms |
| Marketing / explanatory | Can be longer |

Hunt for: `ease-in` anywhere, bare `ease`/`linear` on entrances (toast `ease` excepted), durations over 300ms on UI elements other than modals, drawers, sheets, and toasts, and tooltip delay plus animation on every tooltip in a toolbar (after the first, they should be instant).

## 3. Physicality and origin

- **Never `scale(0)`**: nothing in the real world appears from nothing. Target: `scale(0.9-0.97)` plus `opacity: 0`.
- **Popovers, dropdowns, and tooltips scale from their trigger**, not center (for example, using Base UI's `var(--transform-origin)` or the component layer's anchor-origin variable):
  ```css
  .popover { transform-origin: var(--transform-origin); }
  ```
  **Modals are exempt**: they appear centered, so `transform-origin: center` is correct there. Do not report it.
- **Press feedback**: see [ui-craft.md](../rules/ui-craft.md) for the shared press-feedback target (`transform: scale(0.97)` on `:active`, `100-160ms` `var(--ease-out)`, symmetric on standard single-tap buttons; reserve asymmetric slow/fast timing for deliberate hold-to-confirm/delete actions).

Hunt for: `scale(0)`, pure-fade entrances with no initial transform, `transform-origin: center` (or none) on trigger-anchored elements, pressable elements with no press feedback.

## 4. Interruptibility

CSS **transitions** retarget from the current state mid-animation; **keyframes** restart from zero. Anything triggered rapidly or reversible mid-motion (toasts stacking, toggles, drags, expand/collapse) must use transitions or springs.

- Entry without JS: `@starting-style` (legacy fallback: a `data-mounted` attribute set in `useEffect`).
- Gesture-driven motion should use springs because they carry velocity when interrupted.
- Spring configs for velocity handoff: `{ type: "spring", visualDuration: 0.4, bounce: 0.2 }` or physics (`stiffness`/`damping`/`mass`). Motion's `duration` spring starts at rest and ignores initial `velocity`. Keep bounce subtle (0.1-0.3); reserve visible bounce for drag-to-dismiss and playful moments.
- **Asymmetric timing**: deliberate hold phases (hold-to-delete, hold-to-confirm) animate slower (`linear`); cancel/release snaps fast (`ease-out`). Standard tap buttons stay symmetric and fast (`100-160ms`; see [ui-craft.md](../rules/ui-craft.md)). Symmetric timing on a deliberate press-and-hold interaction is a finding.

Hunt for: `@keyframes` on toasts, toggles, or rapidly triggered UI; gesture handlers that tween with fixed-duration keyframes; drags without directional velocity-based dismissal (signed displacement plus signed release velocity in px/s toward the exit edge, such as `dismissVelocityPxPerSec > 500`, never total-drag average speed or `Math.abs(...)`, per [animate/RECIPES.md](../animate/RECIPES.md#drag-to-dismiss) and [gestures/SKILL.md](../gestures/SKILL.md)); hard stops at drag boundaries instead of rising friction.

## 5. Performance

- **Prefer `transform` and `opacity`; `clip-path` and measured height (accordions) are the documented exceptions.** `width`, `height`, `margin`, `padding`, `top`, and `left` trigger layout, paint, and composite.
- **`transition: all`** animates unintended properties off-GPU and is always a finding.
- **Motion `x`/`y`/`scale` shorthands before `motion` 14.2 are not hardware-accelerated**: they run on the main thread and drop frames under load. Target: upgrade to `motion` 14.2+, where they are accelerated on HTML elements; on older versions, use the full transform string `animate={{ transform: "translateX(100px)" }}`. Layout animations (`layout`, `layoutId`) still run on the main thread in every version.
- **Do not drive child transforms via a CSS variable on the parent**: it recalculates styles for all children. Set `transform` directly on the element.
- CSS and WAAPI beat rAF-based JS under load: use CSS for predetermined motion, JS/springs for dynamic and gesture-driven motion.
- Keep transition-time `filter: blur()` under 20px because heavy blur is expensive, especially in Safari.

Hunt for: `transition: all`, animated layout properties, Motion shorthand props on busy pages (on versions before 14.2), layout animations on busy pages, `setProperty('--x', ...)` driving child transforms, rAF loops doing what CSS could.

## 6. Accessibility

```css
@media (prefers-reduced-motion: reduce) {
  .element { animation: fade 0.2s ease; } /* keep opacity/color, drop movement */
}
@keyframes fade { from { opacity: 0; } }
@media (hover: hover) and (pointer: fine) {
  .element:hover { transform: scale(1.05); } /* touch fires false hovers on tap */
}
```

Reduced motion means fewer and gentler animations, **not zero**: keep transitions that aid comprehension, remove position changes. In JS, use `useReducedMotion()` and branch transform values.

Hunt for: movement with no `prefers-reduced-motion` handling, ungated `:hover` motion, reduced-motion implementations that remove all feedback.

## 7. Cohesion and tokens

- Motion should match the product's personality: playful can be bouncier, a dashboard stays crisp. Mismatched personality across components is a finding.
- Curves and durations should live as shared tokens. Five hand-typed cubic-beziers that almost match is a consolidation finding.
- Everything-at-once group entrances where a **30-80ms stagger** belongs. Stagger is decorative and must never block interaction. For group entrances, follow [`../choreograph/SKILL.md`](../choreograph/SKILL.md) (one entrance per container, non-uniform delays).
- A jarring crossfade that shows two overlapping states can be masked with subtle `filter: blur(2px)` during the transition.

Hunt for: duplicated near-identical easings or durations, one bouncy component in a crisp app, list or grid entrances with no stagger, crossfades that visibly double-expose.

## 8. Missed opportunities

The additive category for places that do not animate but should:

- State changes that teleport (content swaps, layout jumps) where a brief transition would prevent a jarring change.
- Spatially connected UI (a panel that appears from a trigger) with no motion explaining where it came from.
- Rare, high-emotion moments (first-run, success, celebration) rendered with none of the delight budget they are allowed.
- `translate` percentages (`translateY(100%)` equals the element's own height) and `clip-path: inset()` reveals as tools for these, with no hardcoded pixel offsets.

Report only opportunities grounded in concrete UX seams observed in the codebase, never a speculative wishlist.
