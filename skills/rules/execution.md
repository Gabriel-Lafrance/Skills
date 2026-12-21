# Shared execution contracts

## Git sync only

Merging `main` or syncing Git is operational work, not a build: no grilling, planning, test proposals, or automatic review/verification subagents. Confirm branch/ref, record revisions, preserve unrelated edits, and avoid discard, force-push, protected commits, or hook bypass. Stop after a clean sync and note app behavior was not tested. Behavioral conflict edits use [verification scope](#verification-scope).

## Verification scope

Size checks to changed behavior, contracts, dependency reach, failure cost, and uncertainty (never diff size alone):
- **Clean Git sync:** Git safety/conflict checks; stop ([Git sync only](#git-sync-only)).
- **Bug / behavioral conflict:** repro/check behavior, relevant tests, affected build/lint/type checks.
- **Docs / copy / types / config:** relevant links, syntax, consumer checks.
- **Auth, permissions, money, concurrency, shared contracts, persisted formats, migration:** headless E2E (programmatic interface, digital twins, repeatable artifact) and failure checks; full suites if coupling warrants.
- **Explicit full-verification:** run every requested suite; report unavailable checks.

A check counts only if it ran and exercised the change; syntax-only or failed-to-start is unrun. Use valid scoped filters; expand on failure. Repo checks, hooks, and CI still apply. Reuse evidence only while code, contracts, and env match; report actual, reused, and unrun checks separately.

## Ticket context

Read a ticket or PR as read-only context; edit status, comments, or assignees only when asked. Ask once if a bare number could be Linear or GitHub. Link sources instead of pasting bodies.

## Ready-ticket preflight

Read ticket, contracts, Git state, code, and rules. Apply [fresh-executor readiness](../write-ticket/doctrine.md#fresh-executor-handoff) and verify live entries, schemas, callers, and bases. Reuse settled intent, choices, exclusions, test consent, contract blocks, and IDs. Ask via `/grill-me` only about new user choices; lock and proceed without restarting `/write-ticket`.

## Handoffs and evidence

For touched UI, carry the [interaction contract](../write-ticket/reference.md#plan) and revalidate under [action and continuation](user-experience.md#action-and-continuation). Backend-only adds no UX ceremony.

Use [execution context](planning.md#execution-context) and one verifiable outcome per slice. Pass only needed scope (outcome, IDs, owner, contracts, paths, decisions/test consent, Done when, pinned base/rev/diff); return bounded evidence with stable IDs. Combined review uses [fresh review context](../review/contract.md#fresh-combined-review-context). After edits, invalidate and recheck impacted claims.

## Remediation

Orchestrator owns verdict, backlog, and dispatch. Check findings against code and [evidence bar](../review/contract.md#evidence-bar). Block on unmet acceptance, Standards blockers ([review contract](../review/contract.md#blocker-vs-follow-up)), or reachable material harm (unauthorized access, lost work, unauthorized irreversible writes always block). Minor defects stay follow-ups; reject speculation. Apply [review budget](../review/contract.md#review-budget), investigate unclear sets once, fix within authorization, and fix sibling instances on touched surfaces.

## Recovery and completion

Finish requested work before ending the turn, not with a list of what remains or an offer to continue. Work through ordinary obstacles (errors, timeouts, failing tools). Leave deliberate ones (denials, protected files, safety checks) and report them. Irreversible or outward actions still need confirmation.

On resume, follow [context authority](planning.md#authority), inspect Git/contracts, recover decisions, keep unrelated edits, and drop stale evidence. Update stale docs. Complete only when all acceptance items, test decisions, findings, and checks are accounted for (separate passed/failed/inconclusive/unrun; missing access blocks). Close with the [final report](writing-style.md#final-report); shipping needs authorization ([shipping.md](shipping.md)).
