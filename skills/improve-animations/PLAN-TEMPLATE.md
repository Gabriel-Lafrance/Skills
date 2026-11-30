# Plan template

Every plan written by `improve-animations` follows this structure. The implementing agent starts in fresh context with no prior conversation, so the plan must contain every exact value, path, and excerpt. Never write "the audit above" or "the easing we discussed."

````markdown
# NNN: <Short imperative title>

- **Status**: TODO
- **Commit**: <output of `git rev-parse --short HEAD` when this plan was written>
- **Disposition**: Fix now | Follow-up | Optional nit
- **Category**: <audit category>
- **Estimated scope**: <n files, rough size>

## Problem

What is wrong, where, and why it matters to how the product feels. Cite every
location as `path/to/file.tsx:123` and include the current code verbatim:

```css
/* src/components/dropdown.css:14 (current) */
.dropdown { transition: all 400ms ease-in; }
```

## Target

The exact end state. Spell out every value: curves, durations, spring configs,
and media queries. Never write "use a nicer easing":

```css
/* target */
.dropdown {
  transition: transform 200ms var(--ease-out), opacity 200ms var(--ease-out);
  transform-origin: var(--transform-origin);
}
```

## Change diagram (non-trivial plans)

Include both `### Before` and `### After` Mermaid diagrams for any non-trivial plan (state/component flow, motion handoff, or multi-file change) per [planning.md](../rules/planning.md). Omit only for trivial single-property tweaks.

### Before
```mermaid
flowchart LR
  A[Trigger] --> B[Panel: scale from center, all 400ms ease-in]
```

### After
```mermaid
flowchart LR
  A[Trigger] --> B[Panel: scale from trigger, transform + opacity 200ms ease-out]
```

## Repo conventions and standards to follow

Apply [code-quality.md](../rules/code-quality.md#checklist) and [code-structure.md](../rules/code-structure.md#checklist), plus one exemplar from this codebase that the implementer should imitate (token names, file placement, prop patterns):

- Easing tokens live in `src/styles/tokens.css`; add new curves there, e.g. `--ease-out: cubic-bezier(0.23, 1, 0.32, 1);`
- <exemplar file:line that already does this correctly>

## Steps

1. <One concrete edit per step: file, what changes, resulting code.>
2. ...

## Boundaries

- Do NOT touch <files/components out of scope>.
- Do NOT change markup or structure: motion properties only (unless a step says otherwise).
- Do NOT add new dependencies.
- Do NOT add new tests unless the user explicitly accepted them.
- If a step does not match the code you find (drift since the commit stamp), STOP and report instead of improvising.

## Verification

- **Mechanical**: <exact commands (typecheck, lint, build, affected existing tests) with expected outcome>.
- **Feel check (via `/verification`)**: hand the live browser, 10% playback, and `prefers-reduced-motion` checks to `/verification` to confirm:
  - <observable check, e.g. "the dropdown scales from its trigger, not from center">
  - <e.g. "spamming the toggle never restarts the animation from zero">
  - In DevTools, set playback to 10% (Animations panel) and confirm <detail>.
  - Toggle `prefers-reduced-motion` (Rendering panel) and confirm movement is dropped while opacity feedback remains.
- **Review**: run a fresh `reviewer` check against `../review-animations/STANDARDS.md`.
- **Done when**: <machine- or eye-checkable completion criteria>.
````

## Notes for the plan author

- One plan per finding. If two findings share every file and the same fix pattern (for example, the same easing token swap across components), they may merge into one plan.
- Pull every value from [AUDIT.md](AUDIT.md) rather than approximating from memory.
- Present plans in chat by default; write numbered files to disk only when the user explicitly asks to persist them and approves the path.
- The feel check is not optional. Motion can be mechanically correct and still feel wrong; give the implementer and reviewer concrete things to watch for in slow motion.
