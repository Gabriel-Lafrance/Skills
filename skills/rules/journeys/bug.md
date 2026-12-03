# Journey: a bug

**The user says:** "A customer got charged twice at checkout."
**Comes after:** [a new Feature on a strong foundation](new-feature.md), whose Rule 1 says a retry with the same key never charges twice.

```mermaid
flowchart LR
  ask[User reports a double charge] --> investigate[Investigate in chat]
  investigate --> handoff[User asks for the fix]
  handoff --> build[task]
  build --> review[review]
  review --> ship[shipping.md]
```

## 1. Route

The user reports a problem and asks for no fix yet, so investigate in chat with no skill, as `AGENTS.md` routes it. A report that says "fix it" goes straight to `task`.

## 2. Analyze

The answer carries a diagram of the charge path and a seed for the build:

- `billing.makeUserPay` honors a retry key, and its accepted test is green.
- `use-checkout.ts` creates a new retry key on every click, so a double click sends two keys. The rule holds at the service, and the caller defeats it.

The user asks for the fix.

## 3. Build

`task` runs with the investigation as context.

1. **Grill.** Kind is Bug, so no new seam and no areas of modularity question ([Scale to the work](../strong-foundation.md#scale-to-the-work)). The fix belongs where the key is made: one key per order, created when the order is created. The rejected rival is disabling the Pay button, which is only UI feedback ([Authority](../code-structure.md#authority)).
2. **Test.** Because the bug is in the client checkout submit path (the server already honors a fixed retry key), `/verification` drives a UI E2E double-click through checkout against the Stripe digital twin with a repeatable artifact and proposes one E2E test: double-clicking checkout for one order creates one charge in the twin log. The user replies `tests 1`, and `/verification` writes it and confirms it fails on the pre-fix code.

## 4. Review and ship

`/review` checks safe to retry (Idempotency): a double submit must not duplicate the charge. Missing, it is a blocker. When the user replies `ship` to the [ship offer](../../task/reference.md#ship-offer): branch `bug/IN-61-fix-double-charge`, then the PR title and body for approval.

[Verification scope](../execution.md#verification-scope) starts with the reproduced client double-submit path against the Stripe digital twin, the accepted E2E regression, and relevant existing payment tests and lint/type checks. Money and retry behavior are touched, so inspect shared callers and broaden to relevant E2E checks.

## If a step is skipped

- No investigation: the agent disables the button, and a slow network still double-charges.
