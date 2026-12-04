# Testing

[`/verification`](../verification/SKILL.md) proves behavior and writes accepted tests. [`/test-audit`](../test-audit/SKILL.md) prunes and repairs existing tests against the same bar.

Behavior-testing and test-first rules are adapted from poteto's [pstack](https://github.com/backnotprop/pstack) (`principle-test-behavior-not-implementation`, `tdd`, MIT). Parts of the authoring gate, junk patterns, and retention bar are adapted from [openclaw test-audit](https://github.com/openclaw/openclaw/tree/main/.agents/skills/test-audit) (MIT).

## When a test is written

Only after the user [accepted it](no-unrequested-tests.md#accepted-means).

## When a test is worth writing

Proving it works is the bottleneck. **Never write unit tests after you write code:** they break on refactors and burn time fixing mocks instead of features.

Highly prefer **headless E2E tests** as the sole testing mechanism for complex features and real boundaries:

1. **Headless E2E (default):** drive the running product through a real programmatic interface (API, RPC, CLI, control command, queue, or webhook), not the UI, against the real runtime and database, with [digital twins](#digital-twins) for external services and a [repeatable artifact](#repeatable-artifact) at the end.
2. **UI E2E (UI behavior or no programmatic surface):** drive a browser only for UI-specific claims (layout, craft, keyboard/focus, client state, routing, error boundaries) or flows with no programmatic surface.

Skip post-hoc unit tests, thin wrappers, formatters, UI chrome, generated code, types-only files, coverage targets, and [tautological tests](#no-tautological-tests). If nothing qualifies, propose nothing.

### Digital twins

Replace external integrated services (Stripe, Slack, Gmail, third-party APIs) with working local mock servers (such as a FastAPI or HTTP server mirroring each service's API routes, status codes, errors, and callbacks), wired by swapping only the app's base URLs via config or env vars. Keep internal databases, auth, queues, and domain logic real; add no `if (isTest)` branches. What a twin receives is observable behavior; note unmodeled provider quirks as stand-in gaps.

### Repeatable artifact

Every E2E run (existing suite, scratch drive, or maintenance pass) writes a verifiable, repeatable artifact bundle outside the repo (harness artifact dir or OS temp dir; never committed unless requested) that survives cleanup and stays replayable:

- Exact rerun command, pinned revision (plus diff patch if uncommitted), env/base-URL overrides, and any non-repo driver, seed, or digital-twin definitions the command needs
- Captured inputs and observed responses/exit codes, storage state, twin request logs (plus screenshots/traces if UI was driven), and pass/fail verdict

### Test-first exception

Reconciled with pstack `tdd` and [no unrequested tests](no-unrequested-tests.md): only when the user explicitly requests TDD or accepts a failing regression test **before** changing production code, run `/verification` before the first production edit to write the smallest failing behavior test (preferring headless E2E, else the narrowest existing public interface) and confirm it fails for the intended reason; then implement the minimal fix and rerun via `/verification` to confirm it passes. Never author a unit test after implementation; if a clean test is impractical, prefer no new test over a bad test and use a repeatable executable check.

## No tautological tests

**Never write or extend a tautological test.** Test consent, a green run, or a coverage target does not relax this. Assert observable behavior at its real owning boundary against an expectation independently grounded in the accepted requirement or a public, external, or separately specified contract.

Apply the **two-edit test** (keep only tests that pass both): (1) break the behavior (wrong value, skipped or doubled effect) and the test must fail; (2) change private internals with the same observable result and it must pass. Rewrite or delete failures (with consent). External or digital-twin calls are behavior; internal helper calls are not. Assert error types callers branch on, not message prose, and pair "this never happens" with a case where it does.

Do not derive the expected result from the implementation under test, copy its current constants or logic as the specification, compare a value with itself, or assert behavior supplied by test mock setup. Do not grep private names, call shapes, or source structure instead of executing the claimed behavior.

Mocks and literal expected values are fine; faithful boundary substitutes ([digital twins](#digital-twins) at external service boundaries) are useful.

An independently mandated static or source contract is not a tautology, such as a required public manifest key or fixed protocol byte. Cite that obligation, inspect the actual consumed artifact, and name the consumer-breaking change it catches. Private code shape is not an independent contract. Apply the [retention bar](#retention-bar) without waiving this rule.

| Bad: the test supplies its own answer | Good: independent claim and observable result |
| --- | --- |
| Compare `quote(order)` with another call to `quote(order)`, or a copy of its current formula | Use a separately specified pricing example through the public quote entry; name a wrong rounding or omitted discount it catches |
| Mock `reserveStock` to decrement a local counter, then assert that counter | Call the real reservation entry with competing requests for the last item and observe successes and stored stock; setup must allow the race being checked |
| Grep for a private `authorize()` call and declare access denied | Invoke the real public operation as the prohibited caller and observe denial with no protected effect |
| Copy a constant's current value into an assertion without another source of truth | Assert a real emitted protocol field equals the value required by the independently cited protocol; a wrong wire value fails even if private code is renamed |

Report an existing tautology to the owning workflow; deleting or changing it follows [test consent](no-unrequested-tests.md).

## Authoring gate

Write an accepted test only once all four questions have answers:

1. What observable behavior, invariant, or independent contract does it protect, and what is the independent source of its expected outcome?
2. What plausible incorrect behavior makes it fail, and do setup, mocks, or twins hide that failure mode? Apply [No tautological tests](#no-tautological-tests) and its two-edit test.
3. Why does existing coverage not already catch that failure? Each contract has one primary test owner at the strongest boundary (preferring headless E2E). Another layer needs its own risk the owner cannot reach, such as a transport or lifecycle failure. Extend a table-driven case or shared fixture instead of adding a near-duplicate test, and fold duplicated setup in the same change.
4. Does it need production code that only the test uses (export, flag, `if (isTest)` branch, wrapper, injection hook)? Configurable service base URLs for [digital twins](#digital-twins) are normal config; otherwise test at the real boundary instead.

Then check it against every [junk pattern](#junk-patterns). A test that breaks under a behavior-preserving refactor asserts implementation; rewrite it at the owning boundary before it lands.

A bug regression test must fail on the pre-fix code for the intended reason and pass after the fix at the owner. A setup failure does not count as that failure. If the pre-fix run is unavailable, report the missing evidence; do not claim the test reproduced the bug. One regression at the owner covers the bug, not a replay at every layer the scenario crosses.

## Junk patterns

- Post-hoc unit tests written after implementation, or unit tests duplicating an existing E2E boundary test
- Assertion-free coverage probes
- Self-comparisons and identity copies
- Copied fixtures, inventories, manifests, or export lists
- Exact source, import, or string greps
- Private predicate or call-shape tests that duplicate a real boundary test
- Duplicate invocations of the same contract
- Local replays of a shared helper's own tests
- Tests whose only job is to keep a test-only export, global, or wrapper alive
- Dead production code whose only callers are tests
- Expected values produced by the helper or renderer under test
- Mocks that implement the asserted behavior, or one mock standing in for different APIs
- Fixtures that supply the ordering, receipt, or callback the owner should produce, or persistence asserted against a store the path never writes
- Capability tests that restate a declared flag instead of exercising what the flag promises
- Negative controls that pass for an unrelated reason, such as a denial from a different guard or a rejection the production path never reaches
- Names or fixtures that promise more than the input exercises, such as a "clears the draft" test that asserts the draft was not cleared

## Retention bar

Keep an existing test when it passes the two-edit test and independently enforces a public API, SDK, protocol, config, migration, storage, security, platform, default, generated cross-language, package, release, or architecture contract. Also keep:

- Call ordering when the order is observable behavior
- A regression with a credible failure mode
- Source inspection when it is the cheapest independent guard: it fails when the contract changes (the user-facing key, byte, or path) and survives an identifier-only rename
- A test that fails on the current code: treat it as a possible product bug, reproduce it, and fix the owner instead of deleting the test

Static, slow, or unit-level is not by itself a reason to delete an existing test; a test that looks like implementation may still be the only proof of a contract. Prove otherwise before removing it.

## What a good test looks like

| Rule | Meaning |
| --- | --- |
| Public entry | Drive the headless programmatic interface first (`structure:deep-public-surface`), not internals or UI clicks for backend logic. Replace external services with [digital twins](#digital-twins) via base-URL swaps; mock no internals |
| Repeatable artifact | Every E2E run writes a [verifiable, repeatable artifact](#repeatable-artifact) outside the repo that survives cleanup |
| Name the invariant | Every test title states it |
| Cite the rule | When the work has a rule that must stay true (Rule N), the test names it |
| Small set | Core outcome, critical guard, meaningful edge, and the known regression when the proposal named one. A few scenarios over combinatorial or snapshot theater |
| Reuse the repo | Use its runner, layout, fixtures, and helpers instead of a new framework |
| Focused run | Run the focused test file or filter. Widen only when that is inconclusive or the user asks |
| Code quality and structure | Helpers throw on setup failure (`quality:throw-at-boundaries`); comments summarize the proposal (`quality:comments`) |

## Proposal

`/verification` lists the E2E tests worth keeping in its report and keeps going; nothing waits for an answer. Never propose post-hoc unit tests. Number them:

```markdown
### Tests worth keeping
1. **Headless E2E: a double submit charges once** (Rule 2). Why: a double submit could charge twice. What: one charge per retry key. How: POST the checkout endpoint twice with the same retry key against the Stripe digital twin, assert one charge in the twin log, and save the repeatable artifact.
2. **Headless E2E: only the owner can refund** (Rule 3). Why: a caller could refund someone else's payment. What: a non-owner is rejected. How: POST the refund endpoint as a non-owner and assert 403, no refund row, and zero calls to the Stripe digital twin.
```

The report's **Next** line says how to keep them: "Reply `tests 1 2` to write them."

## Required test comment

Put the proposal's three lines on each main test, in the repository's comment style:

```ts
/**
 * Why: <why>
 * What: <what>
 * How: <how>
 */
it("states the locked behavior", () => {
  // Assert an observable result.
});
```

## Process

1. Start from a verified E2E check, or a reproduced bug (test-first only when explicitly requested or accepted before code), and the rule it proves.
2. Use headless E2E (programmatic interface, digital twins for external services, repeatable artifact) unless the claim is UI-specific, the flow has no programmatic surface, or an explicit [test-first exception](#test-first-exception) applies. Find the repository's runner, layout, and nearby tests.
3. Run the [authoring gate](#authoring-gate).
4. Not [accepted](no-unrequested-tests.md#accepted-means)? Add it to the [proposal](#proposal) and stop.
5. Write it through the real public entry with the proposal's Why / What / How as its comment. Leave refactoring out of the change.
6. Run the focused test and confirm its repeatable artifact survives cleanup. A failure on existing behavior is a bug report: report it, and change production code only at a user request.
7. Report with the handoff below.

### Handoff

```markdown
## Tests written
- **Claim:** <Why / What / How>
- **Files:** <changed test files>
- **Verification:** `<command>`: pass | fail
- **Artifact:** <outside-repo path and exact repeatable rerun command>
- **Break signal:** <outside edit that makes this test fail>
```
