---
name: verification
description: Use when the user asks to verify or prove a change works, to write or add tests, to run all repository tests, to prove the running app, a migration, an endpoint, or a job, or to audit the verification recipe and feature map.
category: Code
---

# Verification

Proves changes via headless E2E (programmatic interface, [digital twins](../rules/testing.md#digital-twins), [repeatable artifact](doctrine.md#evidence)) and writes accepted tests ([testing.md](../rules/testing.md)).

## Read when

- Every run: [doctrine.md](doctrine.md).
- Picking checks/suites or updating `docs/verification.md`: [ways to verify](reference.md#ways-to-verify), [repository test suites](reference.md#repository-test-suites), [recipe template](reference.md#recipe-template).
- UI checks: [user-experience.md](../rules/user-experience.md) and `docs/design.md`.

## Pick the target

- **Started by a parent:** use parent's pinned revision/diff, Done when, rules, slices, and test decisions. On explicit pre-code TDD, write and run the failing behavior test before production edits, then re-verify after ([test-first exception](../rules/testing.md#test-first-exception)).
- **Started by the user:** verify current work, branch, or PR checkout (Done when from user -> ticket/PR -> diff; ask once if none). Post-code test requests prove via headless E2E first and never write post-hoc unit tests.

## Process

1. **Checks:** select relevant [repository test suites](reference.md#repository-test-suites), lint/type checks, and [ways to verify](reference.md#ways-to-verify) by behavior, dependencies, and risk; record scope, reused evidence, and exclusions.
2. **Recipe:** read `docs/verification.md` if present; else infer from terminals, manifests, CI, and README.
3. **Launch/reuse:** reuse a running process or build only when its config matches (including digital-twin base-URL routing; never reuse live/sandbox-wired instances for twin checks). Capture logs under [tooling](../rules/tooling.md#verify-terminals-first); use [safe targets](doctrine.md#safe-targets).
4. **Doctor:** read-only check before live drives and after any surprise: processes/twins up, right build, owned ports, effective twin routing, seed auth.
5. **Suites:** run selected scoped/full suites ([repository test suites](reference.md#repository-test-suites)). Use [isolated runners](doctrine.md#isolated-runners) only for independent expensive checks.
6. **Drive:** for uncovered claims, run headless programmatic E2E (API, CLI, library surface, protocol, job, binary, headless simulation) with [digital twins](../rules/testing.md#digital-twins); drive a UI (browser, simulator, device, window) only for UI-specific claims or flows with no programmatic surface. Save a [repeatable artifact](doctrine.md#evidence). For substantial/high-risk changes authored in this chat, delegate the drive to a fresh subagent when available.
7. **Judge:** mark each check `verified`, `failed`, or `inconclusive` ([outcomes](doctrine.md#outcomes)).
8. **Tests:** never write/propose post-hoc unit tests. Add uncovered rules to the [proposal](../rules/testing.md#proposal) as headless E2E; write only [accepted tests](../rules/no-unrequested-tests.md).
9. **Cleanup:** stop only processes this run started and verify the repeatable artifact bundle survives cleanup outside the repo.
10. **Recipe & handoff:** [propose recipe edits](doctrine.md#recipe) without waiting (for a recipe audit, run [maintenance pass](#maintenance-pass) instead of steps 1-9), note if concurrency/state-machine gaps need `/formal-verification` or `/statechart`, and return the [handoff](reference.md#handoff).

## Maintenance pass

Audit `docs/verification.md` and `docs/verification/features/` against source and live behavior (`blocked`, `clean`, or `changed`):
1. **Index:** check broken/duplicate entries and legacy inline features.
2. **Source wave:** read-only scout per feature citing drift (obsolete UI-click backend steps, missing twin routing, missing artifact steps) and returning a concise live recipe.
3. **Reconcile:** merge recipes, spot-check drift, sweep recent churn for unmapped surfaces.
4. **Live pass:** coordinator verifies twin routing, drives every feature against [proof standards](doctrine.md#proof-standards), saves [repeatable artifacts](doctrine.md#evidence), and holds [live-pass invariants](reference.md#maintenance-pass-detail). Unreachable features stay `inconclusive`.
5. **Triage & report:** test harness fixes in scratch, apply persistent recipe edits only with consent, report product gaps as regressions in the [handoff](reference.md#handoff).

## If a parent already owns the next step

Follow [nested capabilities](../rules/planning.md#nested-capabilities) and return the handoff. Parent owns Fix backlog, remediation, and carrying proposals into the final report.
