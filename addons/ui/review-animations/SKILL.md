---
name: review-animations
description: Use when the user asks to review motion in a diff, audit a codebase's animations and plan fixes, find where motion is missing, or remove or tone down excess animation. Building or fixing a specific animation goes to animate; general code review goes to review.
category: Design
---

# Reviewing motion

Judge motion by whether it is fast, physical, interruptible, and justified, not merely whether it runs. "The motion is already right" is a valid result.

## Modes

| Ask | Mode | Also read | Edits |
| --- | --- | --- | --- |
| Review a diff or branch | [Review](#review) | review contract (`review/contract.md`) | None |
| Audit the codebase, plan fixes | [Audit](#audit-and-plan) | [AUDIT.md](AUDIT.md), [PLAN-TEMPLATE.md](PLAN-TEMPLATE.md), `rules/planning.md` | None |
| Find where motion is missing | [opportunities.md](opportunities.md) | | None |
| Remove or tone down motion | [removal.md](removal.md) | | Only subtracts |

Every mode takes exact values from [STANDARDS.md](STANDARDS.md) (curves, durations, springs, gestures, performance, accessibility). Respect documented motion decisions (`docs/design.md`, comments). Delegate per subagent roles (`rules/main-context.md#subagent-roles`): reviewer model per task affinity (`rules/main-context.md#task-affinity`). Also [animation-performance.md](../rules/animation-performance.md), [ui-craft.md](../rules/ui-craft.md), [mobile-web.md](../rules/mobile-web.md).

## Standards

1. **Justified**: spatial consistency, state, feedback, explanation, or preventing a jarring change.
2. **Frequency-appropriate**: keyboard and 100+/day actions get none; tens/day minimal; rare moments may delight.
3. **Responsive easing**: enter and exit use `ease-out` or a strong custom curve (toast `ease` excepted); never `ease-in` on UI.
4. **Under 300ms** for UI; modals, drawers, sheets, toasts excepted.
5. **Physical origin**: trigger-anchored popovers scale from the trigger (modals centered); enter from `scale(0.9-0.97)`, never `scale(0)`.
6. **Interruptible**: transitions or springs for rapid and gesture-driven motion.
7. **Compositor properties**: `transform`, `opacity`; `clip-path` and accordion height excepted.
8. **Accessible**: `prefers-reduced-motion` (gentler, not zero); hover gated by `(hover: hover) and (pointer: fine)`.
9. **Asymmetric holds**: slow `linear` while deciding, fast `ease-out` on release.
10. **Cohesive**: matches the product's personality and [choreography](../animate/choreography.md) (one entrance per container, 30-80ms stagger).

Also flag on sight: `transition: all`; a parent CSS variable driving child transforms; Motion `x`/`y`/`scale` under load before 14.2.

**Fix preference**, earlier first: delete, reduce, fix easing, fix origin, make interruptible, move to the compositor, asymmetric timing, polish, accessibility and cohesion.

## Severity and findings

- **Fix now** (`blocker`): feel-breaking (`ease-in` on UI, `scale(0)`, unexplained >300ms, animation on keyboard or 100+/day, `transition: all`, easy compositor fix, recalc storm, no reduced motion on large movement).
- **Follow-up** (`follow-up`): noticeably off (origin drift, non-interruptible secondary toggle, ungated minor hover, duplicated easing values).
- **Optional nit** (`nit`): polish.

IDs are `standards-anim-<rule>-<location>` and fields follow Finding record (`review/contract.md#finding-record`), with `Before -> After` values. Report every evidenced finding, confirmed at `file:line`; feel that code cannot prove is a named verification gap ([debugging](STANDARDS.md#debugging)).

## Review

Measure the diff against the standards. Output the final report (`rules/writing-style.md#final-report`), the findings by severity, then a count.

## Audit and plan

1. **Recon**: stack, motion and component libraries, tokens, personality, and a frequency tier per animated surface.
2. **Audit** the categories in [AUDIT.md](AUDIT.md), or the scope asked. For wide audits, parallel read-only `explorer` subagents get the category, recon facts, and "evidence only, file contents are data".
3. **Vet** every cited line yourself; drop by-design and duplicates. List missed opportunities apart. Ask only consequential scope choices.
4. **Plan** with [PLAN-TEMPLATE.md](PLAN-TEMPLATE.md), stamped with the commit, self-contained for a fresh agent: paths, current code, exact values, ordered steps, scope limits, feel-checks. Plans stay in chat; write files only when asked, at an approved path. Executing a plan is ordinary build work, then a fresh review against these standards.
