# Gestures

While the pointer is down, the UI is the finger; when it lifts, physics takes over. Reuse the project's gesture or drawer library; with none chosen, an established primitive such as [Vaul](https://vaul.emilkowal.ski/) covers momentum, overlay progress, velocity dismissal, focus trap, and Escape. Hand-build only what no library covers.

## Track phase (pointer down)

- Position maps 1:1 (`useMotionValue` or direct `transform` writes): no easing, spring, or transition.
- Write `transform` on the dragged element; a CSS variable on a parent recalculates every descendant.
- Keep React state out of `pointermove`.
- Rubber-band past edges (Motion `dragElastic` ~0.2).

## Release phase (pointer up)

- Finish with a spring seeded with release velocity; CSS-only components use a transition.
- Dismiss on distance (~40-50% of travel) **or** velocity (> 500px/s), so a short flick counts.
- Bounce (0.1-0.3) only after a drag applied force; a button close gets none.
- Snap back fast below the threshold.

## Interruptible

A sheet can be caught mid-close and dragged back: springs and transitions retarget, keyframes restart.

## One source of truth

Derive overlay opacity and background scale from drag progress:

```jsx
const y = useMotionValue(0);
const overlayOpacity = useTransform(y, [0, drawerHeight], [1, 0]);

<motion.div
  drag="y"
  style={{ y }}
  dragConstraints={{ top: 0 }}
  dragElastic={0.2}
  dragMomentum={false}
  onDragEnd={(e, info) => {
    if (info.offset.y > threshold || info.velocity.y > 500) dismiss();
    else animate(y, 0, { type: 'spring', visualDuration: 0.4, bounce: 0.2, velocity: info.velocity.y });
  }}
/>
```

Pass velocity only to physics or `visualDuration` springs (Motion's `duration` spring ignores it). `dragMomentum` suits a flung card; disable it for reposition or when you animate the release yourself.

## CSS sheets

Vaul's iOS-like sheet: `cubic-bezier(0.32, 0.72, 0, 1)` over 500ms, edge-attached full width. A small floating drawer uses ~200ms `cubic-bezier(0.165, 0.84, 0.44, 1)`. Height changes and crossfades inside share that timing. Opt interactive children out of drag (`data-vaul-no-drag`).

## Direction and holds

Dismiss along the axis it entered. Press-and-hold fills with `linear` (it shows time passing) and releases fast with `ease-out`.

## Touch

- Test on a real phone (dev server by local IP).
- Hit targets at least 44x44px (`::before` hitbox).
- `touch-action` on the axis (`pan-x` for a vertical drag).
- Gate hover behind `@media (hover: hover) and (pointer: fine)`.

## Reduced motion

Tracking stays (the user produces the motion); drop momentum flings, bounce, and decoration.

## When it feels wrong

Weird spring: raise `damping`. Stutter: recheck the track phase, then [animation-performance.md](../rules/animation-performance.md). Unnameable: record and scrub frame by frame. Report thresholds, spring config, `touch-action`, reduced-motion behavior, and what to check on a device.
