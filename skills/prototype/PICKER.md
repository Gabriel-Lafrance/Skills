# The Picker

The picker's appearance is **not a design decision**: it is this spec. Copy the markup, CSS, and wiring below verbatim; the only values that change per run are the variant names and count. It stays identical across every project so it always reads as harness chrome, never as part of the design being judged. Do not restyle it with the project's tokens, fonts, or colors.

It is a floating dark pill, bottom-center. Dark glass works on top of any page (light or dark), which is why it is not theme-aware.

## Markup

The sliding highlight span first, one button per variant, a hairline divider, then the replay button (only when at least one variant has motion to re-trigger):

```html
<nav class="proto-picker" aria-label="Prototype variants">
  <span class="proto-picker-highlight" aria-hidden="true"></span>
  <button class="proto-picker-item" data-active aria-current="true">Quiet</button>
  <button class="proto-picker-item">Editorial</button>
  <button class="proto-picker-item">Playful</button>
  <span class="proto-picker-divider" aria-hidden="true"></span>
  <button class="proto-picker-item proto-picker-replay" aria-label="Replay animation (R)">↻</button>
</nav>
```

In a framework, keep the class names and structure; only the rendering syntax changes.

## Styles

```css
.proto-picker {
  position: fixed;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 2147483647;
  display: flex;
  align-items: center;
  gap: 2px;
  max-width: calc(100vw - 16px);
  max-width: calc(100dvw - 16px);
  overflow-x: auto;
  overscroll-behavior-x: contain;
  scrollbar-width: none;
  padding: 0 4px;
  border-radius: 999px;
  background: rgba(10, 10, 10, 0.82);
  -webkit-backdrop-filter: blur(12px) saturate(1.4);
  backdrop-filter: blur(12px) saturate(1.4);
  box-shadow:
    0 0 0 1px rgba(255, 255, 255, 0.08) inset,
    0 8px 24px rgba(0, 0, 0, 0.24),
    0 2px 6px rgba(0, 0, 0, 0.12);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  font-size: 13px;
  line-height: 1;
  -webkit-font-smoothing: antialiased;
  user-select: none;
  -webkit-user-select: none;
}

.proto-picker::-webkit-scrollbar {
  display: none;
}

.proto-picker-highlight {
  position: absolute;
  top: 6px;
  left: 0;
  height: 32px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.12);
}

/* The slide is enabled only after first paint (data-ready), so load doesn't animate. */
.proto-picker[data-ready] .proto-picker-highlight {
  transition:
    transform 250ms cubic-bezier(0.23, 1, 0.32, 1),
    width 250ms cubic-bezier(0.23, 1, 0.32, 1);
}

.proto-picker-item {
  position: relative; /* sits above the highlight */
  flex-shrink: 0;
  white-space: nowrap;
  display: flex;
  align-items: center;
  justify-content: center;
  min-width: 44px;
  height: 44px;
  padding: 0 12px;
  border: 0;
  border-radius: 999px;
  background: transparent;
  color: rgba(255, 255, 255, 0.55);
  font: inherit;
  cursor: pointer;
  transition:
    color 150ms ease-out,
    transform 160ms cubic-bezier(0.23, 1, 0.32, 1);
}

@media (hover: hover) and (pointer: fine) {
  .proto-picker-item:hover {
    color: rgba(255, 255, 255, 0.85);
  }
}

.proto-picker-item:active {
  transform: scale(0.97);
}

.proto-picker-item:focus-visible {
  outline: 2px solid rgba(255, 255, 255, 0.4);
  outline-offset: -4px;
}

.proto-picker-item[data-active] {
  color: #fff;
}

.proto-picker-divider {
  flex-shrink: 0;
  width: 1px;
  height: 16px;
  margin: 0 4px;
  background: rgba(255, 255, 255, 0.12);
}

.proto-picker-replay {
  padding: 0 10px;
  font-size: 14px;
}

.proto-picker[data-position="top"] {
  bottom: auto;
  top: 24px;
}

/* Placed after base button rules so reduced-motion overrides equal-specificity rules */
@media (prefers-reduced-motion: reduce) {
  .proto-picker[data-ready] .proto-picker-highlight,
  .proto-picker-item {
    transition: none;
  }
  .proto-picker-item:active {
    transform: none;
  }
}
```

## Rules

- **Verbatim.** These values are the spec. No project fonts, no brand colors, no theme switching, no extra shadows or borders.
- **The highlight slides; the variant swap stays instant.** The active pill animates between buttons (250ms, strong ease-out) as spatial feedback on the picker itself, while the variant being previewed still switches with no transition. The `width` transition is a deliberate exception to the transform/opacity rule: the highlight is 32px tall, absolutely positioned, and has no layout dependents, so the paint cost is negligible. Every picker button keeps a native `44x44px` minimum hit target (`ux:quality-floor`) and the bar scrolls horizontally inside `calc(100dvw - 16px)` so narrow viewports and zoomed layouts keep every variant reachable.
- **One allowed modification:** if a variant occupies the bottom-center of the screen (a toast stack, a bottom sheet, a dock), set `data-position="top"` so the picker never covers the work. Nothing else about it may move or change.
- **Replay is conditional.** Render the replay button and its divider only when at least one variant has an entrance or state animation worth re-triggering; a static comparison gets a shorter pill.

## Behavior contract

