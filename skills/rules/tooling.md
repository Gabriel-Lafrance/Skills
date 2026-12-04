# Tooling

Follow existing repo linter/formatter configs; never overwrite them without asking, and run lint/format only on touched files when requested or required.

## Harness-first discovery

Before using a hand-built script (`curl`, ad-hoc Playwright, `open`, scraped CLI):
1. Search listed tools, deferred tools, MCP servers, and skills for a direct match (browser, preview, PR, CI, logs, DB, tickets, threads, secrets).
2. Use the most direct tool; fall back only with a named gap (missing tool, unsupported op, error, permission boundary).
3. Honor explicit user tool choices and access limits; never bypass a denial or drop repo-owned Playwright E2E/CI.

For browser work, use the harness preview/browser tool (in T3 Code: [t3-code.md](t3-code.md#browser-and-preview)). Public source research uses fetch/search, not a browser. Web startup/preview debugging follows [dev-server-logs.md](dev-server-logs.md).

## Verify terminals first

`quality:verify-terminals-first`. Read existing terminals before starting duplicate processes or checks. Convex repos also follow [convex.md](convex.md#terminals).

1. Read running backend/frontend terminal output for push success, compile errors, HMR, and runtime stacks.
2. If silent or missing, say so, then ask or start the minimal command once.

Never stop/restart processes you did not start (`pkill -f`), or reset/stash files you do not own. Re-read shared files before editing in a shared worktree.

By default, read terminals instead of running redundant backend MCP/CLI checks, duplicate dev servers, or unrelated full suites after every slice. Use MCP/deeper checks only when terminals show an undiagnosable error, the user asked, `/verification` needs them, or no backend terminal exists. Cite the terminal file and output directly.
