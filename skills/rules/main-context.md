# Keep judgment in the main context

## Rule

Keep decisions, user communication, and judgment in the main context. Delegate by default: searches, large reads, noisy logs, and bulk mechanical edits (in parallel when independent). Ask for short cited results and verify before passing conclusions on.

Work directly only for a known short path, a one-line edit, or when no subagent tool exists (use narrow reads). For an unrelated, small, non-overlapping **steer**, hand it to a background subagent with rules and a short return contract, note the handoff in one line, and report its files separately.

## Selective navigation

Start from domain terms, known entry points, ticket pointers, or changed paths. Inspect public signatures and callers before loading implementations, then read owning code/schemas/tests to verify. Never load whole-repo maps or build indexes for small tasks.

## Subagent roles

| Role | Bounded job |
| --- | --- |
| `explorer` | Locate sources, paths, symbols, and facts; return short cited hits. |
| `analyzer` | Judge causes, impact, tradeoffs, or conflicting evidence. |
| `implementer` | Change a bounded non-UI slice against the settled contract. |
| `designer` | Implement UI within the settled contract and design rules. |
| `reviewer` | Check a diff against contract and standards; return evidenced findings. |
| `tester` | Write only [accepted tests](no-unrequested-tests.md#accepted-means) or run selected checks. |
| `decider` | Pick an option for a reversible choice in a handed-off run. |

Roles never override skill ownership, test consent, gate order, or independence.

## Model and effort selection

Only [task affinity](#task-affinity) pins a model. Other roles use the user's model (else session model); the tier sets effort. Use live catalog capabilities; never invent rankings or claim unknown costs.

| Tier | Job | Starting effort |
| --- | --- | --- |
| Routine | Bounded lookup, search, extraction, mechanical edit, known command | Low / lowest supported |
| Standard | Bounded inference, ordinary implementation, accepted test design | Medium |
| Complex | Conflicting sources, uncertain root cause, difficult architecture | High (name uncertainty) |
| Exceptional | Demonstrably hard unresolved problem | Strongest allowed (`xhigh`) with justification and stop condition |

**Never run a subagent at `max` effort.** If parent is `max`, set child effort lower explicitly. Split routine gathering from difficult synthesis. Escalate one step at a time with concrete evidence; model changes require user decision.

### Task affinity

| Job | Model and effort |
| --- | --- |
| Every `reviewer` role and `/review-loop` | Sol 6.2 at `xhigh` |
| [Council challenger](../council/challenger.md) | Astra 6.2 at `xhigh` |
| Browser or computer use, parent-steered | Sol 6.2 at `xhigh` |
| `decider` | Fable 5.2 at `xhigh` |

User choice wins. Match exact release and effort in the live catalog; if unavailable, report rather than substituting.

### Apply and verify controls

- Record one selection line per brief: role, tier, provider/model, effort, reason. Pass explicit model/effort args (never silently inherit high effort).
- Discover live spawn schema via [harness-first discovery](tooling.md#harness-first-discovery) (T3 Code: [t3-code.md](t3-code.md#delegation)).
- Verify returned provider/model/options; report substitutions or ignored controls. Cancel and relaunch a child on the wrong model.

## Delegation lifecycle

One owner per task/review scope. Briefs carry fixed revision/diff, rules, authority, and return contract ([execution handoffs](execution.md#handoffs-and-evidence)). Delegated children and steers never commit, push, open or update PRs, merge, or delegate further; shipping and PR watches stay with the [parent](pr-lifecycle.md#authority-and-ownership). Use supported worktree isolation, never shell checkouts. Follow returned next instructions (no polling/sleeps). Reconcile an uncertain or timed-out task creation against existing child tasks or threads before retrying so duplicate children are not spawned. Cancel and verify before replacing a reviewer; never edit a reviewer's diff mid-run.
