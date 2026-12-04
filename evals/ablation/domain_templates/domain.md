# Domain invariants

Irreducible product and backend invariants not fully encoded by lints or types.

## Monitoring and locking (INV-5)

- Monitoring is shared per canonical `marketGroups` row, never duplicated per user.
- Every monitoring state transition increments `scheduleRevision` and clears `nextCheckAt` when leaving `"active"`, so stale scheduled wakeups cannot publish or unlock a paused/resolved group.
- Read queries never mutate state, start work, or reserve usage.
- Ended groups (`closed`, `resolved`, `aborted`) keep `monitoringState: "resolved"` and reject pause/resume commands with `Closed`.

## Commands, authorization, and audit

- Public mutations enforce identity and role checks (`AdminAccessRequired` for admin curation commands) at the backend boundary.
- Mutating admin commands run through `Commands.executeIdempotent` so the exact `(actor, command, requestKey, argumentsJson)` replays idempotently while reusing `requestKey` with different arguments rejects with `RequestKeyConflict`.
- Admin state transitions write structured entries to `productAuditLogs`.

## Billing and usage

- Each distinct explicit requester commits at most one usage unit, and only upon successful publication.
- Telemetry or observability failures never break billing or core mutations.

## Cross-venue settlement and resolution

- A `marketGroups` row can span multiple venues (Polymarket and Kalshi).
- Kalshi settles on `finalized` (`yes`/`no`); Polymarket settles on `closed` with `umaResolutionStatus: "resolved"` and a 1/0 price vector.
- Cross-venue agreement is required to resolve a multi-venue group; if venues disagree on resolution, the group aborts (`venue_disagreement`) rather than picking one venue.

## Localization

- Public site serves English unprefixed and Quebec French under `/fr` (`PublicLocale = "en" | "fr"`).
- Client components read locale via `useLocale()` and typed bundles via `getPublicMessages(locale)` in `src/features/i18n/`.
- Write natural Quebec French (idiomatic phrasing, not literal English calques).
