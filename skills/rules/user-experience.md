# User experience

`ux:user-facing`. Apply to anything a person uses (web, mobile, desktop, terminal, game): screens, commands, output, copy, interaction, and locale strings, even when `docs/design.md` is silent. Non-UI work adds no UX ceremony. Align contradicting UI with `docs/design.md`.

With the `ui` addon, open on demand: `rules/ui-craft.md`, `rules/mobile-web.md`, `rules/animation-performance.md`.

## Action and continuation

`ux:action-and-continuation`. Name the user's goal, what is already known at entry, the primary action, its result, and the next step.
- Keep actions with distinct user purposes; combine duplicates, defer until useful, remove dead controls. Status alone is not a button.
- Carry known context (company, selection, filters, draft) into the next step and prefill known values; never guess consequential inputs.
- Handle loading, empty, error, cancel, and retry: failed writes preserve edits and offer recovery; cancel returns to prior context; success tells the truth and prepares continuation.
- Reuse `docs/design.md`, existing tokens, components, and nearby patterns before inventing variants; infer ordinary details and ask only about consequential choices.

## Source of truth

`ux:source-of-truth`. **`docs/design.md`** at workspace root is a short `## Do` / `## Don't` list for this product's UI/UX only (no screen catalog or architecture dump).

## Initialization

`ux:initialization`. If `docs/design.md` is missing during UI implementation, offer to create it from existing routes and UI tokens in code (no browser/screenshots needed); write only if the user says yes. Never overwrite an existing file with a blank template.

`ux:blend-edits`. Treat user edits to `docs/design.md` as truth. When fixing a UX complaint or preference change, update `docs/design.md` and the UI together (read-only skills propose the bullet).

## Experience and first glance

- **Least effort / Do it for them:** minimize clicks/typing; prefill obvious values (`@acme.com` for signed-in work domain); confirm irreversible actions and charges.
- **Honest state / Respect time:** UI matches reality (idle, dirty, pending, success, error, disabled, empty, no-permission). Never show "Saved" before persistence or a full-page spinner for a fast save.
- **First glance:** show what every user needs first; put secondary actions in an overflow menu/popover and advanced settings in an accordion on the same screen. Never delete expert controls.
- **Don't tell the obvious:** omit default subtitles under headings, "none yet" boilerplate when Create is visible, and text repeating labels. Keep errors, permission walls, zero-hit search messages, costs, and irreversible warnings.
- **Identity & craft:** derive look from `docs/design.md`, then repo tokens/CSS, then user instructions (ask if none exist). Match existing look; avoid AI-default templates on new identities.

## Default looks

Unless `docs/design.md` or the request calls for them, avoid the house styles models fall back on: cream or off-white page backgrounds, italic accent words in headlines, "01/02/03" section labels, monospace labels, and pill-shaped buttons. Name patterns like this when briefing design work.

## UI copy

Marketing sells with one claim and CTA; docs explain neutrally; app chrome uses short action verbs ("Save changes", "Invite teammate"); errors state what happened and what to do. Keep one verb across the flow ("Publish" -> "Published"). Every input has a visible label; put details in `?` tooltips/popovers.

## Spoken locale

`ux:spoken-locale`. Translate the job, not source words. Reuse the repo's locale term or natural native product copy; rewrite literal machine output (French "Retirer l'arrière-plan" or "Détourage", not "Suppresseur de fond"). Keep one term across button, title, empty state, and success with similar widths across locales.

## Quality floor

`ux:quality-floor`. Fix now on every touched slice. Terminal UIs: clear `--help` and errors, meaningful exit codes, output readable without color. Graphical UIs:
- Contrast >= 4.5:1 body (>= 3:1 large text); visible keyboard focus ring; touch targets >= 44x44px.
- Visible labels (no placeholder-only inputs; accessible names on icon-only controls); primary actions never hover-only.
- Respect `prefers-reduced-motion`; catch errors inside the app; use SVG icons, not emoji, for controls.

## React and UI

`ux:react-and-ui`. Web: mobile-first, then widen. Keep components thin (delegate complex state/logic to hooks or services behind the entry). Landing first viewport: brand, one headline, one line, CTA, one dominant image.
