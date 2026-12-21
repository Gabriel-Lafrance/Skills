# PR lifecycle

## Authority and ownership

Watching or reporting grants no permission to edit, rebase, push, post comments,
resolve threads, close, or merge a PR. Reuse explicit authorization already in
the conversation; ask only for a missing action. Completion leaves the PR
unmerged. A readiness report never grants merge permission.

One active parent/owner watches each repository and PR. Reviewers and fix
workers return evidence to that owner and never register competing watches.
On resume or handoff, reconcile the actual registration and owner before
creating another.

## Watch lifecycle

Before waiting, inspect the current PR, all existing findings and discussion,
and checks. Address existing actionable work within authorized scope first.
Without fix authority, report the findings as a blocker; do not park a watch
over work already requiring a decision. Reuse [remediation](execution.md#remediation)
and [review modes](../review/contract.md#modes) rather than starting a new build
for every wake.

Use the harness watch tool; in T3 Code, open [t3-code.md](t3-code.md#pr-watch). Add no second watcher or parallel polling loop. If no permitted watch exists, report a bounded current snapshot and the missing capability. Use a supported bounded fallback only when its tools and schedule are authorized. Never promise future monitoring from a finished turn.

On a wake, read current state again, reconcile registration status, and assess
the latest remote head. Re-register only if this owner is still continuing the
authorized watch. Do not assume a watch survives settlement, interruption,
handoff, or an error. Repeated unchanged wakes or read failures need a bounded
stop and an explicit blocker, not an endless loop.

Before asking a question, reporting ready or blocked, handing off, or ending
the run, remove this run's watch through the supported cleanup operation and
verify the result. On interruption or resume, reconcile leftover state first.
If removal fails or is uncertain, report cleanup as blocked with the PR,
registration, attempted action, reason and known state. A successor starts only after ownership
and any remaining registration are reconciled.

## Latest-head readiness

Pin and report the latest remote head and base. Inspect required checks and
statuses on that exact head, unresolved review findings/threads, review and
draft state, conflicts, branch-behind/update requirements, and applicable
acceptance/verification evidence. A conflict-free flag does not prove the
branch is current. Optional/advisory bots are evidence to judge, not authority
to override repository requirements or material findings.

Recheck head before the final readiness report. If it moved, recheck under [handoffs and evidence](execution.md#handoffs-and-evidence) and reassess the new head. Unknown mergeability, pending/missing required checks, missing permissions, unresolved material findings or stale acceptance are pending/blocked, never ready. Report current conditions, remaining blockers, watch cleanup, and that the PR remains unmerged. This read-only report does not mark a draft ready for review or merge it.
