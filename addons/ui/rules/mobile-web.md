# Mobile web and WebView

Platform-layer CSS, viewport, touch, gesture, and haptic rules for mobile web apps, PWAs, and Tauri mobile WebViews (iOS WKWebView and Android WebView). Pair with [ui-craft.md](ui-craft.md) for visual craft, [animation-performance.md](animation-performance.md) for frame budgets, and [animate](../animate/SKILL.md) for motion design.

## Hard rules

1. **Scope every fix to its reason.** `user-select: none` is right on a button and a defect on body copy; `overscroll-behavior: none` is right on an app shell and wrong on an article where pull-to-refresh belongs.
2. **Use capability media queries, never user-agent sniffing.** Gate on `(hover: hover)`, `(pointer: fine)`, `(pointer: coarse)`, `env()`, and `dvh`.
3. **Support touch and pointer simultaneously.** iPads with trackpads, touch laptops, and phones with mice all exist; never branch exclusively by viewport width.
4. **Never disable zoom.** `user-scalable=no` and `maximum-scale=1` break accessibility. Fix input font size instead.
5. **Verify on real hardware.** Desktop device emulation cannot reproduce sticky hover, tap highlights, tap delay, rubber-banding, safe areas, software keyboards, 120Hz WebView budgets, or haptic timing. For Tauri mobile apps, judge feel on a release build on an older mid-range phone.

## Quick symptom table

| Symptom | Fix |
| --- | --- |
| Hover state sticks after tap | Wrap `:hover` in `@media (hover: hover) and (pointer: fine)` |
| Gray or blue flash on tap | `html { -webkit-tap-highlight-color: transparent; }` + custom `:active` |
| App shell overflows or clips behind browser chrome | `100dvh` for app shells/drawers, `100svh` for heroes |
| Page zooms into input and stays zoomed | `font-size: 16px` minimum on `input, textarea, select` |
| Tap feels laggy | `touch-action: manipulation` + instant `:active` / `pointerdown` feedback |
| Pull-to-refresh or page bounce hijacks scroll | `overscroll-behavior: none` on `html, body`; `contain` on inner scrollables |
| Content clips under notch or home indicator | `viewport-fit=cover` + `env(safe-area-inset-*, 0px)` |
| Long-press selects button text or opens callout | `user-select: none` + `-webkit-touch-callout: none` on controls only |
| Text inflates unexpectedly in landscape | `html { -webkit-text-size-adjust: 100%; }` |
| Horizontal carousel jitters vertically | `touch-action: pan-y` on track, or native `scroll-snap-type: x mandatory` |
| Status bar color mismatches header or theme | `color-scheme` + per-scheme `theme-color` meta tags |

## Platform-layer fixes

### 1. Sticky hover

Wrap every `:hover` rule in `@media (hover: hover) and (pointer: fine)` so touch taps never leave buttons stuck in hover state. Both conditions matter: `(pointer: fine)` filters out coarse touchscreens that falsely advertise hover. In Tailwind v4, `hover:` compiles to `@media (hover: hover)` by default; in v3, enable `future.hoverOnlyWhenSupported`. Always pair with `:active` for touch feedback.

### 2. Tap highlight flash

Disable the default translucent tap flash globally once, then ensure every interactive control defines its own `:active` state:

```css
html {
  -webkit-tap-highlight-color: transparent;
}
```

### 3. Dynamic viewport height and keyboard resize

`100vh` equals the largest viewport with chrome collapsed, so bottom-pinned bars sit under the browser bar on load.

- Use `height: 100dvh` for app shells, drawers, and bottom-pinned layouts that should track visible height.
- Use `min-height: 100svh` for hero sections so scrolling does not trigger layout jumps.
- Add `interactive-widget=resizes-content` to the viewport meta tag so the Android software keyboard shrinks the layout viewport and `100dvh` / bottom-pinned inputs stay visible.

### 4. Input zoom and mobile keyboards

iOS Safari and WKWebView zoom the page when focusing any input with `font-size < 16px` and do not zoom back out on blur. Set `font-size: 16px` minimum on `input, textarea, select` (or inside `@media (pointer: coarse)` if desktop requires smaller inputs).

Always declare the right virtual keyboard attributes: `inputmode="numeric"` for codes, `inputmode="decimal"` for amounts, `type="email"` and `type="tel"` where appropriate, `autocapitalize="none"` and `autocorrect="off"` on usernames/codes, and `enterkeyhint="send"` / `"search"` / `"done"`.

### 5. Laggy taps

Two causes stack: the 300ms double-tap zoom delay and waiting for `click` release.

