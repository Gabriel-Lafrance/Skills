# Shipping templates

## Questions and announcements

Type and ticket (omit settled items):
```markdown
## Questions
Reply like: 1a 2a

1. Change type?
   - a) Feature / b) Tweak / c) Bug / d) Refactor / e) Chore (mark matching one ← recommended)
2. Ticket?
   - a) <detected IN-#### / #N> ← recommended
   - b) Other: paste Linear ID, GitHub issue, or URL
   - c) no-ticket (you said there is none)
```

Branch announcement (Locked in message):
```markdown
## Locked in (tell me if this is wrong)
**Type:** <Type> · **Ticket:** <ID> · **Branch:** `<branch>` · **Base:** `<base>` · **Push:** yes
```

Draft/publish questions:
- `1. Draft a PR and publish it?` (`a) yes: show draft first, then publish ← recommended`, `b) no: stop after branch and push`, `c) draft only: show in chat, do not create`)
- `1. Publish this PR as shown?` (`a) yes ← recommended`, `b) no: say what to edit`)

## PR title and body

Title: `[IN-1234] Short imperative summary` or `[#42] Short imperative summary`. Open the body with the concrete problem and resulting behavior in 1-2 sentences before implementation details. Keep actual QA evidence separate from unrun checks.

### Change diagram

Include a high-level Mermaid diagram of real modules/actors/flow from the diff (omit only for typo-only diffs and note why):
- **New** (feature, additive tweak/chore): one diagram under `## Change diagram`.
- **Rework** (refactor, structural move, flow-changing bug): `### Before` and `### After` using the same node IDs.

### Blast radius and merge danger

End every new or updated PR description with `## Blast radius and merge danger` (assessed on the actual delta against the PR base):
- **Blast radius:** affected surfaces, callers/users, dependencies, and data/security/rollout consequences.
- **Door:** `two-way` | `one-way` | `mixed` | `unknown`, with actual rollback path and limits.
- **Evidence and remaining checks:** what actually ran, limits, residual unknowns, and required human/rollout checks.
- **Merge danger:** concise grounded judgment with conditions (never unsupported "safe" boilerplate; never grants merge permission).

### Body template

````markdown
<Concrete problem and resulting behavior.>

## Type
<Feature | Tweak | Bug | Refactor | Chore>

## Ticket
<Linear URL or `IN-1234` · GitHub `#N`>

## What changed
- <Feature: … | Tweak: Adjusted: … | Bug: Fixed + Root cause | Refactor: Moved/reshaped + What must not change | Chore: Maintained: …>

## Change diagram
```mermaid
flowchart LR
  A[Entrypoint] --> B[Changed path]
```

## How to QA
1. <Repro / setup steps>
2. <Concrete verification steps with paths/commands/outcomes>
- [ ] <Expected outcome; for Bug add no-repro + no-regression; for Refactor add behavior holds + no new behavior>

## Notes
- <Verification handoff, stack links, or omit if none>

## Blast radius and merge danger
- **Blast radius:** …
- **Door:** …
- **Evidence and remaining checks:** …
- **Merge danger:** …
````
