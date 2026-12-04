# Strong foundation

Cite key: `quality:strong-foundation`.

Build a Feature's first iteration so the next variant adds one collaborator plus one registration without rewriting callers: a domain model, service public API, and a **seam** (named extension point) on each confirmed **area of modularity** (providers, channels, rules, roles, formats, tenants, states). Code inside follows [keep-it-simple.md](keep-it-simple.md).

## Scale to the work

| Work | Foundation |
| --- | --- |
| New Feature | Domain model, service public API, seam + one real impl per confirmed area |
| Feature fitting existing seam | Extend seam (one collaborator + registration); name the seam |
| Feature needing a missing seam | Split: behavior-preserving Refactor adds seam, then Feature plugs in |
| Refactor | May add a seam needed by a named upcoming change |
| Tweak, Bug, Chore | Keep existing shape unless the grill named an area of modularity |

## Find the areas of modularity

Check in order and stop at the first answer: (1) ticket's `## Areas of modularity`/`## Foundation` and settled decisions, (2) ticket/PR naming providers or planned variants, (3) repo signals (provider folders, sibling strategies, `if`/`switch` on provider/type, domains that multiply). Ask only if an unresolved area materially changes behavior, contracts, scope, or cost ([Asking the user](writing-style.md#asking-the-user)). Add a seam only on a confirmed, non-rejected area.

## Build it

- Put the seam (interface, strategy slot, adapter, registry, state machine) in the first design for each confirmed area, backed by **one real implementation**.
- Model domain states in structures (discriminated unions, state machines, registries), not growing `if` chains or synced booleans.
- Named patterns (Strategy, Adapter, Facade, State) fit confirmed areas; reject interface theater (factories of factories, empty base classes, class trees > 2, unconfirmed seams).
