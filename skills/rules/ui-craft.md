# UI craft

Tactile polish, typography, surfaces, and component micro-interactions. Pair with [user-experience.md](user-experience.md) for flows, copy, and quality floors, [mobile-web.md](mobile-web.md) for touch and WebView behavior, [animation-performance.md](animation-performance.md) for frame budgets, and [animate](../animate/SKILL.md) or [review-animations](../review-animations/SKILL.md) for motion architecture.

## Typography

- **Tabular digits for changing values.** Apply `font-variant-numeric: tabular-nums` to counters, timers, tables, prices, and tickers so numbers do not jitter horizontally when values update.
- **Size-specific tracking.** Never apply one fixed `letter-spacing` across all sizes. Tighten large display headings (for example `-0.02em`), keep body text near `0`, and add slight positive tracking on very small labels for legibility.
- **Inverse leading.** Keep `line-height` tight on large headings (`1.05` to `1.15`) and comfortable on body copy (`1.45` to `1.6`). Increase leading for scripts with tall ascenders or descenders; tighten slightly for dense data UI.
- **Hierarchy as a set.** Combine weight, size, and leading together instead of relying on size alone. Weight adds emphasis without consuming extra horizontal or vertical space.
- **Optical sizing.** Set `font-optical-sizing: auto` so variable and system fonts adapt stroke contrast and spacing to their rendered size.
- **Readable measure.** Cap body paragraphs around 65 characters (`max-width: 65ch`).
- **Scale layout with text.** Define spacing and component sizing in `rem` or `em` rather than rigid `px` so user text-size preferences scale cleanly without clipping.
- **System font default.** Default to the platform's system font stack (`system-ui, sans-serif`) unless the product identity specifies a custom face; system fonts already ship tuned optical sizing and legibility tables.

```css
:root {
  font: 100%/1.5 system-ui, sans-serif;
}

.display-heading {
  font-size: clamp(2rem, 5vw, 4rem);
  line-height: 1.05;
  letter-spacing: -0.02em;
  font-optical-sizing: auto;
}

.prose {
  max-width: 65ch;
}

.metric {
  font-variant-numeric: tabular-nums;
}
```

## Formatting and layout polish

- **Timestamps.** Switch relative timestamps ("3 hours ago", "5 days ago") to an absolute date after one week. Never print "340 days ago".
- **Pluralization.** Use `Intl.PluralRules` instead of naive string concatenation so counts never print "1 members".
- **Fixed-aspect media in flex rows.** Set `flex-shrink: 0` on avatars, thumbnails, and leading icons so flex layouts never squish them into ovals.
- **Eased gradients.** When a two-stop linear gradient fade shows a visible hard edge, add intermediate color stops along an ease curve so the transition disappears smoothly.

## Surfaces, materials, and depth

- **Translucent floating chrome.** Build floating navbars, toolbars, and sheets with a semi-transparent background, `backdrop-filter: blur(20px) saturate(180%)`, and a subtle bright top edge so content scrolls underneath instead of hitting a flat opaque wall.
- **Material weight hierarchy.** Use heavier, darker materials to separate structural regions (sidebars) and lighter materials to highlight interactive controls. Never stack a light translucent surface on top of another translucent surface because legibility collapses. Larger surfaces read as thicker: pair them with stronger blur and deeper shadows than small chips, and use heavier shadows over busy text content than over plain backgrounds.
- **Dim to focus, separate to keep flow.** Modal tasks pair a surface with a dimming scrim and optionally recess the background. Non-blocking parallel panels use translucency and spatial offset without a scrim so the user keeps flow. On stacked sheets, progressively dim and push back each parent layer.
- **Vibrancy over blur.** Avoid flat muted gray text on blurred or translucent surfaces. Raise contrast, use a slightly heavier font weight, and add a small tracking bump. Place brand or status fills on solid layers rather than translucent foregrounds.
- **Scroll edge masks over hard dividers.** Where scrolling content passes under a sticky header or floating bar, use a subtle gradient or blur fade mask instead of a permanent `1px` border, applied only where overlap occurs.
- **Materialize glass surfaces.** Animate blur radius (under `20px`) and a subtle scale together on enter and exit so translucent surfaces feel like a material arriving rather than a flat opacity fade.
- **Transparency and contrast preferences.** Always support `prefers-reduced-transparency: reduce` and `prefers-contrast: more` alongside `prefers-reduced-motion: reduce`.
- **Comfort and vestibular safety.** Avoid full-viewport moving backgrounds, slow looping oscillations near `0.2Hz` (one cycle per 5 seconds), and abrupt dark-to-light brightness jumps (ease theme changes). Make large moving surfaces semi-transparent while traveling, or fade them out during large repositions and back in once settled.

