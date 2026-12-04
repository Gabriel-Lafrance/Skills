---
name: grill-me
description: Use when the user asks to be grilled, to challenge or stress-test an idea, or to settle decisions before a plan. Interviews and locks decisions in chat; writes no code.
category: General
---

# Grill Me

Stress-test the request until consequential decisions fit together across the affected flow. Research facts, challenge weak answers, and carry contracts and honest gaps into chat.

## Read when

- Touched UI flow: [user-experience.md](../rules/user-experience.md#action-and-continuation) (skip for backend-only).
- Before recommending answers: [code-quality.md](../rules/code-quality.md), [code-structure.md](../rules/code-structure.md), [doctrine.md](doctrine.md).
- Asking/locking: [Asking the user](../rules/writing-style.md#asking-the-user), [Plain language](../rules/writing-style.md#plain-language), [execution context](../rules/planning.md#execution-context).

## Process

1. Refresh compact execution context from the ask and repo/ticket/PR facts; show or reuse a current [intent restatement](doctrine.md#intent-restatement) before challenging solution choices.
2. Sort facts and choices by [what to discover](doctrine.md#what-to-discover): research facts, reuse settled decisions, derive ordinary details, and isolate unresolved consequential tradeoffs.
3. Group dependent choices via [decision rounds](doctrine.md#decision-rounds). Send one **Questions-only** batch if consequential user-owned choices remain and wait; omit Questions if everything is settled.
4. Record answers, reasons, and rules that must stay true; follow up on incomplete/contradictory answers under [answer pressure](doctrine.md#answer-pressure).
5. Run [readiness check](doctrine.md#readiness-check) across the affected flow (honoring [pause, defer, and stop](doctrine.md#pause-defer-and-stop)). When settled, post the separate [Locked in](doctrine.md#output) message (or reuse parent lock). Issue plans only after Locked in stands.

### If a parent already owns the next step

Follow [nested capabilities](../rules/planning.md#nested-capabilities): return changed decisions, reasons, and remaining gaps to the parent (`/write-ticket` finishes ticket; execution skill continues).

### If this is a user one-off

Stop after shared understanding unless the user asks for the next step (for an authorized build, route to `/task` carrying settled decisions and test refusals).
