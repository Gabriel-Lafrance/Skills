# Verification doctrine

## Job

Prove the bounded changed behavior with applicable tests and real-path evidence, expanding for dependency reach, risk, or an explicit full-verification request.

## Owns

Selection and execution of relevant checks, proof standards, safe targets, outcomes, evidence handling, and upkeep of `docs/verification.md` in the app.

## Does not own

- Code quality, structure, and Spec judged from the diff: `/review`
- Exhaustive ordering or every-input proof: [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) and [`/statechart`](../statechart/SKILL.md). This skill names the need and runs an existing project-local formal check; it never generates one unasked
- UI and UX rules: [user-experience.md](../rules/user-experience.md) and `docs/design.md`
- Writing tests: [testing.md](../rules/testing.md). A drive script is scratch, not a test file
- Fixing what fails: the parent's Fix mode, or the user

## Bars

### Scope to the change

Apply the shared [verification scope](../rules/execution.md#verification-scope) and [Git sync only](../rules/execution.md#git-sync-only) rules. No runtime effect means no unrelated app drive.

Go wider where a boundary or failure could change the outcome: a button using a changed endpoint may need the click, request, and stored row.

### Proof standards

- **Headless E2E first.** Drive the product through its real programmatic interface (API, RPC, CLI, control command, queue, webhook), not the UI; reserve browser driving for UI-specific claims or flows with no programmatic surface. No internal setters, test-only endpoints, or seeded shortcuts past the step under test.
- Capture the action and full chain, not only the final response or screen: input, server, storage, side effects (rows, jobs, emails/messages, digital-twin calls, files), and reload when UI is checked.
- Replace external integrated services with [digital twins](../rules/testing.md#digital-twins) (base-URL swaps only; mock only where a production boundary already isolates the external system).
- For a dry-run or test mode, observe what it actually skips (network, files, git refs) and ignore its name.
- A bug fix gets a control: show the old failure on the base commit or with the fix reverted when cheap, then the pass on the change.
- A new harness, script, or check that has never been seen failing proves little. Show it catching a break before trusting its pass, and script deterministic checks when you can.
- Ready means usable, not just answering. Prove readiness on the path the checks will drive (a DB health check can pass while init scripts still run).
- Proved against a stand-in (container, local stack, digital twin): list every setup step or external contract detail the stand-in skipped; those stay unverified.
- When a check fails, suspect the observation first (wrong port, stale build, cached page, bad twin route), then the product.
- A passing suite proves its assertions passed, not every changed path. A failed suite stays failed even if pre-existing; claim a known baseline only with evidence.

### Safe targets

- Use local, dev, or preview environments. Production is off limits. A shared staging database needs the user's yes.
- A check or test suite that writes, deletes, or migrates data, or calls external services, runs only on local, disposable, or sandbox targets, never production or shared staging.
- Reuse running processes only when their effective runtime config matches the check (including digital-twin base-URL routing; never reuse an instance wired to live/sandbox providers for twin-backed checks). Kill only what this run started, by process id.
- Two instances side by side need separate ports and data. If the app cannot isolate, drive the one instance serially.

### Outcomes

| Per check | Meaning |
| --- | --- |
| `verified` | Evidence shows the expected behavior |
| `failed` | Evidence shows wrong behavior. Becomes a Fix backlog input |
| `inconclusive` | Suite could not run or live check could not be driven. Name the missing prerequisite (auth, seed data, env var, browser, provider sandbox) and the command or route attempted |

The bounded run is `verified` only when selected required checks have valid passing evidence, including justified reused evidence. Unselected suites are reported as not run, never passed. An explicit full run requires every configured suite requested.

### Isolated runners

The verification coordinator owns the complete suite and live-check inventory, deduplication, cleanup, evidence reconciliation, and verdict. Delegate only independent expensive checks when separate runners save meaningful time. Small checks stay local; this adds no reviewer per implementation slice.

Each runner gets the pinned revision and diff, assigned check IDs, exact command or live path, expected observation, safe target, and owned resources. It only runs checks: no fixes, no tests. It returns evidence and cleanup status under [handoffs and evidence](../rules/execution.md#handoffs-and-evidence).

Parallel runners need isolated ports, data, browser sessions, and other mutable resources. Declare ownership before launch. If checks share state or cannot isolate, serialize them; distinct commands are not proof of independence. The coordinator accounts for leftover resources.

If code, build, configuration, or relevant environment changes during a run, apply [recovery and completion](../rules/execution.md#recovery-and-completion) and rerun invalidated checks. Never combine stale observations into a current pass. Delegation does not narrow the selected required checks or an explicitly requested full inventory.

### Evidence

- Every E2E run (existing suite, scratch drive, or maintenance pass) writes a [repeatable artifact](../rules/testing.md#repeatable-artifact) bundle outside the repo (OS temp or harness artifact dir, never committed unless asked), retaining any non-repo driver, seed, twin fixture, and diff patch needed by its rerun command. Include screenshots, traces, or videos there for UI checks. Confirm the bundle and replay inputs survive cleanup and report its path and rerun command.

### Recipe

`docs/verification.md` in the app is the saved recipe: Launch (including digital twins and base-URL overrides), Doctor (including effective twin routing), Tests, Drive (headless E2E first, UI for UI-specific claims or flows with no programmatic surface), Evidence (repeatable artifact), Cleanup, and the feature map index ([template](reference.md#recipe-template)). The map is one file per feature in `docs/verification/features/` (Sub-features, How to get to it (user POV), Driving it, Gotchas). Seed the top 3 to 5 user-facing features; driving one convenient entry point is incomplete when the map lists others. Propose edits when launch, twin, or test commands were inferred, drifted (including legacy UI-click backend steps), or miss a changed feature. Report product regressions instead of documenting them as expected. Keeping the map honest is the [maintenance pass](SKILL.md#maintenance-pass): feature-level source plus live coverage ending clean, changed, or blocked.

## Output

The [handoff](reference.md#handoff) in chat.

## Apply

Run on user start or the execution skill's selected gate, following its ordering and [scope](#scope-to-the-change). Nested return: [SKILL.md](SKILL.md#if-a-parent-already-owns-the-next-step).

## Anti-patterns

- Writing or proposing unit tests after code is written
- Driving UI clicks to prove backend or feature logic when a programmatic headless E2E interface exists
- Declaring a changed live flow `verified` from non-E2E tests, mocked tests, type checks, a build, or reading the code alone (only a real-path E2E run satisfying [proof standards](#proof-standards) counts)
- Replacing a check that could not run with a weaker one and calling it a pass
- Editing product code or tests during the run
