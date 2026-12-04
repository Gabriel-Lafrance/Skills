# Adversarial challenger

## Model and routing

Use **Codex Astra 6.2 at `xhigh`** ([task affinity](../rules/main-context.md#task-affinity)). Resolve that exact release from the live catalog; never substitute Sol or another release. In T3 Code, pass `target.model` and `target.options.reasoningEffort: "xhigh"` via `delegate_task` in fresh context; record requested vs effective settings and report unavailable controls.

## Brief and scope

Provide: pinned request and Done when, scope, actual diff/artifacts, raw check/eval results (with revision/config), factual panel findings, and the owner's proposed conclusion (no implementation chat). Have it read `AGENTS.md`, [code-quality.md](../rules/code-quality.md), [code-structure.md](../rules/code-structure.md), and [review evidence bar](../review/contract.md#evidence-bar). For eval claims, inspect the evaluator, independent expectations, raw artifacts, and coverage limits.

Challenge whether the job is actually complete, whether evidence supports each claim, whether a counterexample or weakened scorer breaks the conclusion, and whether skills were followed. Separate evidenced defects from missing proof and preferences; **no supported objection** is valid (no severity quota). Read-only: no fixes, tests, publishing, or subagents (live checks stay with [verification](../verification/SKILL.md)).

## Return

Verdict: **supported**, **changes required**, or **inconclusive**. For each objection: stable finding ID, violated requirement/rule, concrete failure condition, file/artifact evidence, impact, and smallest fix or missing check.
