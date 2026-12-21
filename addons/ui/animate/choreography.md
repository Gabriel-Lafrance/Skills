# Choreography

How several moving things relate: order, overlap, timing, stillness. Cut moving parts and run the rest in parallel; sequence only when order carries meaning. A good sequence reads as one wave, a bad one as a queue.

## Principles

- **One entrance per container.** A panel that slides in arrives with its content.
- **Frequent or keyboard-triggered groups appear together** (menus, palettes, tabs, list rows).
- **Vary by importance**: identical delay, distance, and duration reads as a metronome.
- **Never block interaction**: whatever is visible is clickable.
- **Survive interruption**: a re-trigger mid-flight stops the running animations first.

## Cast the elements

| Role | Treatment |
| --- | --- |
| **Lead**: the one thing to notice | Moves first, travels most |
| **Support**: follows the lead | Shorter, smaller motion |
| **Decoration**: pills, accents, dividers | Fade only, or nothing |
| **Static**: everything else, including containers whose content animates | Still |

Two leads mean a hierarchy problem motion cannot solve; say so.

## Relate each pair

```
Same visual object or same moment?  yes -> TOGETHER
no: does order carry meaning?       no  -> TOGETHER
yes: would showing both look broken? yes -> SEQUENCE (start the second just before the first ends)
                                     no  -> OVERLAP (stagger)
```

**CARRY** when you cannot control a child (shared layout, `layoutId`): animate the parent.

- A leaving element stops taking space at once so siblings close the gap while it fades: `AnimatePresence mode="popLayout"`, or `position: absolute` without a library. The same for view swaps in one container.
- Parts of one component share a timing family (same easing family; one duration), set once with `MotionConfig` or a CSS property.
- **Stagger**: 30-80ms in product UI, total under ~300ms; long lists stagger only the first items. Marketing and first-run moments may run 100-150ms steps on 0.5-0.6s entrances. Order by importance, with direction following reading order or the point of interaction.
- **Sequence** when two dense views morph in a container changing width and height (`mode="wait"`), when one element would pass through another (delay the front face), or when a drawing has cause and effect (hold both with `forwards`).

## Timing

- Sync secondary motion to the moment it belongs to: the click, the impact, the settle. Accents complete with the lead, a burst in the last ~20% (`times: [0.7, 0.9]`, ~40ms apart).
- A repeat action skips the buildup and keeps internal proportions.
- Scale duration by distance (`clamp(0.15s, deltaHeight / 500, 0.27s)`) and bounce by size (smaller needs more). With few states, hand-tune each transition.

## Direction and exits

Forward enters from the right, back from the left; sibling menus enter from the trigger's side. Pass direction through `custom` on `AnimatePresence` and the child. Exits are simultaneous, shorter, and retrace the entry.

## Interruption

Check by hand: hover out mid-sequence, double-click Next, switch menus while opening. Await all resets (`Promise.all`) before an idle loop resumes. Give each `AnimatePresence` child a stable unique `key`.

## Attention loops

Wait ~2.5s before the first run, repeat rarely (~6s delay), stop during interaction.

## Reduced motion

Collapse the choreography: no delays or movement, opacity only, everything together. When the sequence is the explanation, jump between frames.

## Tooling

CSS per-item `--delay` with `animation-fill-mode: both` for one-shot entrances; Motion variants with `delayChildren: stagger(...)` (`from`, `ease` give non-uniform delays) for React state; `useAnimate` only when several events coordinate and you await completion.

## Report

Add a timeline (element, role, start, duration, motion, relationship), what you deliberately left still and why, and the moment to scrub on a recording. Live checks belong to `/verification`.
