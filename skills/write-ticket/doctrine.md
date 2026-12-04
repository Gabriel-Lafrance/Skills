# Write Ticket doctrine

Develop an implementation-ready ticket in one conversation so a fresh executor can implement it without the old chat. Never implement, branch, or open PRs. Execution context: [planning.md](../rules/planning.md#execution-context); body templates: [reference.md](reference.md).

## Grill

This skill is the parent; invoke `/grill-me` with researched facts and unresolved consequential choices ([what to discover](../grill-me/doctrine.md#what-to-discover)). Ask nothing if evidence settles everything. For a Feature, settle areas of modularity and seams ([strong-foundation.md](../rules/strong-foundation.md#scale-to-the-work)) plus hard implementation and test decisions (none, headless E2E with digital twins and repeatable artifact, UI E2E for UI/no-API flows, or explicit pre-code TDD; never post-hoc unit tests). Derive child count, lanes, and PR bases from the locked design.

## Public boundary investigation

Use for meaningful feature/boundary changes or architecture friction (skip for copy edits or unchanged contracts). Trace callers and tests for leaked coordination, repeated policy, pass-throughs, or tests hitting internals; check [responsibility boundaries](../rules/code-structure.md#responsibility-boundaries). Propose keeping the shape, a small prefactor, or a new owner/public entry (inputs, outcomes, errors, invariants, hidden work, before/after caller) tied to its headless E2E verification seam (real DB/auth/queues vs [digital twins](../rules/testing.md#digital-twins)). If a material boundary stays uncertain, compare genuinely different interfaces via read-only scouts; put the result in Structure/Foundation/Work items.

## Implementation items

List numbered meaningful outcomes in `Work items`, prerequisites before consumers (mark dependencies by item number + contract, or `independent`). Each item has four local parts:
- **Do:** specific change and resulting behavior.
- **Why:** local reason and chosen approach (reuse settled decisions; do not repeat the broad goal).
- **How:** affected paths/public entries, input/state-to-result behavior, edge cases, constraints (leave ordinary coding choices to the executor).
- **Verify:** planned observable check and pass criteria; reference `Tests` for permission (Verify authorizes no tests).

Put exact agreed signatures, types, payloads, and values in fenced code beside their owning item (one canonical copy; consumers reference it). Shared design/decisions live once in [Plan sections](reference.md#plan).

## Fresh-executor handoff

Before finalizing, verify an executor can implement from the body and pointers alone without guessing materially different behavior, data meaning, contracts, or cutover. For touched UI flows, check [action and continuation](../rules/user-experience.md#action-and-continuation).

For nontrivial completed drafts, launch a read-only checker in **fresh context** (no conversation history, only parent/child bodies, pointers, rules, repo access) to walk items, flag ambiguities allowing two different implementations, and simulate callers on material public boundaries. Parent owns verdict and repairs (at most 2 repair/recheck rounds; if blockers remain, report and stop; if fresh context is unavailable, disclose it). Explicit delegation must name choice, constraints, owner, and reason.

## PR-sized subissues

Split into a parent Plan + child Plans only when multiple reviewable PRs help, after design is settled:
- One child = one reviewable outcome, file lane, 1-3 binary Done-when checks, builds/passes on its base without later children (use expand/migrate/contract for migrations).
- Parent holds shared decisions, overall outcome, child-to-Done-when map, and copyable whole-stack request; each child is self-contained with predecessor contracts, scope, exclusions, and checks.
- Default dependent work to a linear stack (first targets integration branch, next targets predecessor branch); independent work targets integration branch.

### Stack contract check

Check for dependency cycles, consumers before providers, PR bases missing prerequisites, unsafe intermediate states, overlapping ownership, and unmapped parent Done-when items (fold into fresh-executor check for small linear stacks; separate fresh checker for branching/joining graphs or shared migrations).

## Final-version description

Assign one work kind (`Feature`, `Tweak`, `Bug`, `Refactor`, `Chore`; urgent defect = `Bug`). Every create or refine writes the clean current state only: delete canceled ideas, strikethroughs, and "was X / now Y" history. Keep `Rejected` only for live alternatives preventing real mistakes. On a material refine that would lose prior text, post the old body once as a comment before replacing; never append. Use only real tracker IDs and labels; keep drafts in chat if tracker access is unavailable.
