---
name: test-audit
description: Use when the user asks to audit, prune, sweep, or clean up existing tests, or to find low-value ones. Not for writing new tests.
category: Code
---

# Test audit

Find existing tests costing more than they protect, prove it with evidence, prune or repair one coherent restorable batch, and report how to restore it. User start only.

- **Audit** (default): focused sweep for high-confidence candidates.
- **Campaign:** prune all tests in one subsystem in one PR ([campaign.md](campaign.md)).

## Read when

- Discovery: [testing.md](../rules/testing.md) ([test quality bar](../rules/testing.md#test-quality-bar)).
- Edits: [code-quality.md](../rules/code-quality.md), [code-structure.md](../rules/code-structure.md).

## Value bar

A test earns its cost by protecting observable behavior, a credible regression, or an independent contract. Read the full test and its production owner (entry, callers, overlapping tests, CI routing, history) before judging. Fragile post-hoc unit tests pinned to private internals or duplicating an E2E boundary test are prime candidates; tests clearing the [quality bar](../rules/testing.md#test-quality-bar) stay. Never add new coverage without [user acceptance](../rules/no-unrequested-tests.md).

## Process

1. **Scope:** name area and mode (pick highest-yield area under Decided for you if unnamed).
2. **Discover:** hunt what the [quality bar](../rules/testing.md#test-quality-bar) rejects, via parallel read-only subagents for broad scopes.
3. **Record evidence:** require complete rows (`Test`, `Detects`, `Callers`, `Remaining proof`, `History`, `Unlocks`, `Risk`) and filter out tests that clear the bar.
4. **Edit:** apply one coherent owner-boundary batch; delete unlocked test-only exports/hooks/dead paths outright; fold duplicate assertions; prefer net-negative production lines.
5. **Validate:** with no test watcher running, run focused owner/sibling tests (plus owning scripts for removed source assertions), targeted formatting, `git diff --check`, `git diff --numstat` (production vs test lines), local `/review`, and [CI mirror](../rules/shipping.md#ci-mirror) before push.
6. **Hand off** with the template below.

## Handoff

```markdown
## Test audit
- **Removed:** <categories + test count> · **Production simplified:** <hooks/exports/dead paths removed>
- **Kept on purpose:** <false positives + contract guarded>
- **Proof run:** `<command>`: pass | fail · **Lines:** prod <+/->, tests <+/->
- **PR:** <link | not shipped> · **Restore:** `<exact restore command>` · **Next batch:** <name | none>
```
