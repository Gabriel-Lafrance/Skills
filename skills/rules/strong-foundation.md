# Strong foundation

Cite key: `quality:strong-foundation`.

Design for change: the next variant adds one collaborator and one registration, callers untouched (open/closed). Start with a domain model, a small public API, and a **seam** on each **area of modularity**: whatever will vary or multiply (providers, backends, platforms, formats, protocols, rules, roles, states).

## Scale to the work

| Work | Foundation |
| --- | --- |
| New feature | Domain model, public API, a seam with one real implementation per confirmed area |
| Feature fitting a seam | Extend it and name it |
| Feature needing a missing seam | First a behavior-preserving refactor adds the seam, then the feature plugs in |
| Refactor | May add a seam a named upcoming change needs |
| Tweak, bug, chore | Keep the existing shape |

## Find the areas of modularity

Stop at the first answer: (1) the ticket's `## Areas of modularity` / `## Foundation` and settled decisions, (2) variants the ticket or PR names, (3) repo signals (sibling implementations, `switch` on a kind, domains that multiply). Ask only when an open area changes behavior, contracts, scope, or cost ([Asking the user](writing-style.md#asking-the-user)).

## Build it

- **Similar things share one abstraction** when they change for the same reason (DRY).
- **Invert dependencies** at the seam: the domain owns the interface, adapters implement it (ports and adapters).
- **Use settled patterns** that suit the need: the repo's first, then the ecosystem idiom, then a classic (strategy, adapter, state machine, registry, pipeline, event loop, entity-component).
- **Model states in types** (sum types, state machines), and compose rather than inherit.
