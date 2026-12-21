# Keep judgment in the main context

## Rule

Keep decisions, user communication, and judgment in the main context. Delegate when a piece is separable and big enough to repay a child's cold start: broad searches, large reads, noisy logs, bulk mechanical edits (in parallel when independent). Ask for short cited results and verify before passing conclusions on.

Work directly for a known short path, a few files, or when no subagent tool exists (use narrow reads). Every child re-reads its context, so spawn none to re-check your own small work; review and verification gates that a skill names still apply. For an unrelated, small, non-overlapping **steer**, hand it to a background subagent with rules and a short return contract, note the handoff in one line, and report its files separately.

## Subagent roles

`explorer` (find), `analyzer` (judge causes and tradeoffs), `implementer` (non-UI slice), `designer` (UI slice), `reviewer` (diff against contract), `tester` (accepted tests and checks), `decider` (reversible choice in a handed-off run). Roles never override skill ownership, test consent, gate order, or independence.

## Model and effort selection

Only [task affinity](#task-affinity) pins a model; other roles use the user's model, else the session model. Effort follows difficulty: low for lookups and mechanical edits, medium for ordinary implementation, high for uncertain causes or architecture, `xhigh` only with a stated reason and stop condition. **Never run a subagent at `max` or above (`ultra`, `persistent`, `ultrathink`, `ultracode`).** Set effort explicitly, not through wording such as "think harder"; levels differ per model, so re-check them when a release changes. Escalate one step on concrete evidence; a model change needs the user.

### Task affinity

| Job | Model and effort |
| --- | --- |
| Every `reviewer` role and `/review-loop` | Sol 6.2 at `xhigh` |
| [Council challenger](../council/challenger.md) | Astra 6.3 at `xhigh` |
| Browser or computer use, parent-steered | Sol 6.2 at `xhigh` |
| `decider` | Fable 5.2 at `high` |

User choice wins. Match exact release and effort in the live catalog; if unavailable, report rather than substituting.

### Apply and verify controls

Pass explicit model and effort, record the choice (role, model, effort, reason), and verify what actually ran; report substitutions and relaunch a child on the wrong model. T3 Code: [t3-code.md](t3-code.md#delegation).

## Delegation lifecycle

One owner per task/review scope. A brief states the goal, why, and done when (not a step script), plus fixed revision/diff, rules, authority, and return contract ([execution handoffs](execution.md#handoffs-and-evidence)). Delegated children and steers never commit, push, open or update PRs, merge, or delegate further; shipping and PR watches stay with the [parent](pr-lifecycle.md#authority-and-ownership). Use supported worktree isolation, never shell checkouts. Follow returned next instructions (no polling/sleeps). Reconcile an uncertain or timed-out task creation against existing child tasks or threads before retrying so duplicate children are not spawned. Cancel and verify before replacing a reviewer; never edit a reviewer's diff mid-run.
