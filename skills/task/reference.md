# Task reference

## Inline plan contract

One per slice in chat after Locked in (omit UX for backend-only slices):

```markdown
# Plan: <title>
**Slice:** <ID> · **Status:** proposed | ready | implementing | done · **Blocked by:** <none | IDs>
**Outcome:** <one verifiable result> · **Lane:** <allowed paths; exclusions>
**Approach:** <concrete shape>
**Structure:** Service/API, owning folder, primitives, scalability (`code-structure.md`)
**UX (if UI):** entry/context, actions by state, carried inputs, recovery; `docs/design.md` present | missing
**Rules:** Rule 1 (<enforce>, <check>)
**Done when:** - [ ] … · **Out of scope:** …
```

## Slice split

A slice has one clear **what** (one seam/function), 1-3 binary checks, and fits comfortably in ~30% context. Prefer thin vertical slices; for wide refactors, expand, migrate in batches, then contract. Announce in chat (blockers first):

```markdown
# Split: <parent title>
### 1: <imperative title>
- **Outcome:** … · **Lane/folder:** … · **Rules:** … · **Done when:** … · **Blocked by:** none
**Frontier:** 1
```

## Completion summary

Report as a [final report](../rules/writing-style.md#final-report):

```markdown
✅ **Done: <short title>**
**State:** <what works, what was checked, where the change lives>
**Next:** <one step and owner>

## What changed
- …
## Evidence
- `/verification`: <verified | failed | inconclusive; repeatable artifact path & rerun command>
- `/review`: …
## Decisions and rules / Fix backlog / Tests worth keeping
- …
```

## Ship offer

When this chat owns shipping without prior authorization, state in **Next**: "Uncommitted. Reply `ship` for a branch, commit, and draft PR." On `ship`, run [shipping.md](../rules/shipping.md#process) (or push to default branch in [solo repos](../rules/shipping.md#solo-repos)).

## Lifecycle

1. **Context & grill:** run [ready-ticket preflight](../rules/execution.md#ready-ticket-preflight), reuse settled locks/IDs, call `/grill-me` only for unresolved consequential choices (Questions-only, then separate Locked in).
2. **Split & plan:** announce [slice split](#slice-split) in Locked in (no yes/no ask), then issue [inline plan contracts](#inline-plan-contract).
3. **Implement:** build frontier slices in dependency order. Stay in lane, create owning folders first, do required behavior-preserving moves before feature code, check [responsibility boundaries](../rules/code-structure.md#responsibility-boundaries), reuse services/primitives, check existing terminals first, and update slice status. Mark `blocked` if a new shared API or decision is needed.
4. **Gate:** select scope under [verification scope](../rules/execution.md#verification-scope). For substantial/high-risk work, launch independent `/verification` ([scope](../verification/doctrine.md#scope-to-the-change)) and `/review` ([fresh combined-review context](../review/contract.md#fresh-combined-review-context)) together. Read actual evidence, triage findings into the Fix backlog (`fix now` / `follow-up` / `waived`), and remediate once under [remediation](../rules/execution.md#remediation).

### Fix mode (review remediation only)

Follow [remediation](../rules/execution.md#remediation).
