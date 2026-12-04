# Planning

Before planning non-trivial work (chat or plan tool), apply [Plain language](writing-style.md#plain-language), [Asking the user](writing-style.md#asking-the-user), [code-quality.md](code-quality.md#checklist), and [code-structure.md](code-structure.md#checklist).

## Plans: grill first

1. Hold the final plan until material decisions are settled; call a plan tool only after step 4.
2. Research repo facts and reuse settled decisions; separate implementer choices from consequential tradeoffs ([grill-me/doctrine.md](../grill-me/doctrine.md#what-to-discover)).
3. Send one **Questions-only** batch for unresolved user-owned choices and wait.
4. Incorporate answers with [answer pressure](../grill-me/doctrine.md#answer-pressure) and [readiness check](../grill-me/doctrine.md#readiness-check), then post a separate **Locked in (tell me if this is wrong)** message (or reuse a current lock).
5. Produce the plan with a high-level Mermaid **Change diagram** showing `### Before` and `### After` (same node IDs).

Trivial asks skip the grill; honor explicit requests to skip under [pause, defer, and stop](../grill-me/doctrine.md#pause-defer-and-stop), keeping assumptions explicit. Reuse chat or [whole-stack](../task/doctrine.md#whole-stack-ticket-handoff) decisions.

## Execution context

Skills are stateless; keep run state in chat. Never create `.agents/temp/` or status/plan files unless asked. Repeatable E2E proof artifacts live outside the repo ([verification evidence](../verification/doctrine.md#evidence)).

### Authority

Resolves task context (never overrides governing rules):
1. Current user request and settled chat decisions
2. Named ticket, PR, and comments
3. Git branch, diff, commits, and repo code
4. Repo rules and committed docs
5. User-requested artifact at supplied path

Decisions, waivers, invariants, and promotions come only from the user. Establish context once on start/resume (`Outcome`, `Done when`, `Non-goals`, `Ticket/PR`, `Fixed point`, `Lane`, `Phase`, `Next`, `Locked decisions`, `Rules`, `Tests`, `Slices`, `Fix backlog`), avoiding unchanged recaps ([Working output](writing-style.md#working-output)). Ticket diagrams: [plan-diagrams](../write-ticket/reference.md#plan-diagrams).

## Nested capabilities

The parent owns session state, decisions, and dispatch. Nested `/grill-me`, `/review`, or investigations take a bounded question, settled decisions, evidence, and stop condition, returning only evidence, decision updates, gaps, and source pointers (Found / Inferred / Unknown). Settled intent and [test decisions](no-unrequested-tests.md#accepted-means) survive handoffs ([execution.md](execution.md#handoffs-and-evidence)).

### Optional persistence

Save an investigation, plan, ADR, or summary only when asked at an approved path.
