# Review examples

## Evidence-backed finding

```markdown
- **standards-billing-authority-checkout** · **standards** · **blocker**
  - **Where:** `checkout.ts` (`chargeOrder`)
  - **Rule:** Rule 4
  - **Trigger:** An authenticated caller submits an order that reaches the copied provider call.
  - **Evidence:** The new path bypasses `billing.makeUserPay`, where authorization and idempotency are enforced.
  - **Impact:** A charge can skip the authoritative safety checks.
  - **Fix:** Route this call through the existing billing authority.
```

This maps to **Fix now**. A one-call-site formatting extraction with no violated rule or defect is a **Follow-up**; a purely cosmetic local identifier tweak with no stale responsibility is an **Optional nit**.

## Named principle finding + principles sweep

```markdown
- **standards-keep-jobs-apart-checkout-stripe** · **standards** · **blocker**
  - **Where:** `features/checkout/use-checkout.ts` (`placeOrder`)
  - **Rule:** `quality:keep-jobs-apart` · `quality:related-together` · `quality:trust-the-server`
  - **Trigger:** Checkout feature calls Stripe directly on submit.
  - **Evidence:** Diff adds `stripe.checkout.sessions.create` inside the feature; `billing.makeUserPay` already owns Stripe.
  - **Impact:** Checkout now talks to Stripe instead of billing; the billing safety checks are skipped.
  - **Fix:** Call `billing.makeUserPay`; delete the feature-local Stripe path.

## Principles sweep
| Principle | Status | Note |
| --- | --- | --- |
| Keep jobs apart (SoC) | finding | `standards-keep-jobs-apart-checkout-stripe` |
| Leave it cleaner (Boy Scout Rule) | finding | same as keep-jobs-apart: copied wrong sibling |
| Related together (Cohesion / Law of Demeter) | finding | reaches Stripe instead of billing API |
| Safe to retry (Idempotency) | finding | bypasses billing retry safety |
| Trust the server (never trust the client) | finding | UI path skips the billing write lock |
| Types tell the truth (make illegal states unrepresentable) | none | no new public contract |
| <each other principle, one row each> | clear | |

## Architecture sweep
| Check | Status | Note |
| --- | --- | --- |
| Services / public API | finding | feature forks Stripe instead of `billing.makeUserPay` |
| Simple public surface | finding | callers now orchestrate checkout-session steps |
| One-job helpers (reuse, not copy) | finding | billing helper bypassed |
| Env var reuse (no synonym) | none | no new env |
| Folders / placement | clear | |
| Cheap reads (store on write) | none | no aggregate read |
| Indexes / no scan | none | |
| Pagination / no unbounded collect | none | |
| Deterministic queries | none | |
| Authority on the write | finding | Stripe called outside billing |
| Safe to retry writes | finding | billing retry safety skipped |
| Prior mistakes not copied | finding | copied checkout's old Stripe path |

## Correctness hunt
| Class | Status | Note |
| --- | --- | --- |
| Identity on public writes | none | not a new mutation |
| Ownership / tenant | none | |
| Client-only guard | finding | `standards-keep-jobs-apart-checkout-stripe` |
| Replay / double-submit | finding | bypasses billing idempotency |
| Race / lost update | none | |
| Un-awaited write | clear | |
| Swallowed error | clear | |
| Null / empty / off-by-one on the happy path | clear | |
| Cross-file stale caller | none | |
| Secrets in the diff | clear | |
```

A full Standards result that omits these tables, or marks every row `clear` without inspecting the diff, is incomplete.

## Honest names / stale path after rename

```markdown
- **standards-honest-names-payment-intent-path** · **standards** · **blocker**
  - **Where:** `features/checkout/checkout-total.ts` (`createCheckoutTotal`)
  - **Rule:** `quality:honest-names`
  - **Evidence:** Diff repurposes the module to create payment intents (new Stripe PaymentIntent calls, ticket language, symbol comments) but keeps the `checkout-total` path and `createCheckoutTotal` export; callers still import the old name.
  - **Impact:** Readers look in the wrong file; further edits keep landing under a lie.
  - **Fix:** Rename file + primary export/locals to the payment-intent names and update imports in the same change.
```

