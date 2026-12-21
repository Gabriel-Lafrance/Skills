# Verification reference

## Tools

Use the most direct tool available:
1. **Programmatic headless E2E & twins:** repo E2E harness, API/RPC/CLI commands, PTY/expect scripts, seed commands, local [digital twins](../rules/testing.md#digital-twins) via base-URL swaps. Convex: `npx convex run` + `npx convex logs` (Convex MCP permitted here).
2. **UI E2E (UI-specific claims or no programmatic surface):** the stack's UI driver (repo Playwright/Cypress or scratch Playwright from OS temp for web; simulator, emulator, or desktop driver otherwise).

## Repository test suites

Select suites under [verification scope](../rules/execution.md#verification-scope). Lint/type/build checks are not test suites unless they run tests. Use supported scoped filters when dependency coverage holds; full requests run every configured project/browser. Avoid duplicate runs; run independent suites even if one fails; record `no test suites found` if none exist without installing new tooling.

## Ways to verify

Pick only moves proving the bounded claim; prefer headless E2E + [digital twins](../rules/testing.md#digital-twins) + [repeatable artifact](../rules/testing.md#repeatable-artifact):
- **UI:** start at real entry with representative context; walk to result and continuation; verify carried/prefilled data and reload persistence; click added/rewired controls (no dead controls); check layout shift (<= 0.1), console/network errors, touched states (loading/empty/error/disabled/success), error boundary, failed-write edit preservation/retry, double-click idempotency, mobile (390px) & desktop (1440px) responsiveness, keyboard focus/Enter/Space/Escape ([`ux:quality-floor`](../rules/user-experience.md#quality-floor)), routing/auth redirects, and raw locale keys.
- **Endpoint / mutation / action:** valid session (status, body, stored row), bad input rejected with no side effect, signed-out and non-owner calls rejected server-side ([`structure:authority`](../rules/code-structure.md#authority)), idempotency on replay.
- **Migration / backfill:** seed old shape, run migration, compare schema/indexes/counts, rerun (no-op or safe failure), test down migration if supported, read old + new rows.
- **Worker / queue / cron:** trigger immediately, verify side effect and single log run, test failing input retry/dead-letter, test overlapping runs, check schedule config.
- **Webhook / integration:** point at local [digital twin](../rules/testing.md#digital-twins), replay signed sample webhook, reject bad signature, deliver twice for one effect.
- **CLI / script:** run against sample project; check exit code, output, written files, and untouched-file diff.
- **Library / SDK:** consume the public API from a scratch project; check results, errors, and compatibility.
- **Native / systems / embedded:** build and run the binary or firmware on the target, emulator, or hardware-in-the-loop; run the toolchain's sanitizers or race detector.
- **Game / simulation / real-time:** replay a fixed seed and inputs headless; compare state or golden artifacts and check the frame or latency budget.
- **Bug fix:** show pre-fix failure control then post-fix pass.
- **Ordering / concurrency / state machine:** run project-local formal verify skill if present (read TLA+ with `/statechart`), else record inconclusive gap and name `/formal-verification`.

## Recipe template

Written/edited only after user consent ("Reply `recipe` to save these edits"). No placeholders or pack-relative links:

```markdown
# Verification
## Launch
- Command, ports, env vars, seed, sign-in, digital-twin base-URL overrides; Ready when: <usable signal>
## Doctor
- Read-only check: processes/twins up, effective twin routing, right build, owned ports, auth
## Tests
- Commands per suite (headless E2E first), cwd, local services/twins, safe data
## Drive
- Headless E2E (default): <API/RPC/CLI/job/webhook, twin logs>
- UI (UI-specific or no programmatic surface): <browser tool, stable selectors>
## Evidence
- Outside-repo repeatable artifact bundle (rerun command, rev/diff, replay inputs, logs/traces, verdict)
## Cleanup
- Stop app/twins, remove runtime residue; artifact bundle stays
## Features
- [<Feature>](./verification/features/<feature>.md): <one line>
```

Each feature file in `docs/verification/features/` has a 1-paragraph summary plus 4 sections: `## Sub-features`, `## How to get to it (user POV)`, `## Driving it with <harness>`, `## Gotchas`.

## Maintenance pass detail

Live-pass invariants for [SKILL.md](SKILL.md#maintenance-pass):
1. Doctor before first drive, per fresh session, and after any failure/surprise (reset/relaunch if UI wedged).
2. Confirm outside-repo repeatable artifact bundle and replay inputs survive every cleanup.
3. Clean all drive-created residue (without killing shared instances). Doctor failure from recipe drift gets one retry after logging the fix; unreachable features stay `inconclusive` with prerequisite and attempted route.

## Handoff

Use concise text for focused work, or tables for multiple checks/full runs:

```markdown
## Verification: <verified | failed | inconclusive>
| Check / Suite | Command or move | Outcome | Evidence |
| --- | --- | --- | --- |
| <ID / Done when / suite> | <move or command> | verified \| failed \| inconclusive | <output, status, row/twin log, artifact path> |

- **Scope & Target:** <affected behavior/risk; pinned rev/diff; reused evidence; Not run>
- **Environment & Artifact:** <URL/twins/base-URLs; outside-repo bundle path + exact rerun command verified after cleanup>
- **Cleanup / Failed / Inconclusive:** <owned resources cleaned; smallest repros; missing prerequisites>
- **Tests worth keeping:** <[proposal](../rules/testing.md#proposal), written tests, or none>
- **Recipe edits proposed:** <bullets, or none>
```