- Apply `touch-action: manipulation` on `button, a, [role="button"]` to fire clicks immediately without waiting for double-tap zoom.
- Give visual feedback on `:active` (or `pointerdown` in JS) with `transform: scale(0.97)` over `100-150ms` `ease-out`.

### 6. Pull-to-refresh and scroll chaining

Set `overscroll-behavior: none` on `html, body` for app shells, canvases, and draggable sheet views (omit on document pages where pull-to-refresh is expected). Set `overscroll-behavior: contain` on inner scroll containers (sheets, sidebars, message lists) so local bounce stays native without scrolling the page behind it. Never attach a non-passive `touchmove` + `preventDefault()` listener to block overscroll.

### 7. Safe areas and notches

Add `viewport-fit=cover` to the viewport meta tag (without it, `env(safe-area-inset-*)` evaluates to `0px`), then pad fixed headers, bottom bars, sheets, and toasts using `env(safe-area-inset-top, 0px)` and `env(safe-area-inset-bottom, 0px)`.

### 8. Scoped text selection and callouts

Prevent accidental selection and iOS long-press callouts on controls only, never on `body`:

```css
button, [role="button"], .tab, .chip, .drag-handle {
  user-select: none;
  -webkit-user-select: none;
  -webkit-touch-callout: none;
}
```

### 9. Landscape font inflation

Set `html { -webkit-text-size-adjust: 100%; }` so mobile Safari and WKWebView do not unpredictably enlarge text when rotating to landscape.

### 10. Gesture axis locking and carousels

Declare which axes the browser still owns:

- `touch-action: pan-y` on horizontal carousels (browser keeps vertical scroll, component handles horizontal drag).
- `touch-action: pan-x` on vertical sheet drag handles.
- `touch-action: none` only on surfaces that truly own both axes (sliders, custom drag canvases), never on content users must scroll past.

When a carousel is native scroll rather than a custom gesture, prefer `scroll-snap-type: x mandatory` on the track and `scroll-snap-align: start` on slides so native physics handle momentum.

### 11. Status bar and theme color

Set `<meta name="color-scheme" content="light dark">` and provide one `<meta name="theme-color">` per color scheme matching the top header background (not the accent brand color). If the app toggles themes via a CSS class rather than OS preference, update the `theme-color` meta tag in JavaScript on toggle. For PWAs, match `theme_color` and `background_color` in the manifest and configure `apple-mobile-web-app-status-bar-style`.

## Baseline boilerplate

Ship this floor before the first mobile component:

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content" />
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#ffffff" />
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0a0a0a" />
<meta name="color-scheme" content="light dark" />
```

```css
html {
  -webkit-tap-highlight-color: transparent;
  -webkit-text-size-adjust: 100%;
}

/* App shells, canvases, and Tauri mobile WebViews (omit on document pages where pull-to-refresh is expected) */
.app-shell,
html[data-app-shell],
html[data-app-shell] body {
  overscroll-behavior: none;
}

input, textarea, select {
  font-size: 16px;
}

button, a, [role="button"] {
  touch-action: manipulation;
}

button, [role="button"] {
  user-select: none;
  -webkit-user-select: none;
  -webkit-touch-callout: none;
}

@media (hover: hover) and (pointer: fine) {
  /* All :hover rules live here */
}
```

## Mobile motion, gestures, and WebView craft

These rules apply equally to mobile browsers and Tauri mobile WebViews:

- **No hover affordances.** Every cue that desktop puts on hover must live in press feedback, layout/position, or be removed.
- **Mobile frequency gate.**
  - `100+ times/day` (tab switches, keyboard open/close, scrolling, settings toggles): **no animation**.
  - `Tens of times/day` (press feedback, row selection): near-imperceptible only (`< 150ms`) or nothing.
  - `Occasional` (sheets, modals, toasts): standard animation (`<= 300ms`).
  - `Rare / first-time` (onboarding, success celebration): delight budget lives here.
- **Instant peer tab switches.** Never slide between bottom tabs. Tabs are peers, not a navigation hierarchy; sliding implies false depth and slows down a high-frequency action.
- **Touch target padding and finger drift.** Maintain at least `44x44pt` (`48dp` Android) hit areas using padding or an expanded pseudo-element without inflating the visual icon. Allow slight finger drift (around `10-16px`) before cancelling a press, and support drag-away-to-cancel.
- **Drag axis hysteresis (~10px).** Require ~10px of directional travel before committing a custom pan gesture so horizontal row swipes do not steal vertical page scroll (and vertical sheet drags do not block horizontal carousels). Use Pointer Events with `setPointerCapture` so drags survive leaving element bounds, and ignore secondary touch points once a drag starts.
- **Interruptible springs from live position.** Cancel any running animation on `pointerdown` and start from the element's live on-screen transform (presentation value), never from `0` or the logical target. Hand off release velocity directly into the settling spring so there is no visible seam between drag and settle.
- **Momentum projection and rubber-banding.** Decide snap/dismiss targets from the projected resting position (not distance alone) so a quick flick commits cleanly, and apply progressive rubber-band damping past boundaries instead of hard stops:

```js
// Exponential-decay momentum projection (decelerationRate 0.998 normal, 0.99 snappier)
function project(velocityPxPerSec, decelerationRate = 0.998) {
  return ((velocityPxPerSec / 1000) * decelerationRate) / (1 - decelerationRate);
}

