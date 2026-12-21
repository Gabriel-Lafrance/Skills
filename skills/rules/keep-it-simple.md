# Keep it simple

Cite keys: `quality:keep-it-simple`, `quality:subtract-first`, `quality:light-to-read`.

KISS and YAGNI: the least code and state that solves the real problem. Every reader pays for complexity.

## Before you add

- **Subtract first:** delete dead paths and replace rather than append; unrelated debt is a follow-up ([`structure:prior-mistakes`](code-structure.md#prior-mistakes)).
- **Reuse first:** the repo's module, then the standard library, then a settled dependency, then new code.
- **Layers pay rent:** each boundary, queue, cache, lock, or retry answers a named need or a confirmed [area of modularity](strong-foundation.md#find-the-areas-of-modularity).
- **Single source of truth:** derive values instead of syncing copies; prefer locals, then fields, then global state.

## While you shape it

- **Domain names:** shared logic lives with the concern that owns it, never in `utils`/`helpers` ([folders](code-structure.md#folders)).
- **Light to read:** flat call paths, explicit data flow, pure functions where they fit.
- **Smallest coherent diff:** judged by reader burden, not line count. Simple still means deep modules and one owner per domain rule.
