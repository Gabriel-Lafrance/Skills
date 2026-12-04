# Review contract

Review a shipped diff (local branch or open GitHub PR) for Standards and Spec compliance. Remediation dispatch belongs to the [active orchestrator](../rules/execution.md#remediation); PR mechanics live in [reference.md](reference.md).

### Fresh combined review context

Start combined-result review in fresh context with: pinned base, revision/working-diff boundary, ticket/spec and acceptance IDs, settled decisions, caller pointers, applicable standards, test consent, safety constraints, and factual check results. Do not forward the implementation conversation, worker self-review verdicts, or prewritten conclusions (named remediation findings remain valid for scoped re-review). Reviewer returns findings only (no write/commit/ship authority). If fresh context is unavailable, disclose it.

## Modes

| Mode | Scope | Work |
| --- | --- | --- |
| `initial` | Full shipped diff + spec | Standards pass + Spec pass |
| `remediation` | Named findings, fix diff, touched paths, direct callers | Verify named findings, regressions, and correctness |
| `full-rescan` | Full diff (user request or material scope expansion) | `initial` depth + adjudicate prior PR threads |

On PR follow-ups, partition `previousReviewedHead..currentHead`: `remediation` for addressed findings, `initial` depth for newly introduced hunks ([Pass B](reference.md#follow-up-passes)).

## Axes and standards

Review two independent axes with no findings cap (finding nothing is valid):
- **Standards:** [code-quality.md](../rules/code-quality.md) and [code-structure.md](../rules/code-structure.md) (hard standards; repo rules cannot weaken them), repo docs, correctness hunt, and for touched UI flows [user-experience.md](../rules/user-experience.md) + `docs/design.md`.
- **Spec:** user request, ticket, PR body, and accepted requirements (agreed interaction contract for UI).

### Interaction review

For touched user flows, trace entry context through each changed action to result and continuation ([action and continuation](../rules/user-experience.md#action-and-continuation)). Flag redundant effort, required re-entry, lost edits/state, unprepared continuation, or hierarchy/component reuse violations. Missing live evidence is a named gap, not an invented defect.

### Blocker vs follow-up

Cite violations as **plain (Classic)** with cite key in **Rule**:
- **Blockers (Fix now / Blocking):** unmet Spec/Done-when; `quality:fail-fast` (bad input past boundary or redundant inner re-check); `quality:safe-to-retry` (replay/resume duplicates side effects); `quality:trust-the-server` (UI-only guard or missing auth/ownership/tenant check); `quality:types-tell-the-truth` (`any`, `v.any`, contradictory bags, unsafe casts, non-exhaustive matches on public surfaces); `quality:honest-names` (stale filename/export/symbol after scope move); `quality:reuse-env` (new env var synonym); `structure:folders` / `structure:responsibility-boundaries` (new files dumped as mixed siblings or incoherent jobs); `quality:strong-foundation` (named area of modularity shipped hardcoded, or special case bolted onto an existing seam); `quality:keep-it-simple` (unrequested ceremony or one-caller pass-through wrappers); `quality:subtract-first` (new path added beside dead code); `quality:no-dead-code` / `quality:cyclomatic-cap` (> 6 paths) / `quality:throw-at-boundaries` (Result bags unless stack-required) / `quality:oop-depth-cap` (> 2) introduced in the diff; PR extras (body vs diff mismatch, unresolved Blocking historical thread, migration with no backfill path, breaking public API without caller updates).
- **Follow-ups:** minor recoverable defects, untouched pre-existing debt (`structure:prior-mistakes`), optional cleanup, unrequested obvious area-of-modularity notes.

Prefer direct guards at the state-owning boundary over extra coordination (queues/locks/retries require concrete evidence).

### Test claim review

Judge tests backing acceptance claims against [No tautological tests](../rules/testing.md#no-tautological-tests) (two-edit test), [authoring gate](../rules/testing.md#authoring-gate), [junk patterns](../rules/testing.md#junk-patterns), and [retention bar](../rules/testing.md#retention-bar). Flag any unit test written after implementation under [no unrequested tests](../rules/no-unrequested-tests.md). Judge mocks and [digital twins](../rules/testing.md#digital-twins) by what behavior they hide. Recommend the smallest owner-boundary fix without granting test-edit authority; missing [repeatable artifact](../rules/testing.md#repeatable-artifact) is an evidence gap.

Check dead code and complexity on changed surfaces per [static-checks.md](static-checks.md) and [verification scope](../rules/execution.md#verification-scope).

## Review budget

A review loop starts **only** when the user asks (default **3 rounds**, or the user's number). Each initial, remediation, or full-rescan pass is one round (parallel passes on one tree = one round; transport retries/errors do not count). After fixes, review only named findings, direct regressions, and new surface. Stop clean when blockers are resolved/waived and checks pass; follow-ups and nits buy no rounds.

### Scope fence

Bar is legacy parity + ticket acceptance criteria. Fix only findings in ticket scope; out-of-scope subsystem findings become follow-ups, not diff edits.

### Stop and rethink

Stop immediately and report if: diff > ~5,000 changed lines, an unplanned migration appears, the diff touches forbidden paths, or blocker counts do not fall across 3 consecutive rounds. Resume only on user decision.

### Round count

At budget exhaustion or impasse, report rounds used, unresolved IDs, evidence, and next decision. After default 3 rounds with unresolved blockers, ask the user ([Asking the user](../rules/writing-style.md#asking-the-user)) to stop or continue to round 5 (after 5, user names exact rounds). Nothing raises the cap automatically.

## Evidence bar

Runtime/hardening blockers require: (1) reachable trigger, (2) concrete evidence (diff, path walk, rule, signal), (3) material correctness/security/data/availability/acceptance impact, (4) smallest authoritative fix. Always reachable: missing auth/ownership/tenant check on public writes, UI-only guard, replay/double-submit duplication, `Date.now()`/randomness in queries, un-awaited DB writes, unbounded `.collect()`/`.filter` scans on growing tables, swallowed boundary errors, secrets in diff.

## Finding record

Stable ID: `axis-rule-location` (fold same root cause into one record; keep IDs across rounds):

```markdown
- **<id>** · **standards|spec|cross** · **blocker|follow-up|nit**
  - **Where:** `path` (symbol/line) · **Rule:** <Rule N | Done when | key>
  - **Trigger:** <steps & frequency> · **Evidence:** <hunk/path walk>
  - **Impact:** <one sentence> · **Fix:** <smallest authoritative direction>
```

## Review output

For focused low-risk work, report scope, findings, checks, and evidence limits concisely without empty tables. For substantial/high-risk or full reviews, output:
- `## Standards findings` (finding records)
- `## Principles & architecture sweep` (mark checked areas `clear | finding | none`: KISS, SoC, Fail Fast, Idempotency, Authority, Types, Honest names, Env reuse, Folders, Cheap reads, Prior mistakes)
- `## Correctness hunt` (`clear | finding | none`: identity, ownership/tenant, client-only guard, replay, race, un-awaited write, swallowed error, null/empty/off-by-one, stale caller, secrets)
- `## Spec matrix` (Done-when / rules / touched UI states / unchanged behavior: `met | gap | none`)
- `## PR extras` (GitHub PR only: Body vs diff, Historical thread, Migration/backfill, Breaking public API)

## Severity mapping

| Canonical | Local branch | GitHub PR |
| --- | --- | --- |
| `blocker` | Fix now | `Blocking` |
| `follow-up` | Follow-up | Chat-only default; `Nit` if useful |
| `nit` | Optional nit | `Nit` if useful |

## Test recommendation

After `initial` or `full-rescan`, recommend a headless E2E test ([testing.md](../rules/testing.md#when-a-test-is-worth-writing), never post-hoc unit tests) only for a complex observable boundary lacking one (auth, ownership, safe-to-retry). Consent: [no unrequested tests](../rules/no-unrequested-tests.md).

## Apply

Judge UI from diff, terminals, and `/verification` evidence (never drive browsers here). Local branch: stop if Fix now is empty; write no PR/tracker updates. GitHub PR: stateless (rediscover from PR + repo, never local temp artifacts), linked tickets read-only, reuse existing finding threads, post only after approval.
