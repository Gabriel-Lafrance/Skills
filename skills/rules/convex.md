# Convex

Open when the repo has a `convex/` folder.

## Naming and files

- `convex/**` filenames use no `-` or `_` (`orders.ts`, `orderActions.ts`).
- Expose a small set of queries/mutations/actions per file; keep Stripe/auth logic in its owning file.
- One-file concern: `convex/<name>.ts`; multi-file moves to `convex/<name>/`. Never keep both.

## Queries, validators, deployments

- Use `.withIndex`, not `.filter` scans or `.collect()` reductions; paginate/aggregate growing tables.
- Use specific argument/return validators, never `v.any()`.
- Multiple worktrees need separate local deployments (`npx convex dev --local`) so shared pushes do not wipe indexes.

In review, `Date.now()` or randomness in queries and unbounded `.collect()` or `.filter` scans on growing tables are always reachable blockers.

## Terminals

Read a running `npx convex dev` terminal for push success before calling Convex MCP or redundant `npx convex`/codegen ([Verify terminals first](tooling.md#verify-terminals-first)). Cite terminal output directly.
