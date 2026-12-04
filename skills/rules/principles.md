# Principles

Cite as **plain (Classic)** ([Plain language](writing-style.md#plain-language)) when a principle changes a decision.

| Cite in chat | One-line rule | Detail |
| --- | --- | --- |
| **Prove it works** (real artifact) | Prefer headless E2E with digital twins and repeatable artifact. | [execution.md](execution.md#verification-scope), [testing.md](testing.md) |
| **Test behavior, not implementation** (two-edit test) | No post-hoc unit tests; kept tests survive refactors. | [testing.md](testing.md#no-tautological-tests) |
| **Match proof to risk** (risk-based verification) | Size checks to behavior, dependencies, and risk. | [execution.md](execution.md#verification-scope) |
| **Fix the root cause** (repro first) | Reproduce first, then fix the cause. | This row |
| **Sequence the work** (verifiable units) | Split into verifiable units before starting the next. | [Slice split](../task/reference.md#slice-split) |
| **Fail fast** (Fail Fast) | Validate at boundaries; trust types inside. | [Fail fast](code-quality.md#fail-fast) |
| **Types tell the truth** (make illegal states unrepresentable) | Types cannot hold illegal states. | [code-quality.md](code-quality.md#types-tell-the-truth) |
| **Keep judgment in the main context** (main context) | Keep decisions in chat; delegate searches and logs. | [main-context.md](main-context.md) |
| **Encode the lesson** (in the structure) | Turn repeated mistakes into lints, types, or tests. | [code-quality.md](code-quality.md#types-tell-the-truth) |
| **Attack the premise** (same gate, new approach) | After repeated failures on one gate, rethink. | This row |
| **Keep this simple** (KISS) | Least code for the result; subtract first; light to read. | [keep-it-simple.md](keep-it-simple.md) |
| **Strong foundation** (model the domain) | Model the domain; seams only where variants multiply. | [strong-foundation.md](strong-foundation.md) |

Other code principles: [code-quality.md](code-quality.md#named-principles).
