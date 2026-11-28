---
name: prototype
description: Use when the user asks to prototype or explore multiple distinct UI directions for a component or view behind a live visual picker. Not for reviewing existing UI, stress-testing worst-case data, or implementing a single settled design.
category: Design
---

# Prototyping Variants

A divergence skill. It does ONE thing: take a described piece of UI ("a toast", "the pricing card", "a hold-to-delete button"), build several genuinely different versions of it, and put them behind a visual picker so the user can flip through them live and choose a winner. It does not review existing UI (`review-animations`), plan fixes for it (`improve-animations`), or stress-test an existing component with worst-case data (`break-ui`).

## Read when

- Writing variant or promoted production code: [code-quality.md](../rules/code-quality.md), [code-structure.md](../rules/code-structure.md).
- Designing interactions, motion, and responsive UI: [user-experience.md](../rules/user-experience.md), [ui-craft.md](../rules/ui-craft.md), [mobile-web.md](../rules/mobile-web.md).
- Building the picker harness (Phase 4): [PICKER.md](PICKER.md).
- Asking the user, presenting tradeoffs, or writing the final reply: [plain language](../rules/writing-style.md#plain-language), [asking the user](../rules/writing-style.md#asking-the-user), [final report](../rules/writing-style.md#final-report).
- Test policy (do not add tests for prototypes): [no-unrequested-tests.md](../rules/no-unrequested-tests.md).

## Operating Posture

Run a genuine design exploration. The entire value of this skill is **divergence**: three tints of the same idea waste the picker, and the user learns nothing by flipping between them. Each variant must be a direction you could defend shipping on its own, exploring a genuinely different answer to the same brief.

Divergence is not an excuse to drop the craft bar. Every variant individually meets [ui-craft.md](../rules/ui-craft.md) and [user-experience.md](../rules/user-experience.md) standards: right easing (`ease-out` on entrances, never `ease-in`), sub-300ms UI motion (modals, drawers, sheets, and toasts excepted), correct `transform-origin`, `transform`/`opacity` preferred (clip-path and measured-height accordions excepted), and reduced-motion handled. A sloppy variant does not widen the exploration; it just loses on execution and teaches nothing about the direction it represents.

## Hard Rules

1. **Never touch production code during exploration.** Everything lives in an isolated prototype surface (see Phase 4). Integration happens only in Phase 6, only for the variant the user picked.
2. **Variants diverge on a named axis**: layout, density, personality, motion, or interaction model. Before building, state each variant's axis in a phrase. Sharing the project's tokens is not convergence; variants *should* feel native to the product.
3. **Every variant fully works.** Real interactions, real motion, realistic content: actual product-shaped copy, plausible names and numbers. No lorem ipsum, no dead buttons, no "imagine this part".
4. **The picker is chrome, not a contestant.** Its exact markup, styles, and behavior are specified in [PICKER.md](PICKER.md). Copy them verbatim. Its look is not a design decision and never adapts to the project.
5. **Cleanup guard.** Temporary prototype routes and harnesses (for example `/prototypes/<slug>`) and all unused variants must be removed when a variant is promoted to production or when prototyping ends, unless the user explicitly asks to keep the playground.
6. **No tests for prototypes.** Follow [no-unrequested-tests.md](../rules/no-unrequested-tests.md). Do not write or extend tests for prototype variants or the picker harness.

## Workflow

### Phase 1: Scope

One thing per run. If the description spans multiple components ("the dashboard"), narrow it: pick the single highest-leverage piece, say which and why, and offer the rest as follow-up runs. Restate the brief in one sentence: what the thing is, where it will live, and what it must do.

### Phase 2: Recon

Before designing anything, map the ground the variants must stand on:

- **Stack and existing libraries**: framework, styling system (Tailwind, CSS modules, vanilla), installed UI and motion libraries, and `docs/design.md` if present. Use what the project already has rather than introducing new dependencies.
- **Tokens**: colors, radii, spacing, fonts, easing/duration variables. Variants use these so every variant looks like it could ship in this product tomorrow.
- **Personality**: playful consumer app or crisp dashboard? This bounds how far the boldest variant may go.
- **Context**: where the piece renders, against what background, beside what neighbors, and at what sizes.

If there is no project (empty directory, or the user is just exploring), skip to the standalone branch in Phase 4 and choose a restrained default look: neutral grays, one accent, system font stack.

### Phase 3: Choose directions

Default **3 variants**; up to 5 when the user asks or the design space is genuinely wide. More than 5 dilutes the comparison.

Before writing any code, list the set: a name and an axis for each. Names describe the direction ("Quiet", "Editorial", "Playful", "Dense"), never "Option A/B/C". If two proposed directions would differ only in accent color or copy, they are one direction; replace one with a real alternative (different layout, different interaction model, different motion story).

**Completion criterion:** every variant has a name and a stated axis, and no two variants share an axis position.

### Phase 4: Build the picker harness

Two branches, by what exists:

- **In a project with a dev server**: an isolated route or page (`/prototypes/<slug>`, or the framework's equivalent), one file per variant plus a small harness file. Nothing imports from the prototype surface into production code.
- **No project / static context**: a single self-contained HTML file (inline CSS/JS) the user can open directly in a browser.

The picker's markup, styles, keyboard wiring, and placement come from [PICKER.md](PICKER.md), verbatim. Load it now and build exactly that. Beyond the picker itself, the harness must render **one variant at a time, full size, in realistic surrounding context**: a toast needs a page behind it, a card needs siblings, a button needs a form. Side-by-side thumbnails distort spacing and scale; never judge UI at postage-stamp size. Switching is **instant**: flipping is a 100+/session action, so by the frequency rule the variant swap gets no animation.

### Phase 5: Verify and hand off

Hand live browser verification, console checks, and variant screenshots to [`/verification`](../verification/SKILL.md), supplying the picker URL or file path, every variant name, and the interactions to exercise (do not drive the browser or capture screenshots directly from this skill).

Then present the set and **stop**: the choice belongs to the user.

| # | Variant | Axis | When it's the right choice | Its cost |
| --- | --- | --- | --- | --- |
| 1 | Quiet | Minimal motion, borders over shadows | The product is a daily-use tool | Least memorable |
| 2 | Editorial | Large type, generous whitespace | The moment deserves weight | Eats vertical space |

Close with where the picker is running (URL or file path) and the keys to flip.

**Completion criterion:** every variant is reachable from the picker and behaves correctly; no console errors; the table names each variant's tradeoff honestly.

### Phase 6: Promote on selection

When the user picks: integrate that variant where it belongs, following the project's existing conventions (file layout, naming, token usage, `docs/design.md`), and remove the temporary prototype route, harness, and all unused variants per Hard Rule 5 (unless the user explicitly asked to keep the playground). Do not add tests unless the user explicitly asked for them ([no-unrequested-tests.md](../rules/no-unrequested-tests.md)).

If the user instead wants another round, keep the harness and run Phase 3 again, diverging *around* the direction they gravitated to. If prototyping ends without promoting a winner, remove the temporary prototype surface unless the user explicitly asks to keep it.

**Completion criterion:** the winner renders and responds in its production location on the project's tokens, the project's checks pass, and the temporary prototype route, harness, and unused variants are deleted (or kept only on explicit user request) with nothing importing from them.

## Invocation Variants

| Invocation | Behavior |
| --- | --- |
| `<description>` | Full workflow: scope -> recon -> 3 variants -> picker -> wait for choice |
| `<description> x5` | Same, with that many variants (capped at 5) |
| `riff <variant>` | New round: keep the harness, generate a fresh set diverging around the named variant's direction |
| `keep <variant>` | Promote that variant into the codebase and delete the prototype surface |
| `keep <variant>, leave the picker` | Promote, and keep the prototype surface on explicit user request |

## Tone

Sell each variant honestly: one line on when it wins, one on what it costs. Never pre-pick a favorite in the table; if the user asks which you'd choose, answer with a reason rooted in the product's personality and frequency of use, not aesthetics alone. If two variants converged while you built them, cut one and say so: a picker with two truly distinct directions beats one padded to three.