This is **Fix now**.

## New files dumped in a mixed parent

```markdown
- **standards-folders-orders-src-dump** · **standards** · **blocker**
  - **Where:** `src/useOrders.ts`, `src/OrderCard.tsx`
  - **Rule:** `structure:folders`
  - **Evidence:** Diff adds order hook and card as siblings of `src/page.tsx` with no owning folder. Structure card called for `src/orders/`.
  - **Impact:** The tree is already a mixed dump; the next order file will land in the same mess.
  - **Fix:** Create `src/orders/` (and `src/orders/components/` for the card); move the new files so no mixed siblings remain in `src/`.
```

This is **Fix now**.

## New env synonym for an existing job

```markdown
- **standards-reuse-env-frontend-url** · **standards** · **blocker**
  - **Where:** `.env.example` (`FRONTEND_URL`)
  - **Rule:** `quality:reuse-env`
  - **Evidence:** Diff adds `FRONTEND_URL` and `process.env.FRONTEND_URL`. `.env.example` already has `SITE_URL` for the public site URL.
  - **Impact:** Two names hold the same job; the next agent will keep inventing more.
  - **Fix:** Read `SITE_URL`. Delete `FRONTEND_URL`. If a library wants another name, map in code from `SITE_URL`.
```

This is **Fix now**.

## Missing identity on a public write

```markdown
- **standards-trust-the-server-charge-cart** · **standards** · **blocker**
  - **Where:** `convex/carts.ts` (`chargeCart`)
  - **Rule:** `quality:trust-the-server` · `structure:authority`
  - **Trigger:** Any client can call `chargeCart` with another user's `userId`.
  - **Evidence:** Diff adds a public mutation that inserts `payments` from `args.userId` with no `requireUser` or ownership check. The UI disables Pay for other users; the mutation does not.
  - **Impact:** A caller can charge or write another user's cart.
  - **Fix:** `requireUser` in the mutation; load the cart; reject if `cart.userId !== user._id`; take amount from stored cart state.
```

## Evidence versus speculation

**Finding:** A public mutation accepts `orderId` and reaches a write without checking ownership. The trigger, path walk, and impact support a smallest fix: enforce ownership at the mutation boundary.

**Not a finding:** “Wrap this local formatter in `try/catch`; it might throw.” No reachable invalid input, boundary, or unhandled failure is shown.

**Not a finding:** “Add retries and a queue for a provider outage.” The diff establishes neither a provider boundary nor a delivery requirement. Omit it until evidence shows that a direct guard is insufficient.

## Review modes

After a fix, `remediation` does not turn a valuable adjacent cleanup into a new full-review finding.

## Remediation handoff

Review returns `standards-billing-authority-checkout` with evidence to the
[active orchestrator](../rules/execution.md#remediation), which owns any investigation and the fix.

## Green test with a hidden failure

The ticket requires retrying `billing.makeUserPay(orderId)` without a second charge. The test calls that public entry twice, but its provider mock deduplicates on `orderId` even when the production caller omits the provider's idempotency key. The green assertion proves the mock's policy. Inspecting the caller and provider contract shows that production retries can charge twice.

Report the missing key and the test's suppressed failure mode with path evidence in a finding record. A faithful [digital twin](../rules/testing.md#digital-twins) mirroring the real provider's API contract would expose the regression without asserting private helper calls. A boundary substitute alone is no defect; one that preserves the relevant provider semantics may be appropriate.

## Test recommendation

```markdown
## Needs a test
- `billing.makeUserPay`: headless E2E through the checkout/billing endpoint against the Stripe digital twin to prove authorization and idempotency, with a repeatable artifact.
```
