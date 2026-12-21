# Finding missing motion

Read-only. A filter as much as a finder: expect to reject most candidates.

## The gate (all four)

1. **Frequency**: 100+/day or keyboard-initiated is rejected; tens/day at most near-imperceptible; occasional gets standard motion; rare moments may delight.
2. **Purpose**: feedback, spatial consistency, state indication, preventing a jarring change, explanation, or delight (rare only).
3. **Speed**: fits the [duration budgets](STANDARDS.md); a moment that only works slow fails.
4. **Function**: data being read or acted on stays still.

## Where to hunt

- **Feedback gaps**: pressables with no `:active` (`scale(0.97)`, `transform 160ms var(--ease-out)`); destructive one-click actions that want hold-to-confirm (`clip-path: inset(0 100% 0 0)`, 2s linear, 200ms snap-back).
- **Teleporting state**: conditional renders, route content, accordions, occasional list changes with no bridge.
- **Missing spatial story**: panels and menus unconnected to their trigger.
- **Group entrances**: occasional grids popping in at once (30-80ms stagger, one entrance per container).
- **Gesture seams**: drags that snap without physics ([gestures](../animate/gestures.md)).
- **Delight**: flat first-run, empty, success, and completion moments.

## Report

Table: location, today, purpose, frequency, suggested motion with exact values (curve, duration, properties, reduced-motion and hover gating). Then the rejected candidates with the gate question that killed each, then a short verdict naming the highest-leverage one. [`/animate`](../animate/SKILL.md) builds a selected row.
