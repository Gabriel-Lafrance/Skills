# Choreography Recipes

Copy-ready patterns for the relationships in [choreography.md](choreography.md). The values are starting points, so tune them on a recording.

## Overlap: CSS stagger with a delay variable

For one-shot entrances (a hero, a personal site intro). Each element carries its own delay in a custom property, so you don't need one class per item. The gaps shrink as the group goes on (120ms, then 80ms), so it reads as a wave, not a metronome.

```tsx
<div className="stagger">
  <h1 style={{ "--delay": "0ms" }}>Title</h1>
  <p style={{ "--delay": "0ms" }}>First paragraph, same beat as the title</p>
  <p style={{ "--delay": "120ms" }}>Supporting paragraph</p>
  <div style={{ "--delay": "200ms" }}>CTAs</div>
</div>
```

```css
.stagger > * {
  animation: enter 0.6s ease both;
  animation-delay: var(--delay, 0ms);
}

@keyframes enter {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
}

@media (prefers-reduced-motion: reduce) {
  .stagger > * {
    animation-name: fade;
    animation-delay: 0ms;
  }
  @keyframes fade {
    from { opacity: 0; }
  }
}
```

- `both` is required. `backwards` applies the first keyframe during the delay, so later items don't flash their final state before they animate. `forwards` keeps the end state.
- Omitting `to` makes the keyframe animate to the element's own styles.
- Changing a custom property on a parent recalculates styles for every descendant. That is fine for a one-shot entrance, but don't drive per-frame values (a drag) through an inherited variable on a large tree.

## Overlap: Motion variants with a non-uniform stagger

```tsx
import { motion, stagger } from "motion/react";

const list = {
  hidden: {},
  show: {
    transition: {
      // Delays shrink as the group goes on, so it reads as a wave, not a metronome
      delayChildren: stagger(0.06, { ease: "easeOut" }),
    },
  },
};

const lead = {
  hidden: { opacity: 0, y: 12 },
  show: { opacity: 1, y: 0, transition: { duration: 0.5, ease: [0.23, 1, 0.32, 1] } },
};

const support = {
  hidden: { opacity: 0, y: 6 },
  show: { opacity: 1, y: 0, transition: { duration: 0.4, ease: [0.23, 1, 0.32, 1] } },
};

const decoration = {
  hidden: { opacity: 0 },
  show: { opacity: 1, transition: { duration: 0.3 } },
};

<motion.section variants={list} initial="hidden" animate="show">
  <motion.span variants={decoration}>New</motion.span>
  <motion.h1 variants={lead}>Title</motion.h1>
  <motion.p variants={support}>Subtitle</motion.p>
  <motion.div variants={support}>CTAs</motion.div>
</motion.section>
```

- Each role gets its own variant (distance, duration). The stagger only sets *when* each one starts.
- `stagger(0.05, { from: "center" })` radiates out from the middle. Use a number index to radiate from the item the user interacted with.
- Older Motion versions use `staggerChildren: 0.06` instead of `delayChildren: stagger(...)`.
- For long lists, give items beyond the first 5 the same delay as the 5th, so the group never takes longer than ~300ms.

## Together: remove the exiting element from the flow

Siblings close the gap *while* the removed item fades, not after.

```tsx
<ul>
  <AnimatePresence mode="popLayout" initial={false}>
    {chips.map((chip) => (
      <motion.li
        key={chip.id}
        layout
        exit={{ opacity: 0, scale: 0.95 }}
        transition={{ duration: 0.2, ease: [0.23, 1, 0.32, 1] }}
      >
        {chip.label}
      </motion.li>
    ))}
  </AnimatePresence>
</ul>
```

Without a library: before running the exit, read the element's offset, set `position: absolute` with that `top`/`left` on it (the parent needs `position: relative`), then animate it out. Animate the siblings with FLIP or let them reflow.

## Together: crossfade views in a resizing container

The container's resize and the content swap start in the same commit with the same duration and easing family. Give the wrapper `position: relative` so it is the containing block for `popLayout` both before and during layout projection (otherwise Motion 14.2 can measure an exiting view against an outer offset parent and shift it into the clipped area). Forward the ref to the root `motion.div` so `AnimatePresence mode="popLayout"` pops the exiting view out of flow immediately, move focus out **before** setting DOM `inert` (the WICG polyfill blurs synchronously on `el.inert = true`), and disable form controls inside an exiting view if this container lives inside an enclosing `<form>` (see the imperative `fieldset.disabled` + body wrapper pattern in Direction-aware steps below):

