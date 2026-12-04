# Principles

Adapted in part from poteto's [pstack](https://github.com/backnotprop/pstack) (MIT).

## How to use

When a principle changes a decision, name the cite form and the decision it changed: "Prove it works (real artifact): the checkout check is two POST requests with the same retry key against the Stripe digital twin plus the saved artifact, not a green typecheck." Cite form: [Plain language](writing-style.md#plain-language).

## Vocabulary

| Cite in chat | One-line rule | Open when | Detail |
| --- | --- | --- | --- |
| **Prove it works** (real artifact) | Proving it works is the bottleneck. Prefer headless E2E through a programmatic interface with digital twins and a verifiable, repeatable artifact; suspect the observation first on failure and script deterministic checks. | About to call work done | [Verification scope](execution.md#verification-scope); [verification](../verification/SKILL.md); [testing.md](testing.md). |
| **Test behavior, not implementation** (two-edit test) | Never write unit tests after code. Kept tests fail when observable behavior breaks and pass when internals change; external/digital-twin calls are behavior, internal helpers are not. | About to write, propose, or judge a test | [testing.md](testing.md#no-tautological-tests); [no-unrequested-tests.md](no-unrequested-tests.md). |
| **Match proof to risk** (risk-based verification) | Check affected behavior and dependencies; broaden for shared risk, explicit requests, or mandatory repository requirements. A small diff is not evidence of low risk. | About to choose checks or reuse evidence | [Verification scope](execution.md#verification-scope); [Git sync only](execution.md#git-sync-only). |
| **Fix the root cause** (repro first) | Reproduce the failure, then fix the cause, not the symptom. | About to fix a bug, or the same failure returned | This row |
| **Sequence the work** (verifiable units) | Split into units you can verify before the next one starts. The active execution skill owns the build. | About to plan more than one step | [Slice split](../task/reference.md#slice-split) |
| **Fail fast** (Fail Fast) | Reject bad input at the boundary. Inside, trust the type. | About to add a check, a cast, or a parse | [Fail fast](code-quality.md#fail-fast) |
| **Types tell the truth** (make illegal states unrepresentable) | The type cannot hold an illegal combination. | About to add an optional, an `any`, or a cast | [Types tell the truth](code-quality.md#types-tell-the-truth) |
| **Keep judgment in the main context** (main context) | Keep the decision in this chat. Hand the search, the large read, and the noisy log to a subagent. | About to search, read a large file, or bulk-edit | [main-context.md](main-context.md) |
| **Encode the lesson** (in the structure) | A repeated mistake becomes a lint, an accepted test, or a type. Another paragraph does not hold it. | About to add a warning for a mistake the tools can catch | [testing.md](testing.md) for an accepted regression. Types: [Types tell the truth](code-quality.md#types-tell-the-truth). |
| **Attack the premise** (same gate, new approach) | When the same gate fails after repeated fixes, question the approach instead of patching the same idea. | Repeated fixes have failed the same gate | This row |
| **Keep this simple** (KISS) | Least code for the result. Subtract first. Light to read. | About to add a file, layer, or abstraction | [keep-it-simple.md](keep-it-simple.md) |
| **Strong foundation** (model the domain) | Model the domain. A seam only where the next variant would otherwise be a rewrite. | About to grill, plan, or build a Feature | [strong-foundation.md](strong-foundation.md) |

Other named checks (keep jobs apart, one altitude, and the rest): [code-quality.md](code-quality.md#named-principles).
