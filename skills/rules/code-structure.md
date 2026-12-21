# Code structure

Cite keys: `structure:` + name. Keep existing structure for typos and renames. Convex repos also apply [convex.md](convex.md).

## Checklist

- [ ] `structure:services`: each domain concern has one owner, used only through its public API
- [ ] `structure:deep-public-surface`: callers need no call-order or edge-case knowledge
- [ ] `structure:responsibility-boundaries`: files own coherent jobs, findable by domain name
- [ ] `structure:prior-mistakes`: required moves done, optional ones recorded, no debt copied
- [ ] `structure:folders`: a new concern lives in its own folder, package, or module
- [ ] `structure:authority`: the owner of the data enforces identity, ownership, money, and permissions
- [ ] `structure:cheap-reads`: hot paths stay bounded and deterministic

## Services

A **service** (module, package, crate, system) owns one domain concern behind a small public API with domain verbs. SDKs, storage, drivers, and adapters stay private behind it.

## Deep public surface

Prefer deep modules: one small entry hiding orchestration, parsing, and edge cases in private collaborators.

## Responsibility boundaries

Find the existing owner before adding a file. Extract for a distinct responsibility, dependency boundary, lifecycle, or variation, not for size. Keep tightly coupled steps together, and tests and assets beside their owner.

## Prior mistakes

A wrong existing layout is debt, not a template. Move it when the goal or a finding requires it (relocate, rewire callers, delete the old path); otherwise record a follow-up.

## Folders

Follow the language's and framework's layout conventions. A new concern gets its own owning home (public entry, collaborators, at most one nested level) before its files; never a `utils` or `helpers` dump.

## Cheap reads

Compute on write and read the stored value; index, paginate, stream, or batch whatever grows. Keep queries and core logic deterministic by passing in time, randomness, and I/O.

## Authority

Callers, clients, and UI are untrusted: the side that owns the data checks every write (request handler, IPC or FFI entry, privileged process).
- **Identity:** resolve the caller or fail.
- **Ownership / tenant:** prove it before reading, changing, or deleting; never accept a caller-supplied user or tenant id as proof.
- **Invariants:** update coupled facts in one atomic write.
- **Money / permissions:** only the owning service charges, refunds, or grants, from its own amounts and roles.

## Structure card

State before non-trivial coding: **Services**, **Moves**, **Entry & folders**, **Authority**, **Scalability**, **Foundation** ([strong-foundation.md](strong-foundation.md)).
