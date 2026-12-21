# Grill Me doctrine

Interview until user and agent share a buildable understanding in the visible [execution context](../rules/planning.md#execution-context). Does not own plans, implementation, or code standards (`quality:*`, `structure:*`).

## Intent restatement

Before challenging solution choices, restate the user's goal in short plain-English bullets (one idea per line): who benefits, outcome, why, what changes, invariants, and observable success. Separate user intent/decisions from researched facts and inferences; mark unknowns as unknown. Post announce-only (no Locked in heading or confirmation request); update it into the final Locked in message.

## What to discover

Research affected behavior (inputs -> transforms -> writes/readers/side effects) before asking. Keep four categories separate:
- **Researched facts:** establish from code/schemas/tests yourself.
- **Settled decisions:** reuse unless new evidence creates a consequential conflict.
- **Ordinary implementer choices:** decide yourself and explain briefly.
- **Unresolved consequential tradeoffs:** choices changing behavior, contracts, data meaning/integrity, authority, compatibility, transition safety, scope, or cost. Ask only if they pass the [ask bar](../rules/writing-style.md#asking-the-user); if evidence leaves one viable option, record it instead of asking.

For a Feature, check [areas of modularity](../rules/strong-foundation.md#find-the-areas-of-modularity) and ask only when unresolved variation changes consequential design. Never bundle independent choices or interview routine naming/layout.

## Decision rounds

Track open choices by prerequisites and what each answer changes. Research facts before posing dependent choices; never ask downstream questions on a guessed upstream answer (prune irrelevant branches once upstream settles). Send bounded coherent rounds; recompute dependencies after each reply.

## Answer pressure

Challenge the premise if evidence shows the requested mechanism will not achieve the goal, offering a viable alternative.
- Translate vague replies ("fast", "secure", "handle errors") into concrete cases with evidence-grounded recommendations.
- Test consequential answers against normal and counterexample cases; partial replies settle only what they answer.
- On contradictions with earlier decisions/invariants, quote both, show the conflict, and mark only dependent decisions stale.
- Settle concrete inputs, outputs, and failure meaning rather than vague labels like "same API".

## Readiness check

Before locking, walk a representative success path and credible failure/adversarial path across touched boundaries (public entry, auth, transforms, persistence, side effects, consumers). Challenge relevant partial completion, timeout, retry, concurrency, bypass, cleanup, or rollout/rollback risks sized to actual risk.

Call work ready only when material choices are resolved, contracts fit consumers, and no blocking fact or contradiction remains. Separate researched facts, user decisions, agent choices, and bounded inferences; carry exact contracts, reasons, invariants, and test acceptances/refusals to the parent. For a build, behavioral answers become numbered rules (Rule 1, Rule 2) stating observable outcomes; recommend the smallest authoritative guard.

## Pause, defer, and stop

Honor explicit stop, pause, narrowed scope, or skip-grill requests. Return settled parts and remaining gaps with what each blocks; never emit an unqualified ready lock for incomplete work. Deferred choices need impact, resolution owner, and deadline; provisional plans label assumptions explicitly. Stopping grants no build/test/publish permission.

## Output

Once material questions are settled, post a separate announce-only **Locked in** message (no Questions in the same message), keeping exact agreed contracts in fenced code beside their decision:

```markdown
## Locked in (tell me if this is wrong)
**Out of scope:** <meaningful exclusions, if any>
**Plans:** 1. ...
**What we agreed:**
- <corrected intent restatement, chosen behavior/shape, rationale, evidence/uncertainty>
**Rejected:** <real alternative and reason, if useful>
**Rules that must stay true:** Rule 1: ... (or none)
```

Next steps: [SKILL.md](SKILL.md#if-a-parent-already-owns-the-next-step).
