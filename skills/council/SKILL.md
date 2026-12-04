---
name: council
description: Use when the user asks for a council or a panel of models to review code, compare alternatives, or give feedback.
category: Code
---

# Council

Parent owns the decision; delegates supply independent evidence and disagreements (no write/ship authority). The [Astra challenger](challenger.md) then tests the proposed conclusion and evidence.

## Panel

Overrides [default model selection](../rules/main-context.md#model-and-effort-selection) for council members:

| Provider | Model family | Effort key | Assessment | Hillclimb rerating |
| --- | --- | --- | --- | --- |
| Claude | Opus | `effort` | `xhigh` | `high` |
| Codex | Sol | `reasoningEffort` | `xhigh` | `high` |
| Grok | Grok | `reasoningEffort` | `xhigh` | `high` |
| Antigravity | Gemini Neon | `thought_level` | `xhigh` | `high` |

Resolve the latest release of each family from the live catalog with requested effort support (never silently substitute older/sibling variants like Grok Fast). Keep resolved IDs fixed across rounds. In T3 Code, pass exact `target.model` and explicit `target.options` via `delegate_task`.

## Read when

- Code/alternatives: [code-quality.md](../rules/code-quality.md), [code-structure.md](../rules/code-structure.md), [review contract](../review/contract.md), [execution context](../rules/planning.md#execution-context).
- Rendered UI feedback: [UI variant](../hillclimb/variants/ui.md) + live evidence from [verification](../verification/SKILL.md).

## Process

1. **Prepare:** pin request, constraints, revision/working diff (including untracked files) or alternatives. Feedback-only stays read-only.
2. **Select panel:** apply [panel](#panel) unless overridden; record actual routing/settings in execution context and report any missing member.
3. **Ask independently:** launch members in parallel in fresh context with the same factual brief, rules, and rubric. Withhold parent preference, other members' conclusions, and target scores. Delegates are read-only and spawn no subagents; freeze the scoped diff while running.
4. **Collect & synthesize:** request Standards/Spec findings (code) or preference/tradeoffs (alternatives) plus optional `/10` subjective rating (`no score` if missing). Verify claims against evidence as each returns; deduplicate by stable ID; preserve dissent (majority/averages never waive required fixes).
5. **Challenge:** run [challenger](challenger.md) on the same pinned result (skip inside hillclimb); adjudicate objections with evidence before dispatching any authorized fixes.
6. **Budget & report:** panel + challenger on one pinned result = 1 shared review round under [review budget](../review/contract.md#review-budget). Report members, routing, rounds, findings/dispositions, ratings (`no score`/`not run`), challenger verdict/objections, and next action in chat (or PR only if authorized; shipping follows [shipping.md](../rules/shipping.md)).