The contract is fixed regardless of how the harness renders:

- Number keys `1-N` and `←`/`→` switch variants; `R` replays only when the Replay button is rendered. Scope shortcuts away from the rendered variant: handle them only when focus is on `document.body` or inside `.proto-picker`, and ignore events when focus is inside `#stage`, any form field, or when a modifier is held, so arrow keys never hijack interactive widgets (tabs, lists, menus, buttons) inside a variant.
- Clicking an item switches to it; exactly one item carries `data-active` and `aria-current="true"` at all times, and the highlight slides to it.
- Selection persists across reload via a URL param (`?v=2`), falling back to variant 1. The highlight takes its initial position without animating (`data-ready` is added after first paint).
- Switching re-mounts the variant (so entrance animations re-run); the replay key re-mounts without switching.

## Reference wiring

Verbatim for the standalone-HTML branch; in a framework, keep the same behavior but express it idiomatically (state instead of `innerHTML`, a keyed re-mount instead of `requestAnimationFrame`, refs + a layout effect for the highlight measurement).

```js
// `variants` is an array of render functions, one per variant, in picker order.
const stage = document.getElementById('stage');
const picker = document.querySelector('.proto-picker');
const highlight = picker.querySelector('.proto-picker-highlight');
const items = [...picker.querySelectorAll('.proto-picker-item:not(.proto-picker-replay)')];
const replay = picker.querySelector('.proto-picker-replay');
let current = 0;
let mountFrame = 0;
let persistTimer = 0;
let pendingPersist = -1;

function moveHighlight() {
  const el = items[current];
  highlight.style.width = el.offsetWidth + 'px';
  highlight.style.transform = `translateX(${el.offsetLeft}px)`;
}

function mount(i) {
  cancelAnimationFrame(mountFrame);
  stage.innerHTML = '';
  // Clear first, render next frame, so entrance animations re-run.
  mountFrame = requestAnimationFrame(() => { stage.innerHTML = variants[i](); });
}

function writeVariantUrl(i) {
  pendingPersist = -1;
  clearTimeout(persistTimer);
  const url = new URL(location);
  url.searchParams.set('v', i + 1);
  try { history.replaceState(null, '', url); } catch { /* ignore history quota errors */ }
}

function flushPersist() {
  if (pendingPersist !== -1) writeVariantUrl(pendingPersist);
}

function persistVariant(i, defer) {
  // Persist discrete selections immediately; debounce only held-key repeats and flush on keyup/pagehide.
  if (!defer) { writeVariantUrl(i); return; }
  pendingPersist = i;
  clearTimeout(persistTimer);
  persistTimer = setTimeout(flushPersist, 150);
}

function updateItemState(el, active) {
  el.toggleAttribute('data-active', active);
  if (active) el.setAttribute('aria-current', 'true');
  else el.removeAttribute('aria-current');
}

function setActive(i, { focus = false, deferUrl = false } = {}) {
  if (i < 0 || i >= variants.length) return;
  current = i;
  items.forEach((el, j) => updateItemState(el, j === i));
  if (focus) items[i].focus({ preventScroll: true });
  items[i].scrollIntoView({ block: 'nearest', inline: 'nearest' });
  moveHighlight();
  mount(i);
  persistVariant(i, deferUrl);
}

function hasModifier(e) {
  return e.metaKey || e.ctrlKey || e.altKey || e.shiftKey;
}

function isEditable(el) {
  return /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName) || el.isContentEditable;
}

function isPickerContext(el) {
  return el === document.body || picker.contains(el);
}

function canHandleShortcut(e) {
  if (hasModifier(e)) return false;
  if (!(e.target instanceof Element)) return false;
  if (stage.contains(e.target) || isEditable(e.target)) return false;
  return isPickerContext(e.target);
}

function digitIndex(key) {
  if (!/^[1-9]$/.test(key)) return -1;
  const idx = Number(key) - 1;
  return idx < variants.length ? idx : -1;
}

function targetIndexForKey(key) {
  if (key === 'ArrowRight') return (current + 1) % variants.length;
  if (key === 'ArrowLeft') return (current - 1 + variants.length) % variants.length;
  return digitIndex(key);
}

function isArrowKey(key) {
  return key === 'ArrowRight' || key === 'ArrowLeft';
}

function isReplayKey(key) {
  return Boolean(replay) && key.toLowerCase() === 'r';
}

function onKeyDown(e) {
  if (!canHandleShortcut(e)) return;
  if (isReplayKey(e.key)) { mount(current); return; }
  const next = targetIndexForKey(e.key);
  if (next === -1) return;
  if (isArrowKey(e.key)) e.preventDefault();
  setActive(next, { focus: picker.contains(e.target), deferUrl: e.repeat });
}

items.forEach((el, i) => el.addEventListener('click', () => setActive(i)));
replay?.addEventListener('click', () => mount(current));
window.addEventListener('resize', moveHighlight);
window.addEventListener('pagehide', flushPersist);
document.addEventListener('keyup', flushPersist);
document.addEventListener('keydown', onKeyDown);

const requested = parseInt(new URLSearchParams(location.search).get('v'), 10);
setActive(requested >= 1 && requested <= variants.length ? requested - 1 : 0);
// Enable the slide only after first paint, so load doesn't animate.
requestAnimationFrame(() => requestAnimationFrame(() => picker.setAttribute('data-ready', '')));
```