// Progressive resistance past a boundary
function rubberband(overshoot, dimension, constant = 0.55) {
  return (overshoot * dimension * constant) / (dimension + constant * Math.abs(overshoot));
}
```

- **Clamp dismissal overshoot.** When a spring dismisses a sheet or drawer off-screen, clamp overshoot (no bounce past the edge) so the surface does not spring past the viewport and flash a gap.
- **Synced backdrop opacity.** Derive scrim opacity directly from the sheet's live translation progress (clamped `0` to `1`) instead of running a separate timed fade that drifts out of sync during drag.
- **Transform-only scroll headers.** Never animate `height` to collapse a header on scroll. Keep a fixed-height container with `overflow: hidden` and drive `transform` and `opacity` clamped to the scroll range.
- **No enter animations on virtualized rows.** In virtualized or recycled lists, mount/enter animations replay as rows recycle during scroll and cause flicker. Animate the list container once on mount, or animate layout reflow only.
- **Keyboard frame sync.** Keep bottom-pinned composers and footers synchronized with the real keyboard viewport (`interactive-widget=resizes-content`, `window.visualViewport` resize/scroll offsets, or native WebView inset events), never a guessed JS transition duration.
- **Mobile toasts.** Cap entry at `<= 300ms` (`ease-out`), exit in the same direction they entered, exit ~20% faster than entry (`240-250ms`), and always offset by `env(safe-area-inset-bottom, 0px)`.
- **Haptics (Tauri mobile plugins / native bridges).**
  - Picker ticks, slider detents, segmented control steps: **selection** haptic.
  - Sheet detent catch, snap home, drag commit: **light impact**.
  - Heavy landing or destructive commit: **medium impact**.
  - Operation success or failure: **notification** success/error.
  - Rules: fire on the exact same frame as the causal visual event (never after an animation finishes), emit at most one haptic per semantic threshold crossing (never on scroll or per frame), and always pair with a visible cue (users disable haptics or use silent hardware).
- **120Hz frame budget (8ms).** Modern phones run at 120Hz (`8ms` per frame). Keep motion strictly on `transform` and `opacity`, avoid `setState` per frame, and profile on a real release build.
- **Reduced motion and OS font scaling.** Honor `prefers-reduced-motion: reduce` by replacing slides, springs, and overshoot with short opacity crossfades. Never animate to hardcoded pixel heights that break when OS font scaling enlarges text; use `transform` percentages or measure dynamically.

## Never ship

| Never | Instead |
| --- | --- |
| `user-scalable=no` or `maximum-scale=1` | `16px` inputs to prevent zoom |
| Ungated `:hover` styles | `@media (hover: hover) and (pointer: fine)` |
| `100vh` for app shells or bottom-pinned UI | `100dvh` |
| `100dvh` on a marketing hero | `100svh` |
| Press feedback on `click` only | `:active` / `pointerdown` |
| `touchmove` + `preventDefault()` for overscroll | `overscroll-behavior` |
| `user-select: none` on `body` | Controls only |
| `touch-action: none` on scrollable content | `pan-x` or `pan-y` |
| `env(safe-area-inset-*)` without `viewport-fit=cover` | Include `viewport-fit=cover` in viewport meta |
| One `theme-color` for both light and dark | Per-scheme `theme-color` meta tags |
| Sliding transitions between peer tabs | Instant tab switch |
| Enter animations on virtualized list rows | Container entrance or reflow only |
| Distance-only swipe dismissal | Velocity projection (`project()`) or distance |
| Hard stop at drag boundaries | Progressive `rubberband()` resistance |
| Haptic per frame or as the sole feedback | Max 1 per causal event, paired with visual |
| Calling mobile fixed from desktop emulation | Verify on real hardware (release build) |
