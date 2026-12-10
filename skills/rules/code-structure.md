# Code structure

Cite keys: `structure:` + heading. Keep structure for typos/renames. Convex repos also apply [convex.md](convex.md).

## Checklist

- [ ] `structure:services`: no feature copies or reaches inside another service's domain
- [ ] `structure:deep-public-surface`: callers need no internal call-order or edge-case knowledge
- [ ] `structure:responsibility-boundaries`: files own coherent jobs, findable by domain name
- [ ] `structure:prior-mistakes`: required moves done, optional ones recorded, no debt copied
- [ ] `structure:folders`: new files live in their owning concern folder (entry, collaborators, <= 1 leaf)
- [ ] `structure:authority`: server enforces identity, ownership, tenant, money, and permissions on writes
- [ ] `structure:cheap-reads`: no hot read scans children for parent totals; queries are deterministic

## Services

A **service** owns one domain concern (auth, billing, notifications) behind a small public API with product verbs (`makeUserPay`, `requireUser`). Features import only the public API; SDKs, DB helpers, and adapters stay private. Reuse existing primitives; place new ones inside the owning service, never `utils/`.

## Deep public surface

Hide orchestration behind one deep entry (service module/class, React hook `useX` delegating domain work to services, or narrow pure function). Push parsers, adapters, and edge cases into private collaborators; reject shallow wrappers.

## Responsibility boundaries

Find the existing owner before adding a file. Extract for a distinct responsibility, dependency boundary, lifecycle, or confirmed variation (one consumer can justify a private collaborator; size alone never does). Keep tightly coupled steps together; reject one-function files, pass-throughs, and exporting internals for discoverability. Colocate relevant tests/assets with their owner; test consent stays under [no-unrequested-tests.md](no-unrequested-tests.md).

## Prior mistakes

Wrong existing layout (wrong folder, duplicated domain logic, rule-breaking sibling) is debt, not a template. Move when the goal or a named finding requires it (relocate, rewire callers, delete dead path); otherwise record a follow-up. Name preserved behavior and proof; prefer a clean move over copying debt.

## Folders

Create the owning folder before files for a new concern: `services/<concern>/` for shared domain APIs, `features/<slice>/` for UI/orchestration calling them. Inside: public entry, collaborators, at most one leaf (`components/`, `hooks/`). App Router: `page.tsx`/`layout.tsx`/`route.ts` stay in the route folder.

## Cheap reads

Compute on write, store the result, read the stored value:
- Update `total`, `count`, or summaries on the parent row/table in the **same mutation** as child writes; never scan children per render/query.
- Use indexed queries, paginate unbounded tables, and batch/denormalize to avoid N+1 lookups.
- Keep queries deterministic: no `Date.now()` for auth/expiry (persist status on write/schedule) and no external network calls. Validate public args/returns with specific schemas.

## Authority

The server enforces identity, ownership, money, and permissions; a disabled button is only UI feedback. Lock every service write (mutation, action, server handler):
- **Identity:** call the auth helper (`requireUser`/`getUserIdentity`) and fail if missing.
- **Ownership / tenant:** prove row ownership or tenant membership before read, patch, or delete; never trust client-sent `userId`/`orgId`.
- **Same-write invariants:** update coupled facts (row + aggregate, status + timestamp, ledger + side effect) in one mutation.
- **Money / permissions:** run charges, refunds, roles, and admin paths through the owning service; never trust client amounts or privilege flags.

## Structure card

State before non-trivial coding: **Services** (owns/calls/no-dup), **Moves**, **Entry & folders**, **Authority** (writes), **Scalability** (lists/counts), **Foundation** ([strong-foundation.md](strong-foundation.md)).
