---
name: verification
description: Use when the user asks to verify or prove a change works, to write or add tests, to run all repository tests, to prove the running app, a migration, an endpoint, or a job, or to audit the verification recipe and feature map, or a build reaches its verification gate.
category: Code
---

# Verification

Proves changes via headless E2E (programmatic interface, [digital twins](../rules/testing.md#digital-twins), [repeatable artifact](doctrine.md#evidence)) and owns writing accepted tests ([testing.md](../rules/testing.md)).

Proof standards, recipe/feature map, maintenance pass, two-edit bar, and test-first rules are adapted from pstack's [create-verification-skill](https://github.com/backnotprop/pstack/blob/940b566aa2e4443507342e225640a2c7bc4f0377/skills/create-verification-skill/SKILL.md), [maintain-verification-skill](https://github.com/backnotprop/pstack/blob/940b566aa2e4443507342e225640a2c7bc4f0377/skills/maintain-verification-skill/SKILL.md), [principle-prove-it-works](https://github.com/backnotprop/pstack/blob/940b566aa2e4443507342e225640a2c7bc4f0377/skills/principle-prove-it-works/SKILL.md), [principle-test-behavior-not-implementation](https://github.com/backnotprop/pstack/blob/940b566aa2e4443507342e225640a2c7bc4f0377/skills/principle-test-behavior-not-implementation/SKILL.md), and [tdd](https://github.com/backnotprop/pstack/blob/940b566aa2e4443507342e225640a2c7bc4f0377/skills/tdd/SKILL.md) (MIT). The no-fallback rule and saved recipe follow Claude Code's [`/verify`](https://code.claude.com/docs/en/skills).

## Read when

- Every run: [doctrine.md](doctrine.md).
- Picking checks: [ways to verify](reference.md#ways-to-verify). Finding and running suites: [repository test suites](reference.md#repository-test-suites). Writing or updating the app recipe: [recipe template](reference.md#recipe-template).
- UI checks: [user-experience.md](../rules/user-experience.md) and `docs/design.md` (`ux:source-of-truth`, `ux:quality-floor`).

## Pick the target

- **Started by an execution skill**: use the parent's pinned revision/diff, Done when, rules that must stay true, slices, and test decisions. Follow that skill's review/verification ordering; on an explicit pre-code TDD start before production edits, write and run the failing behavior test first, then re-verify after the fix ([test-first exception](../rules/testing.md#test-first-exception)).
- **Started by the user**: verify the current work, a branch, or a PR checkout. Take Done when from the user, then the ticket or PR, then the diff. If none exists, ask once. For a post-code test request, verify behavior via headless E2E first, then code accepted E2E tests (never post-hoc unit tests); for an explicit pre-code TDD request, write and run the failing behavior test before production edits ([test-first exception](../rules/testing.md#test-first-exception)).

## Process

1. **Checks.** Identify changed behavior, dependencies, Done when, and risk. Select the relevant [repository test suites](reference.md#repository-test-suites), lint/type/consuming checks, and [ways to verify](reference.md#ways-to-verify). Record a compact scope and reason, valid reused evidence, and meaningful exclusions. For full verification, inventory every configured suite.
2. **Recipe.** Read `docs/verification.md` if it exists. Otherwise infer launch and test commands from running terminals, manifests, CI, and the README.
3. **Launch or reuse.** When selected checks need a running process, reuse a running dev server, `convex dev`, or worker only when its effective config matches the check (including digital-twin base-URL routing when external services are mocked; never reuse an instance wired to live/sandbox providers for twin-backed checks). For web startup or debugging, apply [development-server logs](../rules/dev-server-logs.md) before launch. Start only what those checks need, on a local or disposable isolated target ([safe targets](doctrine.md#safe-targets)); if twin isolation is impossible, report affected checks `inconclusive`.
4. **Doctor.** Before a live drive and after any surprise, check its prerequisites read-only: process and required digital twins up, right build, owned ports, effective twin routing on the driven app instance, and seed sign-in when applicable.
5. **Suites.** Run selected checks with scoped commands, or full commands for broad or full verification ([repository test suites](reference.md#repository-test-suites)). An existing E2E suite satisfying [proof standards](doctrine.md#proof-standards) counts as the live drive for the claims it covers and must emit or retain a [repeatable artifact](doctrine.md#evidence). Use [isolated runners](doctrine.md#isolated-runners) only for independent expensive checks. Broaden for newly discovered impact or failures.
6. **Drive.** For changed claims not already proved by a real-path E2E suite in step 5, prefer headless programmatic E2E (API, RPC, CLI, control command, job or webhook) with [digital twins](../rules/testing.md#digital-twins); drive the browser UI only for UI-specific claims or flows with no programmatic surface. End every E2E run with a [repeatable artifact](doctrine.md#evidence).
   - If an execution skill started this run as an independent subagent, drive here. This subagent did not write the code.
   - For substantial or high-risk changes authored here, hand the drive to a fresh subagent with the selected checks and recipe when available. Focused low-risk checks can run here. Ask for evidence per check, not a summary; preserve an explicitly requested independent workflow.
   - When the user will test it themselves, hand them a runbook (steps, URLs, expected result), not a credentials request.
7. **Judge.** Reconcile every suite and live check against the inventory and pinned target, then mark each verified, failed, or inconclusive ([outcomes](doctrine.md#outcomes)). Read delegated evidence yourself.
8. **Code what is worth keeping.** Never write or propose post-hoc unit tests. Add each uncovered rule worth guarding to the [proposal](../rules/testing.md#proposal) as headless E2E (or UI E2E for UI-specific claims or flows with no programmatic surface). Write only accepted tests ([no unrequested tests](../rules/no-unrequested-tests.md)) under [testing.md](../rules/testing.md); otherwise propose and keep going.
9. **Cleanup.** Stop only what this run started and remove runtime residue. Confirm the repeatable artifact bundle (including replay inputs referenced by its rerun command) survives cleanup at its named outside-repo path.
10. **Recipe upkeep.** [Propose recipe edits](doctrine.md#recipe) and keep going. Write them when the user replies. When the user asks to audit the recipe or feature map itself, run the [maintenance pass](#maintenance-pass) instead of steps 1 to 9.
11. **Hand off** with the [handoff](reference.md#handoff).

When a change touches ordering, retries, concurrency, or a state machine and no test can reach the breaking case, say so in the handoff and name [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) and [`/statechart`](../statechart/SKILL.md) as the way to prove it. Both need their own user start; never generate a formal check from here unasked. When the repo already has a project-local formal verify skill covering the changed code, run it as one of the selected checks.

## Maintenance pass

Check `docs/verification.md` and its feature files against source and live behavior. Report **blocked** for incomplete coverage, with the exact blocker. After full coverage, report **clean** if no corrections are needed or **changed** if corrections are confirmed. For each correction, say whether it was applied or awaits consent. Edits are limited to recipe, feature files, and recipe-owned harness scripts.

1. **Check the index.** If no recipe exists, offer a normal run. Include legacy inline Features entries in coverage and propose moving them to feature files. Record broken or duplicate entries.
2. **Source wave.** One read-only scout per feature, launched together when delegation is available. Each explains how the feature works from source, flags likely drift with citations (including obsolete UI-click driving for flows that now have a programmatic interface, missing digital-twin routing, or missing repeatable artifact steps under [proof standards](doctrine.md#proof-standards)), and returns one concise live recipe. Scouts never drive the app and never edit.
3. **Reconcile.** Require a source summary per feature. Merge overlapping recipes into as few app states as practical. Spot-check cited drift; do not re-prove clean claims. Sweep recent churn for user-facing surfaces missing from the map, and require a concrete source path before calling one missing.
4. **Live pass.** Required even when source looks clean. The coordinator owns all driving, verifies effective twin routing before driving twin-backed flows, exercises every feature at least once against [proof standards](doctrine.md#proof-standards), saves a [repeatable artifact](doctrine.md#evidence), and holds the [live-pass invariants](reference.md#maintenance-pass-detail): doctor again after anything surprising, artifact bundle and replay inputs checked at their named place after every cleanup, nothing a drive started outlives the drive. A feature that cannot be reached is `inconclusive` under [outcomes](doctrine.md#outcomes), with the concrete prerequisite and the route attempted.
5. **Triage.** Propose corrections for doc drift (including legacy UI-first backend steps, missing twin routing, or missing artifact steps) and harness gaps; never report `clean` while obsolete drive steps remain. Try harness corrections in scratch and re-drive before counting them as proven. Apply persistent corrections only with recipe-write consent. Report product gaps without documenting them as expected behavior.
6. **Report.** Outcome, features covered, unreachable prerequisites, confirmed drift, and product gaps, in the [handoff](reference.md#handoff) shape. Keep run notes in a scratch location; never commit them.

## If a parent already owns the next step

Follow [nested capabilities](../rules/planning.md#nested-capabilities) and return the handoff. The parent puts failed checks in the Fix backlog next to the `/review` findings, owns remediation, and carries the test proposal and recipe edits into its final report.

## Anti-patterns

- Committing screenshots, traces, or scratch scripts
