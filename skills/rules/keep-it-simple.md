# Keep it simple

Cite keys: `quality:keep-it-simple`, `quality:subtract-first`, `quality:light-to-read`.

Most result from least code and complexity (KISS), built only for the product you have (YAGNI). New concerns get their own folder ([`structure:folders`](code-structure.md#folders)); never create `utils`/`helpers` dumps. If maintaining it feels exhausting, reshape it.

## Before you add

- **Delete first (subtract first):** remove dead paths, redundant checks, and stubs on the touched path before adding; replace instead of adding beside. Unrelated debt stays a follow-up ([`structure:prior-mistakes`](code-structure.md#prior-mistakes)).
- **Spec minimum:** handle observed usage; add only required validators, guards, config, persistence, and retries.
- **Justify layers:** before adding a service, wrapper, queue, lock, or retry, name why local code fails or cite a confirmed area of modularity ([strong-foundation.md](strong-foundation.md)).
- **Minimize state & glue:** prefer locals -> fields -> module state; derive values instead of syncing copies; use plain functions over factories of factories.

## While you shape it

- **Keep call paths flat (light to read):** if tracing a value takes > 3 hops, flatten. Keep deep entries ([`structure:deep-public-surface`](code-structure.md#deep-public-surface)), inline one-caller pass-throughs, and require real translation or a confirmed seam for adapters.
- **Smallest coherent diff:** judge reader and change burden, not line count. Simple still means deep modules and one owner per domain rule.
