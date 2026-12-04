# No unrequested tests

No tests unless the user accepted that test. Changing code is not a reason to add a test.

**Never write unit tests after code.** Prefer headless E2E (programmatic interface, [digital twins](testing.md#digital-twins), [repeatable artifact](testing.md#repeatable-artifact)) as the sole test mechanism; pre-code TDD applies only when explicitly requested or accepted before edits ([testing.md](testing.md#test-first-exception)).

Leave test files unchanged for tweaks, copy, renames, types, wiring, UI chrome, or one-line fixes. Running existing tests is fine; update an existing assertion only when this change made it lie (ask first for a user-accepted test).

## Accepted means

Accepted when the user:
- explicitly asked for it, or
- named it from a `/verification` [proposal](testing.md#proposal) (`tests 1 3`), or
- said yes after `/review` recommended one, or
- gave a blanket yes ("do all the tests"); list each in the final report.

A ticket or brief counts only if it quotes/links that user decision; otherwise treat it as a proposal. A blanket no refuses all tests until lifted. Only `/verification` writes accepted tests.