```css
.floating-toolbar {
  background: rgba(255, 255, 255, 0.65);
  backdrop-filter: blur(20px) saturate(180%);
  border-top: 1px solid rgba(255, 255, 255, 0.4);
}

@media (prefers-reduced-transparency: reduce) {
  .floating-toolbar {
    background: var(--surface-solid, #ffffff);
    backdrop-filter: none;
  }
}

@media (prefers-contrast: more) {
  .floating-toolbar {
    background: var(--surface-solid, #ffffff);
    backdrop-filter: none;
    border-top-color: currentColor;
  }
}
```

## Component and interaction micro-polish

- **Instant press feedback.** Respond on `:active` or `pointerdown`, never only on `click` release. Scale pressable controls to `0.97` (range `0.95` to `0.98`) in `100-160ms` with a strong `ease-out` curve (`cubic-bezier(0.23, 1, 0.32, 1)`). Standard tap buttons use that same snappy timing on press and release; reserve asymmetric slow/fast timing for deliberate press-and-hold actions below. `scale()` scales text and icons proportionally, making presses feel physical.
- **Never animate from `scale(0)`.** Nothing physical appears from zero size. Start entering popovers, menus, and dialogs at `scale(0.9)` to `scale(0.97)` paired with `opacity: 0`.
- **Origin-aware popovers, centered modals.** Set `transform-origin` to the trigger's anchor (for example `var(--transform-origin)` in Base UI or Radix) so popovers and dropdowns grow out of the control that opened them. Keep `transform-origin: center` on viewport-centered modals.
- **Tooltip hover chaining.** Delay the initial tooltip so casual pointer travel does not trigger noise. Once one tooltip is open, open adjacent tooltips immediately with `transition-duration: 0ms` (for example via a `[data-instant]` attribute) so scanning a toolbar feels instant.
- **Blur-masked crossfades.** When a state crossfade still shows two overlapping states despite tuned easing, add a subtle `filter: blur(2px)` (always under `20px`) during the transition to blend them into one continuous transformation.
- **CSS entry with `@starting-style`.** Use `@starting-style` to animate mount states cleanly in CSS without a first-frame flash; fall back to a `data-mounted` attribute toggled in an effect only where browser support requires it.
- **Interruptible transitions over keyframes.** For rapidly triggered dynamic UI (toasts, toggles, expanding rows), use CSS transitions (or springs for gesture-driven UI) so mid-flight interruptions retarget smoothly instead of restarting from zero.
- **`clip-path: inset(...)` patterns.** Animate `clip-path: inset(top right bottom left)` for crisp rectangular reveals without extra wrapper layouts:
  - **Hold-to-delete overlays:** clip from `inset(0 100% 0 0)` to `inset(0 0 0 0)`.
  - **Seamless active-tab color switches:** overlay a decorative, non-interactive copy styled for the active state (`aria-hidden="true"`, `inert`, `pointer-events: none`, plain text spans with no duplicate IDs or `<button>`s) and clip it to the active tab bounds so background and text color transition in exact lockstep while only the real tab list owns focus and interaction.
  - **Scroll image reveals:** animate from `inset(0 0 100% 0)` to `inset(0 0 0 0)` on intersection (`once: true`).
  - **Comparison sliders:** overlay two images and drive the top image's right inset from drag position.
- **Asymmetric hold and release timing.** For deliberate press-and-hold actions (hold-to-delete, hold-to-confirm), be slow and deliberate while the user is deciding (`2s linear` on `:active`), then snap back fast on cancel or release (`200ms ease-out`). Standard single-tap buttons stay symmetric and fast (`100-160ms`).
- **Invisible edge cases in stacked UI.** Pause auto-dismiss toast timers when the page tab is hidden (`visibilitychange`). Bridge vertical gaps between stacked toasts with pseudo-elements so hovering across the stack never drops hover state.
- **Multimodal feedback (visual, audio, haptics).** Follow three rules whenever combining senses:
  1. **Causality:** trigger feedback on the exact causal action and match its weight to the physical event.
  2. **Harmony:** fire visual, audio, and haptic cues on the same frame so latency never splits them apart.
  3. **Utility:** reserve sound and haptics for meaningful commits, snaps, or errors; overuse trains users to ignore all feedback.

```css
.button {
  transition: transform 150ms cubic-bezier(0.23, 1, 0.32, 1);
}
.button:active {
  transform: scale(0.97);
}

.popover {
  transform-origin: var(--transform-origin);
  opacity: 1;
  transform: scale(1);
  transition: opacity 150ms cubic-bezier(0.23, 1, 0.32, 1),
              transform 150ms cubic-bezier(0.23, 1, 0.32, 1);

  @starting-style {
    opacity: 0;
    transform: scale(0.95);
  }
}

.tooltip[data-instant] {
  transition-duration: 0ms;
}

.hold-fill {
  clip-path: inset(0 100% 0 0);
  transition: clip-path 200ms cubic-bezier(0.23, 1, 0.32, 1);
}
.hold-button:active .hold-fill {
  clip-path: inset(0 0 0 0);
  transition: clip-path 2s linear;
}
```
