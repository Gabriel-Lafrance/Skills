# Test-pruning campaign

Applies [SKILL.md](SKILL.md) value bar, evidence, edit shape, and validation across an entire subsystem. Advance only when each step's gate holds.

1. **Baseline:** pin base commit; record subsystem test/support line counts and every file's pass/fail state (isolate baseline failures as potential product bugs).
2. **Areas:** partition every subsystem test file and shared-core/E2E case into disjoint production-owner areas.
3. **Read-only ledger per area:** one read-only subagent per area reads every test in full ([value bar](SKILL.md#value-bar)) and marks each declaration: `R` retain (contract + bug caught), `F` fix (broken assertion), `C` consolidate (absorbing owner), `D` delete (remaining proof or why no contract). Judge by assertions, not names.
4. **Layer plan per area:** second read-only pass identifies redundant mocked layers duplicating a stronger boundary suite, names the keeper per contract, lists retired files, carried assertions, and unlocked test-only hooks; post plans in chat and continue.
5. **Cutover:** edit area by area (serialize shared-harness edits through one owner), remove unlocked test-only production hooks/exports, update CI routing and shrink-only caps, confirm keepers pass.
6. **Preservation review:** independent reviewer subagents compare deleted coverage against keepers per boundary group for lost contracts or vacuous assertions. For each restored contract, verify a deliberate production mutation turns the keeper red, then revert byte for byte.
7. **Product defects:** report surviving baseline failures as bugs; fix only on user reply as separate commits with failing control + passing candidate via [`/verification`](../verification/SKILL.md).
8. **Reconcile & hand off:** merge base branch (do not rebase long campaigns), port any new base-branch regression contracts into keepers, rerun full subsystem suite + `/verification`, and report via [SKILL.md handoff](SKILL.md#handoff) plus baseline/final line counts, retired layers/keepers, preservation mutations, and product defects.
