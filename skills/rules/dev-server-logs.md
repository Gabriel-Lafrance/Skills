# Accessible development-server logs

Use the repo's dev orchestration and [harness-first discovery](tooling.md#harness-first-discovery). Add no logging dependency or public log endpoint, and never assume permission to start services.

## Startup and capture

Reuse running services, terminals, and logs; never restart a running server just to capture older output. Start only the services needed. For authorized startups, capture both stdout and stderr from launch (via orchestrator logs or minimal redirection) into a user-local temp dir outside Git/public dirs, labeled by service (`[web]`, `[api]`). Never log full env dumps or credentials; redact secrets before showing output.

## Viewer choice

Prefer native harness terminal/log tools first. If a visible log-only viewer is needed, detect the actual platform's installed terminal (Windows Terminal/PowerShell, macOS terminal app, Linux terminal emulator) and pass properly quoted paths without assuming `osascript`, `tmux`, or a desktop session on remote/headless hosts.

Always provide an exact copyable follow command with the real absolute path and host:
- PowerShell: `Get-Content -LiteralPath $taskLogPath -Tail 200 -Wait`
- POSIX: `tail -n 200 -f "$task_log_path"`

## Evidence and lifecycle

Read a recent sample from the actual log path to verify service identity, freshness, and stderr capture; report any visibility uncertainty. Closing a log-only viewer leaves services running; stop only services you own per orchestrator cleanup. Leave log paths, follow commands, and process ownership in the handoff. Readable logs are debugging evidence, not verification.
