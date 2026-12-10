---
name: task
description: Default build skill. Use when the user asks to build, implement, add, or fix a feature or a bug, refactor, upgrade, speed something up, or resume a build. Writes no tests.
category: Code
---

# Task

Orchestrate one verifiable outcome end to end.

## Read when

- Web startup/preview debugging: [dev-server-logs.md](../rules/dev-server-logs.md).
- Before grilling: [doctrine.md](doctrine.md), [execution context](../rules/planning.md#execution-context).
- Step templates: [reference.md](reference.md).

## Process

1. Run [ready-ticket preflight](../rules/execution.md#ready-ticket-preflight) and set execution context in chat. Accept a parent's brief (parent keeps ticket/branch ownership). For all children of a parent ticket, use [whole-stack handoff](doctrine.md#whole-stack-ticket-handoff).
2. Run [lifecycle](reference.md#lifecycle):
   1. Reuse ready ticket lock; grill only unresolved consequential choices.
   2. Plan (inline [slice split](reference.md#slice-split) + [plan contract](reference.md#inline-plan-contract)).
   3. Implement. If pre-code TDD was explicitly requested/accepted, run `/verification` first for the failing test ([test-first exception](../rules/testing.md#test-first-exception)). Apply [code-quality.md](../rules/code-quality.md) and [code-structure.md](../rules/code-structure.md) per slice, plus [user-experience.md](../rules/user-experience.md) for UI.
   4. Gate under [verification scope](../rules/execution.md#verification-scope): focused checks/review for localized low-risk work; independent `/verification` and `/review` agents together for substantial/high-risk work.
   5. [Fix mode](reference.md#fix-mode-review-remediation-only) as needed.
3. Write no tests ([no unrequested tests](../rules/no-unrequested-tests.md)).
4. Report [completion summary](reference.md#completion-summary).

- **Parent owns shipping:** return summary and evidence to parent; do not offer to ship.
- **This chat owns shipping:** follow [shipping.md](../rules/shipping.md) if authorized; else end with [ship offer](reference.md#ship-offer).
