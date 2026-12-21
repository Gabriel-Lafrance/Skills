# Verification doctrine

Prove bounded changed behavior with applicable tests and real-path evidence, expanding for dependency reach, risk, or explicit full-verification requests. Does not own diff review (`/review`), formal verification generation, UX rules, or editing product code.

## Scope to the change

Apply [verification scope](../rules/execution.md#verification-scope) and [Git sync only](../rules/execution.md#git-sync-only). No runtime effect means no unrelated app drive; widen where a boundary or failure could change the outcome.

## Proof standards

- **Headless E2E first:** drive real public interfaces (API, CLI, library surface, protocol, queue, binary), not UI clicks; reserve UI driving for UI-specific claims or flows with no programmatic surface. No test-only endpoints or seeded shortcuts past the step under test.
- Verify the full chain: input, server, storage, side effects (rows, jobs, emails, twin calls, files), and reload for UI.
- Replace external services with [digital twins](../rules/testing.md#digital-twins) via base-URL swaps; disclose unmodeled stand-in gaps.
- Bug fixes get a before/after control when cheap; suspect observation errors first on failure (wrong port, stale build, bad twin route).
- Ready means usable on the driven path, not just a port answering. A passing suite proves only its assertions; a failed suite stays failed.

## Safe targets

Use local, dev, or preview targets only (never production; shared staging requires explicit yes). Write/delete/migration/external checks run only on local/disposable/sandbox targets. Reuse processes only when effective runtime config (including twin routing) matches; kill only PIDs this run started. Separate ports/data for parallel instances.

## Outcomes

- `verified`: evidence shows expected behavior (bounded run requires all selected required checks to pass).
- `failed`: evidence shows wrong behavior (Fix backlog input).
- `inconclusive`: could not run/drive; name missing prerequisite and attempted command/route. Unselected suites are reported as not run, never passed.

## Isolated runners

Coordinator owns suite inventory, deduplication, cleanup, evidence reconciliation, and verdict. Delegate only independent expensive checks with pinned revision/diff, check IDs, safe target, and isolated ports/data/sessions (no fixes or test edits). Serialize shared-state checks; invalidate stale evidence if code/config changes.

## Evidence

Every E2E run writes a [repeatable artifact](../rules/testing.md#repeatable-artifact) bundle outside the repo (OS temp or harness artifact dir; never committed unless asked), retaining non-repo driver, seed, twin fixture, diff patch, and UI screenshots/traces. Confirm survival after cleanup and report path + exact rerun command.

## Recipe

`docs/verification.md` holds Launch (with twin base-URL overrides), Doctor, Tests, Drive (headless E2E first), Evidence (repeatable artifact), Cleanup, and the `docs/verification/features/` index ([template](reference.md#recipe-template)). Propose edits when commands drifted or missed a feature; audit with [maintenance pass](SKILL.md#maintenance-pass). Never write/propose post-hoc unit tests, never declare live flows verified from unit tests/typechecks/code reading alone, and never edit product code during verification.
