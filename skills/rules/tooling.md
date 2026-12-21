# Tooling

Follow the repo's build, lint, and format configs; ask before changing them, and format only touched files.

## Tools

Honor the user's tool choices and access limits; never work around a denial or drop the repo's own E2E or CI. Browser work uses the harness preview tool (T3 Code: [t3-code.md](t3-code.md#browser-and-preview)).

## Verify terminals first

`quality:verify-terminals-first`. Read running build, dev, and test output before starting a duplicate; if it is silent or missing, say so and start the minimal command once. Stop only processes you started, and leave others' files alone. Convex: [convex.md](convex.md#terminals).

For a long-running process you start, capture stdout and stderr to a log outside the repo, redact secrets, and hand off the path and follow command.
