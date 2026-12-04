---
name: gabriel-mode
description: Use when the user invokes /gabriel-mode or asks to run a precise ticket through worker subagents with main-agent review of each slice. An unclear ticket goes to write-ticket; an ordinary build goes to task.
category: Code
---

# Gabriel mode

Build one precise ticket through bounded worker slices with main-agent review of each slice. Workers never own the branch, ticket, or shipping; stop at a ready-for-PR assessment (no commit, push, PR, merge, deploy, or install).

## Read when

- Entry: ticket, [`/task`](../task/SKILL.md), [task doctrine](../task/doctrine.md), [task reference](../task/reference.md), [execution context](../rules/planning.md#execution-context).
- Delegation/gates: applicable project rules (pass paths to workers), [`/review`](../review/SKILL.md), [`/verification`](../verification/SKILL.md).

## Differences from default `/task`

- Workers implement bounded slices; main agent owns decomposition and acceptance.
- Gate order: worker self-review -> main slice judgment -> fresh combined review -> main whole judgment -> fresh verification.
- Stops at ready-for-PR assessment (no shipping permission).

## Process

1. **Establish:** run [ready-ticket preflight](../rules/execution.md#ready-ticket-preflight), read ticket as [read-only context](../task/doctrine.md#ticket-context), announce lock and track state in [execution context](../rules/planning.md#execution-context).
2. **Decompose & build:** use [slice split](../task/reference.md#slice-split) and [inline plan contract](../task/reference.md#inline-plan-contract). If explicit pre-code TDD is recorded, run `/verification` before slice 1 ([test-first exception](../rules/testing.md#test-first-exception)). Run the **Slice loop** in dependency order (parallelize only independent slices with disjoint write paths). Product workers write no tests.
3. **Combined review:** after all slices pass, launch a fresh `/review` subagent ([fresh combined review context](../review/contract.md#fresh-combined-review-context)) over all changes against the run baseline, then independently inspect the combined diff in the main context against Done when and rules. On gaps, loop back to bounded fixes and re-review.
4. **Verification:** only after combined review + main judgment pass, launch fresh `/verification` ([verification scope](../rules/execution.md#verification-scope)) to prove via headless E2E (programmatic interface, digital twins, repeatable artifact), write accepted tests ([testing.md](../rules/testing.md)), and propose other E2E tests (never post-hoc unit tests). Main agent verifies the evidence.
5. **Assess readiness:** report via [`/task` completion summary](../task/reference.md#completion-summary) (checked revision/diff, accepted tests, review/verification evidence, blockers, waivers). Declare ready for PR only if all gates pass with zero open blockers.

## Slice loop

1. Brief worker ([handoffs and evidence](../rules/execution.md#handoffs-and-evidence)) with slice contract, public entry, and rules.
2. Worker implements, then runs local `/review` on its own diff + callers and returns diff, [review output](../review/contract.md#review-output), checks, and blockers.
3. Main agent reads actual diff/evidence against rules and contract (never trusts worker verdict blindly) and either accepts or returns bounded fixes to the same worker ([remediation](../rules/execution.md#remediation)).
4. If verification finds a code defect, route fix to its owning worker, repeat slice loop, then combined review before re-verifying. If subagents are unavailable, report and ask before running serially.
