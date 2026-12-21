# Testing

[`/verification`](../verification/SKILL.md) proves behavior and writes accepted tests; [`/test-audit`](../test-audit/SKILL.md) prunes/repairs existing tests. Write a test only after the user [accepted it](no-unrequested-tests.md#accepted-means).

## When a test is worth writing

**Never write unit tests after code.** Prefer **headless E2E** as the sole test mechanism:
1. **Headless E2E (default):** drive the real public interface (API, CLI, library surface, protocol, queue, binary, headless simulation) against the real runtime and storage, with [digital twins](#digital-twins) and a [repeatable artifact](#repeatable-artifact).
2. **UI E2E:** drive a browser, simulator, device, or window only for UI-specific claims or behavior with no programmatic surface.

### Digital twins

Replace external services and hardware with local stand-ins (mock server, emulator, simulator) that mirror their protocol, errors, and callbacks, wired through config or an injected port. Keep your own storage, auth, queues, and domain logic real. Twin logs are observable behavior.

### Repeatable artifact

Every E2E run writes a verifiable, repeatable artifact bundle outside the repo (harness artifact dir or OS temp dir; never committed unless asked) that survives cleanup:
- Exact rerun command, pinned revision (+ uncommitted diff patch), env/base-URL overrides, and non-repo driver/seed/twin definitions
- Inputs, observed responses/exit codes, storage state, twin request logs (plus screenshots/traces if UI), and verdict

### Test-first exception

Only when the user explicitly requests TDD or accepts a failing regression test **before** production edits: run `/verification` first to write the smallest failing behavior test (preferring headless E2E, else narrowest public boundary), confirm it fails for the intended reason, then implement and rerun.

## Test quality bar

A test earns its place by protecting observable behavior, a credible regression, or an independent contract (API, protocol, config, migration, storage, security, platform, default, call order).
- **Two-edit test:** breaking behavior fails it; refactoring internals keeps it green.
- **Independent oracle:** expectations come from the spec, never from the implementation, a mock, or the value under test; execute behavior rather than search source.
- **Real boundary:** no test-only production code (`if (isTest)`, test-only exports); config for twins is fine.
- **One owner:** name the plausible bug it catches, and extend existing coverage before adding.
- **Regressions** fail before the fix and pass after.

Reject assertion-free probes, self-comparisons, copied fixtures, coverage-target filler, and private-helper duplicates. Treat a failing existing test as a product bug first.

## Proposal

`/verification` lists numbered E2E tests worth keeping without waiting (never propose post-hoc unit tests):

```markdown
### Tests worth keeping
1. **Headless E2E: <invariant>** (Rule N). Why: <risk>. What: <behavior>. How: <programmatic call, twin check, repeatable artifact>.
```

Next line: "Reply `tests 1 2` to write them." When accepted, put `Why / What / How` in the header comment, reuse the repo runner, run focused, verify the artifact survives cleanup, and return a handoff (`Claim`, `Files`, `Verification`, `Artifact`, `Break signal`).
