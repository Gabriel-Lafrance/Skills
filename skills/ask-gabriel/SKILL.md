---
name: ask-gabriel
description: Use when the user or the agent is unsure which skill, rule, or path applies. Points to the path; does not do the work.
category: General
---

# Ask Gabriel

Recommend the next skill or rule path. Stay **thin**: load another skill's body only after the path is chosen.

## Read when

- Nothing up front. Leave [code-quality.md](../rules/code-quality.md) and [code-structure.md](../rules/code-structure.md) to the next skill.
- Before replying: [Plain language](../rules/writing-style.md#plain-language) and [Unslop](../rules/writing-style.md#unslop).

## On-ramps

The Skills table in `AGENTS.md` routes each request. Recommend only skill names from that table, plus `/setup-gabriel-skills` to install or update this pack. An unclear build is investigated in chat first, then goes to `/task`.

These paths are not skills:

| Situation | Start with |
| --- | --- |
| Merge main into a branch, update a branch, or otherwise sync Git without requesting behavior changes | [Git sync only](../rules/execution.md#git-sync-only); stop after a clean sync |
| Ship a branch or pull request | [shipping.md](../rules/shipping.md) |
| Choose browser or other tools | [Harness-first discovery](../rules/tooling.md#harness-first-discovery) |
| Write or add tests | Never write unit tests after code. `/verification` proves features with headless E2E (programmatic interface, digital twins for external services, verifiable repeatable artifact) and proposes E2E "Tests worth keeping"; reply `tests 1`, or say yes when `/review` recommends one. Test-first (TDD) applies only before writing code when explicitly requested ([no unrequested tests](../rules/no-unrequested-tests.md), [testing.md](../rules/testing.md)) |

## Process

### The user asked which skill to run

1. Recommend **one** next skill and the next one or two steps.
2. Run that skill only when the user says to (or said "just pick and go").
3. When recommending `/task`, say it applies `code-quality.md` and `code-structure.md`.

### The agent is unsure mid-work

1. Use the Skills table in `AGENTS.md`, then the On-ramps table above.
2. Still unsure: ask the user one question with a recommended answer.
