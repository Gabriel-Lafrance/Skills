# Real-repo blinded A/B/C ablation harness

Empirically tests whether unstructured agent-facing instructions (`AGENTS.md`, `skills/`, architecture/design docs) improve real coding work once mechanically enforceable rules already live in lints, types, CI, and tests.

## Protocol

1. **Executable baseline:** All three conditions share the exact same executable files, TypeScript/Effect checks, Oxlint rules, Knip, and test suite. `B_domain` and `C_minimal` remove only `.md` docs (preserving executable scripts), `A_full` copies only `.md` files into `.claude/skills`, and `prepare` enforces exit-0 `bun run check` and `bun run knip` across all three arms before any run starts.
2. **Three clean single-commit snapshots differing only in unstructured text (recorded baseline tested against `Gabriel-Lafrance/Skills` revision `5c5e62a`):**
   - **A (`full`):** Full `Gabriel-Lafrance/Skills` markdown pack (`AGENTS.md` + `.claude/skills/**/*.md`) plus full untouched repository docs.
   - **B (`domain`):** Zero skills; lean root `AGENTS.md` plus irreducible domain-only docs (`docs/domain.md`, pruned `docs/design.md`).
   - **C (`minimal`):** Minimal root `AGENTS.md` only (~700 bytes), zero skills, zero extra architecture/design/verification docs.
3. **Isolation and partial leak detection:** Each replicate is exported via `git archive` into a fresh single-commit git repo (so `B_domain` and `C_minimal` never contain `A_full` git objects) with its own `TMPDIR`/`TMP`/`TEMP` directory, and runs using `claude -p --setting-sources project --strict-mcp-config --output-format stream-json --verbose --permission-mode bypassPermissions`. Transcript auditing provides partial detection of user-level skill/`CLAUDE.md`/MCP leakage (regex and command-verb inspection on recorded tool calls, not a kernel sandbox) plus exact file-open counts.
4. **Blinded grading:** Every replicate is scored out of 100 points:
   - **60 points automated:** codegen cleanliness (10), `bun run check` (15), existing tests (evaluated against untouched baseline `tests/**`, reporting candidate test edits separately) + `knip` (10), independent grader-owned probe/stress suite (25).
   - **40 points blinded separate-model judge:** `codex/gpt-6.2-sol` (`xhigh`) receives shuffled, anonymized `blind-NN` bundles containing only stripped code diffs (against `HEAD`) and automated check outputs (no branch names, SHAs, trial IDs, condition labels, root paths, doc/skill diffs, or candidate chat prose), verified by a mandatory post-redaction assertion.
5. **Pre-registered prune rule:** Drop the larger text set unless its median total score beats the smaller set by at least **+2.0 points** with **zero new automated probe or lint failures** (checked by per-arm `(task_id, check_id)` failure identity sets).

## Commands

```bash
python3 evals/ablation/runner.py prepare --apollo /path/to/apollo-predictions --skills "$PWD" --out /tmp/ablation-run
python3 evals/ablation/runner.py run --root /tmp/ablation-run --model claude-opus-5-5 --effort medium --concurrency 6
python3 evals/ablation/runner.py score --root /tmp/ablation-run
python3 evals/ablation/runner.py aggregate --root /tmp/ablation-run --judge-scores /tmp/ablation-run/judge_scores.json
```
