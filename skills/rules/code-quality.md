# Code quality

Cite keys: `quality:` + name. Applies to every language and target, with [code-structure.md](code-structure.md). Write idiomatic code for the stack at hand; formatting, naming, and import rules belong in its linters. UI code also follows [user-experience.md](user-experience.md#react-and-ui).

## Checklist

- [ ] `quality:keep-it-simple` ([keep-it-simple.md](keep-it-simple.md)) and `quality:strong-foundation` ([strong-foundation.md](strong-foundation.md))
- [ ] `quality:fail-fast`, `quality:types-tell-the-truth`, `quality:safe-to-retry`, `quality:owned-resources`, `quality:trust-boundary`
- [ ] `quality:subtract-first`, `quality:reuse-env`, `quality:no-dead-code`, `quality:honest-names`
- [ ] `quality:verify-terminals-first` ([tooling.md](tooling.md#verify-terminals-first)) and the [structure checklist](code-structure.md#checklist)

## Named principles

- **SOLID:** one reason to change, extend through seams, substitutable implementations, narrow interfaces, depend on abstractions.
- **One abstraction for similar things (DRY).**
- **Settled patterns first:** reuse what the repo or ecosystem already decided, when it suits the need.
- **Keep jobs apart (SoC):** a pure domain core; I/O and presentation at the edges.
- **One altitude (SLAP):** a function coordinates or does detail work.
- **High cohesion, low coupling (Law of Demeter).**
- **Read or write, not both (CQS).**
- **Explicit flow (PoLA):** visible control flow, honest names, unsurprising effects.
- **Safe to retry (Idempotency):** rerun or resume reaches the same state.
- **Owned resources (RAII):** memory, handles, locks, and tasks have one owner and a deterministic release; synchronize shared state and bound queues.
- **Trust boundary (least privilege):** the owner of the data enforces access ([Authority](code-structure.md#authority)).
- **Root cause (repro first):** reproduce, then fix the cause.
- **Attack the premise:** when one check keeps failing, change the approach.
- **Encode the lesson:** turn a repeated mistake into a type, lint, or check.
- **Leave it cleaner (Boy Scout rule):** touched code ends better, behavior unchanged.

### Fail fast

Parse, don't validate: at each boundary (network, file, IPC, FFI, CLI, env, device, database) turn input into a domain type or fail in the language's error idiom. Inside, trust the type.

### Types tell the truth

Make illegal states unrepresentable: sum types, exhaustive matching, distinct ID types, types derived from schemas. Justify every escape hatch (`any`, unsafe casts, `unsafe` blocks).

## Mechanical caps

Where linters leave a gap: guard clauses, cyclomatic complexity <= 6 ([static-checks.md](../review/static-checks.md#cyclomatic-complexity-cap-of-6)), inheritance depth <= 2, no [dead code](../review/static-checks.md#dead-code), names updated on rename, idiomatic errors (`quality:idiomatic-errors`). Convex: [convex.md](convex.md#naming-and-files).

## Reuse env vars

Before adding an env var or config key, search what exists (`.env*`, config files, code reads, platform settings) and reuse the one with the same job.
