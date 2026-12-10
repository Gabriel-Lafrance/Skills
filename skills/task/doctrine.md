# Task doctrine

## Job

Autonomous build loop toward one verifiable completion condition in Agent mode.

## Owns / Does not own

- Owns: building every slice sequentially and judging gate handoffs.
- Does not own: code standards (`quality:*`, `structure:*`), UX rules ([user-experience.md](../rules/user-experience.md)), or verification method (`/verification`).

## Bars

- **Rules that must stay true:** lock behavioral rules before plans as numbered IDs (Rule 1, Rule 2) with enforcement and observable verification.
- **Quality bar:** substantial/high-risk work runs independent `/verification` ([scope](../verification/doctrine.md#scope-to-the-change)) and `/review` (Standards + Spec) gates.
- **Checklist before done:** ticket read (if any), grill/lock, `code-quality.md` & `code-structure.md` per slice, `user-experience.md` (if UI), slice split & plan contracts, `/verification`, `/review`.
- **Hard reject:** vague wishes with no binary done state; separate unrelated outcomes into separate `/task` contexts. Honor explicit skip-grill requests while reporting material blockers.

### Ticket context

Read a ticket/PR as read-only context; never edit status, comments, or assignees unless asked. Ask once if a bare number is ambiguous between Linear and GitHub. Link sources instead of pasting bodies; if tool/auth is missing, ask the user to connect or paste.

### Whole-stack ticket handoff

When asked to implement all children of a parent Plan:
1. Read parent, all children, dependencies, existing branches/PRs, and decisions; carry the stack table into slices and reuse completed work on resume.
2. Keep one branch/PR per child when shipping ([stacked pull requests](../rules/shipping.md#stacked-pull-requests)); cut each child branch from its prerequisite base before editing.
3. Run the normal build lifecycle, `/verification`, and `/review` per child against its own base; carry forward test decisions (a Plan's proposed tests do not authorize new tests). Fix failures before dependent children.
4. Run parent-level checks on a tree containing all children, report child ticket/branch/PR/base/evidence, and leave PRs open for review.

## Output

Complete when checklist and [recovery and completion](../rules/execution.md#recovery-and-completion) pass. Post [completion summary](reference.md#completion-summary) in chat; commit/PR/save artifacts only when asked.