```tsx
import { forwardRef, useLayoutEffect, useRef } from "react";
import { AnimatePresence, motion, useIsPresent, useReducedMotion } from "motion/react";

const SWAP_DURATION = 0.24;

function mergeRefs<T>(...refs: Array<React.Ref<T> | undefined>) {
  return (node: T | null) => {
    refs.forEach((ref) => {
      if (typeof ref === "function") ref(node);
      else if (ref) (ref as React.MutableRefObject<T | null>).current = node;
    });
  };
}

const SwapView = forwardRef<HTMLDivElement, { children: React.ReactNode }>(
  function SwapView({ children }, forwardedRef) {
    const isPresent = useIsPresent();
    const reduced = useReducedMotion();
    const localRef = useRef<HTMLDivElement | null>(null);

    // Move focus out before setting DOM `inert` (React 18/19 and WICG polyfill safe)
    useLayoutEffect(() => {
      const el = localRef.current;
      if (!el) return;
      if (!isPresent && el.contains(document.activeElement)) {
        (el.parentElement?.closest("[tabindex]") as HTMLElement | null)?.focus({ preventScroll: true });
      }
      el.inert = !isPresent;
    }, [isPresent]);

    return (
      <motion.div
        ref={mergeRefs(forwardedRef, localRef)}
        aria-hidden={!isPresent}
        style={{ pointerEvents: isPresent ? "auto" : "none" }}
        initial={reduced ? { opacity: 0 } : { opacity: 0, scale: 0.96 }}
        animate={reduced ? { opacity: 1 } : { opacity: 1, scale: 1 }}
        exit={reduced ? { opacity: 0 } : { opacity: 0, scale: 0.96 }}
        transition={{ duration: SWAP_DURATION, ease: "easeOut" }}
      >
        {children}
      </motion.div>
    );
  },
);

const reduced = useReducedMotion();

<motion.div
  layout={!reduced}
  transition={{ duration: SWAP_DURATION, ease: [0.25, 1, 0.5, 1] }}
  style={{ position: "relative", overflow: "hidden" }}
  tabIndex={-1}
>
  <AnimatePresence initial={false} mode="popLayout">
    <SwapView key={view}>{content}</SwapView>
  </AnimatePresence>
</motion.div>
```

- Driving resize via `layout` (or pre-measured heights known before calling `setView`) starts the container resize and view swap in the same commit with one shared `SWAP_DURATION`. Keep `position: "relative"` on the wrapper so `popLayout` measures and projects against the same containing block. If you vary duration by height delta, compute it before swapping `view` and pass it through `AnimatePresence custom` / `usePresenceData()` so the outgoing child receives the same duration.
- The height uses a strong `ease-out`, and the content uses a lighter curve from the same family, so the swap stays visible without falling out of sync.
- `key` on the child is what tells `AnimatePresence` a view left. A missing key is the first thing to check when an exit doesn't play.
- If the container is part of a larger component (a drawer), bring that component's own open duration in line with this one so the whole thing feels like one entity.

## Direction-aware steps

Give the `popLayout` wrapper `position: relative; overflow: hidden` (so the 110% slide never widens document scroll), forward the ref to the root `motion.div`, move focus out **before** disabling the fieldset and setting DOM `inert` imperatively in `useLayoutEffect` (React commits JSX `disabled` before layout effects, which blurs focused inputs in Chromium before focus transfers), wrap `{children}` in a `<div>` inside `<fieldset>` so supplied children can never become a direct exempt `<legend>`, and branch on `useReducedMotion()` to drop the 110% slide and button layout shift while keeping the opacity swap:

```tsx
const [[step, direction], setStep] = useState([0, 0]);
const reduced = useReducedMotion();
const go = (d: 1 | -1) => setStep(([s]) => [s + d, d]);

const slideVariants = {
  initial: (d: number) => ({ x: `${110 * d}%`, opacity: 0 }),
  active: { x: "0%", opacity: 1 },
  exit: (d: number) => ({ x: `${-110 * d}%`, opacity: 0 }),
};

const fadeVariants = {
  initial: { opacity: 0 },
  active: { opacity: 1 },
  exit: { opacity: 0 },
};

const StepSlide = forwardRef<
  HTMLDivElement,
  { direction: number; reduced: boolean; children: React.ReactNode }
>(function StepSlide({ direction, reduced, children }, forwardedRef) {
  const isPresent = useIsPresent();
  const localRef = useRef<HTMLDivElement | null>(null);
  const fieldsetRef = useRef<HTMLFieldSetElement | null>(null);

  useLayoutEffect(() => {
    const el = localRef.current;
    if (!el) return;
    if (!isPresent && el.contains(document.activeElement)) {
      (el.parentElement?.closest("[tabindex]") as HTMLElement | null)?.focus({ preventScroll: true });
    }
    if (fieldsetRef.current) fieldsetRef.current.disabled = !isPresent;
    el.inert = !isPresent;
  }, [isPresent]);

  return (
    <motion.div
      ref={mergeRefs(forwardedRef, localRef)}
      custom={direction}
      variants={reduced ? fadeVariants : slideVariants}
      initial="initial"
      animate="active"
      exit="exit"
      aria-hidden={!isPresent}
      style={{ pointerEvents: isPresent ? "auto" : "none" }}
    >
      {/* Disables exiting form controls after focus handoff; inner <div> prevents a direct exempt <legend> */}
      <fieldset ref={fieldsetRef} style={{ border: 0, margin: 0, padding: 0, minInlineSize: 0 }}>
        <div>{children}</div>
      </fieldset>
    </motion.div>
  );
});

<MotionConfig
  transition={
    reduced ? { duration: 0.15, ease: "easeOut" } : { type: "spring", visualDuration: 0.35, bounce: 0 }
  }
>
  <div style={{ position: "relative", overflow: "hidden" }} tabIndex={-1}>
    <AnimatePresence mode="popLayout" initial={false} custom={direction}>
      <StepSlide key={step} direction={direction} reduced={Boolean(reduced)}>
        {content}
      </StepSlide>
    </AnimatePresence>
  </div>
  <motion.div layout={!reduced}>{/* Back / Continue follow height only when motion is allowed */}</motion.div>
</MotionConfig>
```

