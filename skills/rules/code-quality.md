# Code quality

Cite keys: `quality:` + heading/rule. Applies with [code-structure.md](code-structure.md). UI: [user-experience.md](user-experience.md#react-and-ui). Syntax, style, naming, console, and import checks belong in linters.

## Checklist

- [ ] `quality:keep-it-simple` ([keep-it-simple.md](keep-it-simple.md)) and `quality:strong-foundation` ([strong-foundation.md](strong-foundation.md))
- [ ] `quality:fail-fast`, `quality:types-tell-the-truth`, `quality:safe-to-retry`, `quality:subtract-first`, `quality:reuse-env`, `quality:no-dead-code`
- [ ] `quality:verify-terminals-first` ([tooling.md](tooling.md#verify-terminals-first)) and [code-structure.md](code-structure.md)

## Named principles

- **Keep jobs apart (SoC):** separate UI, domain, and I/O modules.
- **One altitude (SLAP):** coordinate or do detail work, not both.
- **Light to read (Minimize reader load):** few layers, no hidden state ([keep-it-simple.md](keep-it-simple.md#while-you-shape-it)).
- **Read or write, not both (CQS):** mutate state or return data, never both.
- **Fail fast (Fail Fast):** validate at boundaries; trust types inside.
- **Subtract first (Subtract before you add):** delete dead weight before adding ([keep-it-simple.md](keep-it-simple.md#before-you-add)).
- **Leave it cleaner (Boy Scout Rule):** touched files end cleaner, behavior unchanged.
- **Related together (Cohesion / Law of Demeter):** colocate what changes together; avoid `a.b.c` chains.
- **Safe to retry (Idempotency):** rerun/resume reaches the same state; key side effects first.
- **Explicit flow (PoLA):** visible control flow, honest names, no surprising side effects.
- **Trust the server (Never trust the client):** enforce auth, ownership, money, and permissions on server writes.
- **Types tell the truth (Make illegal states unrepresentable):** no contradictory bags, `any`, or unsafe `as` casts.

### Fail fast

At boundaries (requests, env, external APIs, DB rows), validate, parse into a domain type, and throw. Inside, trust the type and drop redundant checks. Keep domain logic pure and free of transport/SDK types.

### Types tell the truth

- Model mutually exclusive states as discriminated unions (`{ kind: "open" } | { kind: "done"; at: Date }`), never contradictory booleans/optionals.
- Exhaustive `switch` (`never` default); brand distinct IDs; derive from existing schemas (Convex, OpenAPI).
- Parse untyped external data instead of `as` casts; use `switch`, `Map`, or `Object.hasOwn` for dynamic key lookups.

## Mechanical rules

Syntax, formatting, import sorting, console bans, and complexity caps belong in linters (oxlint/ESLint/TS/Knip). Where uncovered: guard clauses and complexity <= 6 ([static-checks.md](../review/static-checks.md#cyclomatic-complexity-cap-of-6)), DRY, delete dead code ([Knip](../review/static-checks.md#knip-no-dead-code)), throw at boundaries (no Result bags unless stack-required), OOP depth <= 2, update names on rename. Convex: [convex.md](convex.md#naming-and-files).

## Cohesive exports

Limit responsibilities per file, not export count; export related operations/types, keep collaborators private, split when owners differ ([code-structure.md](code-structure.md#responsibility-boundaries)).

## Reuse env vars

Before adding/reading an env var: list existing vars (`.env*`, `process.env`/`import.meta.env`, `convex env list`/`vercel env ls`), match by job/value, and map library names in code (`process.env.SITE_URL`). Add a new name only if none exists.
