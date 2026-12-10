# Testing

[`/verification`](../verification/SKILL.md) proves behavior and writes accepted tests; [`/test-audit`](../test-audit/SKILL.md) prunes/repairs existing tests. Write a test only after the user [accepted it](no-unrequested-tests.md#accepted-means).

## When a test is worth writing

**Never write unit tests after code:** they break on refactors and burn time on mocks. Highly prefer **headless E2E tests** as the sole test mechanism:
1. **Headless E2E (default):** drive the real programmatic interface (API, RPC, CLI, queue, webhook) against real runtime/DB, with [digital twins](#digital-twins) for external services and a [repeatable artifact](#repeatable-artifact).
2. **UI E2E:** drive a browser only for UI-specific claims (layout, focus, client state, routing, error boundaries) or flows with no programmatic surface.

Skip post-hoc unit tests, thin wrappers, formatters, UI chrome, generated/types-only files, coverage targets, and [tautological tests](#no-tautological-tests).

### Digital twins

Replace external services (Stripe, Slack, Gmail, third-party APIs) with local mock HTTP servers mirroring routes, status codes, errors, and callbacks, wired via base-URL config/env swaps. Keep internal DB, auth, queues, and domain logic real; no `if (isTest)` branches. Twin request logs are observable behavior.

### Repeatable artifact

Every E2E run writes a verifiable, repeatable artifact bundle outside the repo (harness artifact dir or OS temp dir; never committed unless asked) that survives cleanup:
- Exact rerun command, pinned revision (+ uncommitted diff patch), env/base-URL overrides, and non-repo driver/seed/twin definitions
- Inputs, observed responses/exit codes, storage state, twin request logs (plus screenshots/traces if UI), and verdict

### Test-first exception

Only when the user explicitly requests TDD or accepts a failing regression test **before** production edits: run `/verification` first to write the smallest failing behavior test (preferring headless E2E, else narrowest public boundary), confirm it fails for the intended reason, then implement and rerun.

## No tautological tests

Assert observable behavior at the owning boundary against an independent expectation. Apply the **two-edit test**: (1) breaking behavior fails the test; (2) refactoring private internals keeps it passing. Never derive expectations from the implementation, compare values with themselves, assert mock-supplied behavior, or grep private names/source instead of executing behavior. Independently mandated static/protocol contracts are valid when checked on the consumed artifact.

## Authoring gate

Answer all four before writing an accepted test:
1. What observable behavior/invariant/contract does it protect, and what is its independent source of truth?
2. What plausible bug fails it, and do setup/mocks/twins hide it? ([No tautological tests](#no-tautological-tests).)
3. Why does existing coverage miss it? Keep one primary owner per contract (prefer headless E2E); extend table cases instead of duplicating.
4. Does it need test-only production code (`if (isTest)`, test-only exports)? Base-URL config for [digital twins](#digital-twins) is fine; otherwise test at the real boundary.

Bug regressions must fail pre-fix for the intended reason and pass post-fix.

## Junk patterns

Reject: post-hoc unit tests; assertion-free probes; self-comparisons; copied fixtures/export lists; source/import greps; private helper tests duplicating boundary tests; tests keeping dead test-only exports alive; mocks implementing asserted behavior; negative controls passing for unrelated guards.

## Retention bar

Keep an existing test passing the two-edit test that protects an independent API, SDK, protocol, config, migration, storage, security, platform, default, or architecture contract, observable call order, or credible regression. Treat a failing existing test as a potential product bug first.

## Proposal

`/verification` lists numbered E2E tests worth keeping without waiting (never propose post-hoc unit tests):

```markdown
### Tests worth keeping
1. **Headless E2E: <invariant>** (Rule N). Why: <risk>. What: <behavior>. How: <programmatic call, twin check, repeatable artifact>.
```

Next line: "Reply `tests 1 2` to write them." When accepted, put `Why / What / How` in the header comment, reuse the repo runner, run focused, verify the artifact survives cleanup, and return a handoff (`Claim`, `Files`, `Verification`, `Artifact`, `Break signal`).