`custom` goes on **both** `AnimatePresence` and the child. The exiting child reads the latest direction from `AnimatePresence`. Without that, it uses the direction it had when it mounted.

For small containers or similar views, swap the 110% slide for a crossfade with an 8px shift and a light blur. The eyes barely move and the change still reads.

## Sequence: one draw after another

```css
.square {
  animation: draw 0.6s cubic-bezier(0.645, 0.045, 0.355, 1) forwards;
}

.checkmark {
  animation: draw 0.4s cubic-bezier(0.645, 0.045, 0.355, 1) forwards;
  animation-delay: 0.5s; /* just before the square's 0.6s ends */
}

@keyframes draw {
  to { stroke-dashoffset: 0; }
}
```

With `pathLength="100"` on both paths, `stroke-dasharray: 100; stroke-dashoffset: 100` hides each one with round numbers. Starting the checkmark 0.1s before the square finishes makes the handoff read as one gesture.

## Sequence: morph between two rich states with a crossfade

`mode="wait"` is the safe default when a container changes width *and* height between dense views. To keep a crossfade anyway:

1. Keep one interactive active view (Copy A, animating only the **enter**). Render the exiting overlay (Copy B) as strictly decorative and non-interactive (`aria-hidden="true"`, `inert`, `pointer-events: none`, no duplicate IDs) at `position: absolute`, `opacity: 0`, becoming visible only while **exiting** with a keyframe that starts at `opacity: 1` and fades out.
2. Give the exiting copy its own transform depending on where the container is going. Scale it up if the next state is larger and down if it is smaller, with `scaleX` pulling it toward the center when the container narrows so it doesn't bleed out of the edges.
3. With a handful of states, hardcode these values (and the spring bounce) per state pair, and pass them through `custom`. Smaller states get more bounce.

## Carry: steer a shared layout animation through its parent

You can't customize the path a `layoutId` animation takes, but you can move the container it lands in.

```tsx
<motion.div
  animate={{ y: 73 }}
  transition={{ delay: 0.13, duration: 0.3, ease: [0.23, 1, 0.32, 1] }}
>
  {selected.map((img) => (
    <motion.img key={img.id} layoutId={img.id} src={img.src} />
  ))}
</motion.div>
```

The images morph into the bin *and* drop with it. Show the bin's front face with a delay timed to when the images have almost landed, so they never visibly pass through it.

## Imperative orchestration (`useAnimate`)

Use this only when several elements coordinate across several events and you need to await completion.

```tsx
const [scope, animate] = useAnimate();
const running = useRef<ReturnType<typeof animate>[]>([]);

function play(start: () => ReturnType<typeof animate>[]) {
  running.current.forEach((a) => a.stop()); // stop prior run before starting new animations
  const steps = start();
  running.current = steps;
  return Promise.all(steps);
}

const onEnter = async () => {
  await play(() => [
    animate("[data-animate='icon']", { y: -4 }, { duration: 0.3 }),
    ...[...scope.current.querySelectorAll("[data-animate='line']")].map((el, i) =>
      animate(
        el,
        { strokeDashoffset: [1.05, 0] },
        { duration: 0.5, times: [0.7, 0.9], delay: i === 1 ? 0 : 0.04 },
      ),
    ),
  ]);
};

const onClick = () => {
  // Use `null` as the first keyframe so a repeat click continues from the live scale instead of jumping to 1
  play(() => [animate("[data-animate='bg']", { scale: [null, 0.96, 1.02, 1] }, { duration: 0.4 })]);
};

const onLeave = async () => {
  await play(() => [/* reset every element */]);
  startIdle(); // only once the reset has finished
};

function startIdle() {
  // Tracked via play(), so prior animations stop before starting the idle loop
  play(() => [
    animate("[data-animate='icon']", { y: [0, -3, 0] }, {
      delay: 2.5,
      repeat: Infinity,
      repeatDelay: 6,
    }),
  ]);
}
```

- Target elements with `data-animate` selectors inside `scope` instead of keeping a ref per element.
- Await `Promise.all` when the durations differ. Awaiting just one animation is only safe when they all share a duration.
