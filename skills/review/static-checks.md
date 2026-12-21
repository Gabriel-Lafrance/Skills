# Static checks

Report what ran and its output.

## Dead code

Inspect changed exports, dependencies, and reachability first. Run the stack's existing tool (Knip for JS/TS, `vulture`, `staticcheck`, compiler warnings). For Knip, run the script (scoped if adequate, full for broad dependency changes). If absent, inspect the import graph and disclose the gap; never install a new checker silently. Clean = exit 0 with no issues; fix findings instead of adding ignores.

## Cyclomatic complexity (cap of 6)

1. If repo ESLint already caps `complexity <= 6`, run it on changed files.
2. Else if local ESLint is installed, run `./node_modules/.bin/eslint --rule '{"complexity":["error",6]}' <changed files>` (or count McCabe paths by hand if unconfigured/unparseable, disclosing the gap).
3. Report only added/changed functions above 6; fix by extracting a named helper. For other languages, use native tools (`vulture`/`radon`, `staticcheck`/`gocyclo`) or count by hand.
