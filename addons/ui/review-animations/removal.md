# Removing motion

The burden of proof is on the animation. Motion that bridges a jarring change earns its place; deleting everything disorients.

**Only subtract**: delete, reduce, or clean up. Animations that stay but are badly built are listed, not retuned. Ask before removing a dependency. Leave test files untouched: a newly failing test may be a real regression, so report it and route an approved assertion change through `/verification`.

## Gate

```
Keyboard-triggered, or seen 100+ times/day?          -> DELETE
On data being read (charts, tables, numbers)?        -> DELETE unless it shows a real value change
No nameable purpose?  rare first-time moment -> KEEP; otherwise DELETE
Purposeful but tens of times/day?                    -> REDUCE
Over budget (>300ms outside modal, drawer, sheet, toast; or slide/scale where a fade says the same)? -> REDUCE
Otherwise                                            -> KEEP
```

Marketing pages get more latitude (a hero entrance, explanation); repeated scroll reveals still fail.

| Today | Reduced to |
| --- | --- |
| Hover scale, lift, shadow growth | Color or opacity, <=150ms |
| Slide or scale on a frequent surface | Opacity, 150ms |
| Over 300ms | 200-250ms, same curve |
| Stagger over 80ms per item or 300ms total | Cap at 30ms, or one group fade |
| Infinite loop on a persistent element | Run once, or static end state |

## Where to hunt

Shortcut-opened palettes and dialogs; in-app tab, sidebar, and route transitions; hover transforms on rows; `whileInView` and scroll reveals; card lift; pulsing and glowing loops; charts redrawing and numbers counting on load; spinners or shimmer under 300ms; `transition: all`.

## Hazards before deleting

- A hidden start state (`opacity: 0`, `initial`, reveal class) goes with its animation, or the element stays invisible.
- Code waiting on it (`onAnimationEnd`, `transitionend`, `onExitComplete`, sized timeouts) goes too; move that work to where the component closes.
- Focus moved in an animation callback moves immediately.
- If `layout`/FLIP was hiding a jump, keep it and report the layout shift.

## Cleanup and verify

Remove orphaned keyframes, variants, tokens, empty `AnimatePresence`, prop-less `motion.*`, and unused imports. Grep every removed name to zero and run the existing checks (verification scope (`rules/execution.md#verification-scope`)).

## Report

Removed and reduced (location, was, verdict, deciding branch), what was kept and why, badly built survivors, dependency proposals, and what needs a real device.
