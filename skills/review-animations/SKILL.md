---
name: review-animations
description: Use when the user asks to review or audit animation and motion code in a diff or branch against motion craft standards. For general code review use review; for a repo-wide motion improvement roadmap use improve-animations.
category: Design
---

# Review animations

Review animation and motion code in a diff or branch against a strict motion craft bar. This skill does not write features, fix unrelated bugs, or review non-motion code. For general branch or PR review, use [`/review`](../review/SKILL.md).

## Read when

- Every run: [STANDARDS.md](STANDARDS.md) (exact curves, durations, spring configs, gestures, performance, and accessibility values) and the [review contract](../review/contract.md).
- Selecting or delegating a reviewer: [subagent roles](../rules/main-context.md#subagent-roles) and [task affinity](../rules/main-context.md#task-affinity). When delegated to a `reviewer` subagent, run on the pinned reviewer model and effort (Sol 6.2 `xhigh`).
- Judging motion performance, craft, and touch/mobile behavior: [animation-performance.md](../rules/animation-performance.md), [ui-craft.md](../rules/ui-craft.md), and [mobile-web.md](../rules/mobile-web.md).
- Checking code, structure, and touched user flows: [code-quality.md](../rules/code-quality.md), [code-structure.md](../rules/code-structure.md), and [user-experience.md](../rules/user-experience.md).
- Writing findings and the final report: [plain language](../rules/writing-style.md#plain-language) and [final report](../rules/writing-style.md#final-report).

## Review posture

Judge motion by whether it feels fast, physical, interruptible, and justified, not merely whether it runs. A transition that works mechanically but feels sluggish, scales from the wrong origin, fires on a high-frequency action, or drops frames is a finding. Report every evidenced defect with **no arbitrary findings cap**, and nothing the evidence does not show. Finding nothing is valid.

Pull every recommended value (cubic-bezier, duration, spring config, media query) directly from [STANDARDS.md](STANDARDS.md) rather than approximating.

## The ten non-negotiable standards

Measure every animation in the diff against these ten standards. A violation backed by `file:line` evidence is a finding.

1. **Justified motion.** Every animation must answer "why does this animate?": spatial consistency, state indication, feedback, explanation, or preventing a jarring change. Decorative motion on a frequently seen element is a **Fix now** finding.
2. **Frequency-appropriate.** Match motion to how often it is seen. Keyboard-initiated and 100+/day actions get **no** animation. Tens/day gets reduced motion. Occasional gets standard motion. Rare or first-time moments can carry delight.
3. **Responsive easing.** Entering and exiting elements use `ease-out` or a strong custom curve. `ease-in` on UI is a **Fix now** finding because it delays the moment the user watches most. Built-in CSS easings are too weak for deliberate motion; expect strong custom cubic-beziers. Exception: toasts (for example, Sonner's 400ms `ease`).
4. **Sub-300ms UI.** UI animations stay under 300ms. Modals, drawers, sheets, and toasts are the documented exceptions; anything else slower on a UI element needs an explicit reason or it is a finding. Per-element budgets live in [STANDARDS.md](STANDARDS.md).
5. **Origin and physical correctness.** Popovers, dropdowns, and tooltips scale from their trigger (`transform-origin`), not center. Never animate from `scale(0)`: start from `scale(0.9-0.97)` plus opacity. Modals are exempt and stay centered.
6. **Interruptibility.** Rapidly triggered or gesture-driven motion (toasts, toggles, drags) must be interruptible: CSS transitions or springs that retarget from the current state, not keyframes that restart from zero.
7. **GPU-only properties.** Prefer `transform` and `opacity`; `clip-path` and measured height (accordions) are the documented exceptions. Animating `width`, `height`, `margin`, `padding`, `top`, or `left` (or Motion `x`/`y`/`scale` shorthands under load on versions before 14.2) is a performance finding.
8. **Accessibility.** `prefers-reduced-motion` is honored (gentler, not zero: keep opacity or color transitions that aid comprehension, drop movement). Hover animations are gated behind `@media (hover: hover) and (pointer: fine)`.
9. **Asymmetric hold timing.** Deliberate press-and-hold actions (hold-to-delete, hold-to-confirm) animate slower (`linear`) while deciding and snap back fast (`ease-out`) on release; symmetric timing on a deliberate hold is a finding. Standard single-tap buttons stay symmetric and snappy (`100-160ms`; see [ui-craft.md](../rules/ui-craft.md)).
10. **Cohesion.** Motion matches the component's personality and the rest of the product: playful surfaces can be bouncier, while a dashboard stays crisp. Mismatched personality, or a jarring crossfade where a subtle blur would bridge two states, is a finding. When unsure whether motion helps, the strongest move is often to delete it.

## Aggressive escalation triggers

Flag these on sight:

- `transition: all` (unbounded property animation)
- `scale(0)` or pure-fade entrances with no initial transform (outside the reduced-motion variant)
- `ease-in` on any UI interaction, or weak built-in easing on a deliberate animation (toast `ease` excepted)
- Animation on a keyboard shortcut, command-palette toggle, or 100+/day action
- UI duration over 300ms with no stated reason (outside modals, drawers, sheets, and toasts)
- `transform-origin: center` on a trigger-anchored popover, dropdown, or tooltip
- Keyframes on toasts, toggles, or anything added or triggered rapidly
- Animating layout properties (`width`, `height`, `margin`, `padding`, `top`, `left`), except a measured-height accordion
- Motion `x`/`y`/`scale` props (before `motion` 14.2) or layout animations on motion that runs while the page is busy
- Updating a CSS variable on a parent to drive a child transform (style recalc storm)
- Missing `prefers-reduced-motion` handling on movement
- Ungated `:hover` motion
- Symmetric enter/exit timing on a deliberate press-and-hold interaction (hold-to-delete, hold-to-confirm; standard tap buttons keep symmetric `100-160ms` feedback per [ui-craft.md](../rules/ui-craft.md))
- Everything-at-once group entrance where a 30-80ms stagger belongs (non-uniform, one entrance per container; see [`../choreograph/SKILL.md`](../choreograph/SKILL.md))

## Remedial preference hierarchy

When proposing fixes, prefer earlier moves over later ones:

1. **Delete the animation** (high-frequency, no purpose, or keyboard-triggered).
2. **Reduce it**: shorter duration, smaller transform, fewer animated properties.
3. **Fix the easing**: swap `ease-in` to `ease-out` or a strong custom cubic-bezier.
4. **Fix the origin and physicality**: correct `transform-origin`; replace `scale(0)` with `scale(0.95)` plus opacity.
5. **Make it interruptible**: replace keyframes with transitions, or use a spring for gesture-driven motion.
6. **Move it to the GPU**: replace layout props with `transform` and `opacity`; upgrade past Motion 14.2 or use the full `transform` string; use WAAPI for programmatic CSS.
7. **Asymmetric timing**: slow the deliberate phase, snap the response.
8. **Polish**: subtle blur to mask crossfades, stagger for groups, `@starting-style` for entry, spring for alive elements.
9. **Accessibility and cohesion**: add reduced-motion and hover gating; tune to match the component's personality.

## Dispositions and severity

Align dispositions with [review/contract.md](../review/contract.md#severity-mapping):

- **Fix now** (`blocker`): any feel-breaking regression (`ease-in` on UI, `scale(0)`, sluggish >300ms UI motion without exception, animation on a keyboard or 100+/day action), non-GPU animation with an easy GPU fix, `transition: all`, parent CSS variable driving child transforms, or missing reduced-motion on large movement.
- **Follow-up** (`follow-up`): noticeably off motion that does not break core feel or performance (minor origin drift, non-interruptible secondary toggle, ungated hover on low-traffic surfaces, duplicated easing values that should become tokens).
- **Optional nit** (`nit`): polish opportunities (stagger tuning, subtle blur on crossfades, minor cohesion tweaks).

Assign each finding a stable rule-and-location ID using the grammar in [Finding record](../review/contract.md#finding-record): `standards-anim-<rule>-<location>` (never shifting ordinal IDs like `anim-1` that renumber when findings are sorted or fixed). Report every evidenced finding with no arbitrary cap.

## Required output format

Open with the three-line summary from [final report](../rules/writing-style.md#final-report), then present two parts in order.

### Part 1: Findings (REQUIRED)

List every evidenced finding ordered by disposition (**Fix now**, then **Follow-up**, then **Optional nit**) using every field from [Finding record](../review/contract.md#finding-record) (`ID`, `Rule`, `Where`, `Trigger`, `Evidence`, `Impact`, `Fix`) plus concrete `Before` -> `After` values so handoffs into Fix mode preserve full reproduction and triage context. If there are no findings, state that explicitly and omit the empty list.

| ID | Disposition | Rule | Where | Trigger | Before -> After | Evidence & Impact | Fix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `standards-anim-ease-in-dropdown-css` | Fix now | `STANDARDS.md` Easing / Performance | `Dropdown.css:14` | Opening any menu (`10+/day`) | `transition: all 300ms ease-in` -> `transition: transform 200ms var(--ease-out), opacity 200ms var(--ease-out)` | `all` animates layout/paint props; `ease-in` delays initial response so the menu feels sluggish on every open | Replace `all` with `transform, opacity` and switch to `200ms var(--ease-out)` |
| `standards-anim-scale-zero-popover-css` | Fix now | `STANDARDS.md` Physicality | `Popover.css:28` | Clicking trigger to open popover | `scale(0); origin: center` -> `scale(0.95); opacity: 0; origin: var(--transform-origin)` | Popover grows from zero at viewport center instead of its trigger, breaking spatial continuity | Start at `scale(0.95)` + `opacity: 0` anchored at `var(--transform-origin)` |

### Part 2: Disposition summary (REQUIRED)

Group remaining commentary by impact tier, highest first, referencing finding IDs. Omit empty tiers.

1. **Feel-breaking regressions**: sluggish easing, `scale(0)` entrances, motion on high-frequency or keyboard actions.
2. **Missed simplifications**: animations that should be deleted or drastically reduced.
3. **Performance**: non-GPU properties, dropped-frame risks, recalc storms.
4. **Interruptibility and timing**: keyframes where transitions or springs belong; symmetric timing that should be asymmetric.
5. **Origin, physicality, and cohesion**: wrong origin, mismatched personality, jarring crossfades.
6. **Accessibility**: reduced-motion and pointer/hover gating.

Close with a clear disposition count (for example: `2 Fix now, 1 Follow-up, 0 Optional nits`) and cite exact `file:line` locations and [STANDARDS.md](STANDARDS.md) values throughout. When feel cannot be judged from code alone, name the exact slow-motion or device check from [STANDARDS.md](STANDARDS.md#debugging) as a verification gap rather than guessing.
