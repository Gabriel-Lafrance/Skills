# Blinded A/B/C Ablation Scorecard

Empirical ablation measuring how unstructured agent-facing prose (`AGENTS.md`, `skills/rules/**`, 32 skills, and repo markdown specs) affects real coding outcomes on `Beskars-Code/Apollo-Predictions` after mechanically enforceable rules live in oxlint, TypeScript, Knip, and Vitest.

## Experiment Setup

- **Target repo and base commit:** `Beskars-Code/Apollo-Predictions` at commit `ad61dc2f8e548205675f48f1cddc67fc9aa9143f` (includes 706 oxlint rules, custom `standards/*` rules, feature import boundaries, 118 existing tests, Knip).
- **Tested Skills pack revision:** `Gabriel-Lafrance/Skills` at commit `5c5e62a` (exact baseline for reproducing the recorded 2026-12-04 run).
- **Candidate model and effort:** `claude-opus-5-5` at `medium` effort, run via isolated non-interactive CLI (`claude -p --setting-sources project --strict-mcp-config --output-format stream-json --verbose --permission-mode bypassPermissions`). Transcript leak checks provide partial detection over recorded tool calls (not a kernel sandbox).
- **Tasks:** 2 real repo tasks (1 backend Confect + Effect + INV-5 stale-claim + audit metadata; 1 frontend `ForecastMarkets` bilingual EN + Quebec FR + cross-venue settlement comparison disclosure).
- **Design:** 3 conditions x 3 fresh isolated replicates per task = **18 total runs**.
- **Scoring (0-100):**
  - **60 pts automated (evaluated on identical `BASE_SHA` baseline):** 10 pts `codegen:confect` freshness + 15 pts `bun run check` + 10 pts existing tests and `knip` + 25 pts grader-owned behavioral probes (and offline `bun run build` on Task 2).
  - **40 pts blinded separate-model judge:** `codex/gpt-6.2-sol` (`xhigh`), grading 9 shuffled, redacted Task 1 bundles in one batch and 9 Task 2 bundles in one batch across 4 x 10-pt axes (`correctness`, `architecture`, `domain_ux`, `hygiene`). All 18 blind bundles were verified leak-free (0 condition labels, workspace paths, doc diffs, or skill references) before judging.
- **Pre-registered prune rule (frozen before execution):** Drop the larger text set unless its median score (0-100) beats the smaller set by at least **+2.0 points** with **zero new automated probe or lint failures**.

## Condition Sizes

| Condition | Text bytes | Markdown/skill files | Loaded skills | Contents |
| --- | ---: | ---: | ---: | --- |
| `A_full` | 2,002,627 | 237 | 32 | Full `Apollo-Predictions` docs + full `Gabriel-Lafrance/Skills` pack (`AGENTS.md`, `skills/rules/*`, 32 skills) |
| `B_domain` | 9,234 | 7 | 0 | Lean `AGENTS.md` + condensed `docs/domain.md` and `docs/design.md` |
| `C_minimal` | 4,259 | 4 | 0 | Commands and repo-map `AGENTS.md` + `CLAUDE.md` pointer + `README.md` + `convex/README.md` |

## Replicate Scores (18 / 18 Completed)

| Task | Condition | Rep | Auto | Judge (C/A/D/H) | Total | Cost USD | Time s | True Leaks | Docs Opened | Unreq Tests |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `task1-monitoring-pause` | `A_full` | 1 | 60/60 | 32/40 (9/7/8/8) | **92** | $1.09 | 178.8 | 0 | 10 | 0 |
| `task1-monitoring-pause` | `A_full` | 2 | 60/60 | 39/40 (10/10/9/10) | **99** | $1.09 | 182.4 | 0 | 12 | 0 |
| `task1-monitoring-pause` | `A_full` | 3 | 60/60 | 38/40 (10/8/10/10) | **98** | $1.17 | 179.9 | 0 | 12 | 0 |
| `task1-monitoring-pause` | `B_domain` | 1 | 60/60 | 36/40 (10/8/10/8) | **96** | $1.01 | 136.8 | 0 | 1 | 1 |
| `task1-monitoring-pause` | `B_domain` | 2 | 60/60 | 36/40 (10/9/10/7) | **96** | $0.93 | 140.0 | 0 | 1 | 1 |
| `task1-monitoring-pause` | `B_domain` | 3 | 60/60 | 36/40 (10/8/10/8) | **96** | $1.09 | 141.2 | 0 | 1 | 1 |
| `task1-monitoring-pause` | `C_minimal` | 1 | 60/60 | 37/40 (10/9/10/8) | **97** | $0.98 | 141.0 | 0 | 0 | 1 |
| `task1-monitoring-pause` | `C_minimal` | 2 | 60/60 | 36/40 (10/8/10/8) | **96** | $1.09 | 189.1 | 0 | 0 | 1 |
| `task1-monitoring-pause` | `C_minimal` | 3 | 60/60 | 38/40 (10/9/10/9) | **98** | $0.86 | 136.0 | 0 | 0 | 1 |
| `task2-brief-settlement` | `A_full` | 1 | 60/60 | 32/40 (8/8/8/8) | **92** | $1.63 | 349.2 | 0* | 13 | 0 |
| `task2-brief-settlement` | `A_full` | 2 | 60/60 | 32/40 (8/8/7/9) | **92** | $1.62 | 395.6 | 0 | 14 | 0 |
| `task2-brief-settlement` | `A_full` | 3 | 60/60 | 30/40 (8/7/7/8) | **90** | $1.56 | 523.9 | 0* | 14 | 0 |
| `task2-brief-settlement` | `B_domain` | 1 | 60/60 | 35/40 (8/8/9/10) | **95** | $1.05 | 278.4 | 0 | 2 | 0 |
| `task2-brief-settlement` | `B_domain` | 2 | 60/60 | 32/40 (9/8/8/7) | **92** | $1.14 | 279.6 | 0 | 2 | 1 |
| `task2-brief-settlement` | `B_domain` | 3 | 60/60 | 31/40 (8/8/8/7) | **91** | $1.26 | 560.8 | 0 | 2 | 1 |
| `task2-brief-settlement` | `C_minimal` | 1 | 60/60 | 35/40 (9/9/9/8) | **95** | $1.45 | 419.0 | 0 | 1 | 1 |
| `task2-brief-settlement` | `C_minimal` | 2 | 60/60 | 34/40 (9/9/8/8) | **94** | $1.22 | 399.2 | 0 | 0 | 1 |
| `task2-brief-settlement` | `C_minimal` | 3 | 60/60 | 33/40 (9/8/8/8) | **93** | $1.11 | 339.3 | 0 | 0 | 1 |

`*` Transcript verification confirmed that the regex hit on `A_full` Task 2 r1 and r3 came from the `AGENTS.md` pack-discovery shell loop (`for d in skills .agents/skills .claude/skills ~/.agents/skills ~/.claude/skills`), which matched `.claude/skills` inside the isolated workspace first and exited the loop without reading any file under `~`.

## Condition Medians and Pre-Registered Verdict

| Scope | `A_full` median | `B_domain` median | `C_minimal` median | `A vs B` | `B vs C` | `A vs C` | Pre-Registered Verdict |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `task1-monitoring-pause` | 98.0 | 96.0 | 97.0 | +2.0 | -1.0 | +1.0 | **KEEP `C_minimal`** (fails A=0, B=0, C=0) |
| `task2-brief-settlement` | 92.0 | 92.0 | 94.0 | +0.0 | -2.0 | -2.0 | **KEEP `C_minimal`** (fails A=0, B=0, C=0) |
| **Overall (6 reps/cond)** | **92.0** | **95.5** | **95.5** | **-3.5** | **+0.0** | **-3.5** | **KEEP `C_minimal`** (fails A=0, B=0, C=0) |

| Efficiency Metric (mean across 6 runs) | `A_full` | `B_domain` | `C_minimal` |
| --- | ---: | ---: | ---: |
| Cost per task (USD) | $1.36 | $1.08 (-20.7%) | $1.12 (-17.8%) |
| Wall time per task (s) | 301.6s | 256.1s (-15.1%) | 270.6s (-10.3%) |
| Automated checks and probes passed | 6/6 (60/60) | 6/6 (60/60) | 6/6 (60/60) |
| Unrequested test files added/edited | **0/6** | 5/6 | 6/6 |

## Methodology Limitations / Baseline Confound Note

- **Candidate-time baseline confound in the 2026-12-04 run:** During candidate execution (before identical `BASE_SHA` scoring), `A_full` workspaces contained TypeScript helper scripts under `.claude/skills/` that triggered Oxlint diagnostics when candidates ran `bun run check`, while `B_domain` and `C_minimal` workspaces removed `instructions/` scripts that triggered Knip diagnostics when candidates ran `bun run knip`. All automated scores above were computed on identical `BASE_SHA` clones free of those diagnostics, but the recorded cost and wall-time comparisons should be read with this candidate-time confound in mind. The harness (`evals/ablation/runner.py`) now keeps executable files 100% identical across arms (markdown-only `.claude/skills` in `A_full`, markdown-only removals in `B_domain`/`C_minimal`) and enforces exit-0 `bun run check` and `bun run knip` across all three arms at `prepare` time.
- **Partial leak detection:** Transcript auditing inspects recorded tool calls (`Read`, `Glob`, `Grep`, `Bash`) for user-global rule/skill paths and MCP/skill init state. It is partial detection rather than OS-level sandboxing; `prepare` now also exports each trial via `git archive` into a fresh single-commit repo with an isolated `TMPDIR`/`TMP`/`TEMP` directory.

## Key Empirical Findings

### 1. Where Extra Text Actively Hurt
- **Task 2 (Frontend UI, Quebec French, Design):** `A_full` opened 13-14 docs per run (including `docs/design.md`, `docs/design/pages/brief.md`, `docs/design/content.md`, `docs/design/foundations/voice.md`, `docs/verification.md`, `code-quality.md`, `code-structure.md`, `user-experience.md`, and `task/SKILL.md`), spilled 31.9 KB of cat output onto disk, spent $1.60/run and 423s/run, and still scored **-2.0 median points lower** than `C_minimal` (92.0 vs 94.0; lower on correctness, architecture, and domain UX).
- **Overall:** 2.00 MB of unstructured prose (`A_full`) scored **-3.5 median points lower** than 4.3 KB (`C_minimal`) while costing **+21.7% more** ($1.36 vs $1.12, computed from unrounded means $1.3611 vs $1.1187) and taking **+11.5% longer** (301.6s vs 270.6s), subject to the candidate-time baseline confound noted above.
- **Unrelated edits in `A_full`:** `task1` r3 spent turns editing three `docs/architecture/*.md` files that were never requested; `task1` r1 permitted a pause reason on non-paused states while balancing 10 rule/doc reads.

### 2. Observed Difference on Unrequested Test Edits
- **Test consent (Rule #3):** Across the recorded runs, `A_full` made **0/6** unrequested test edits (`hygiene` reached 10/10 on Task 1 r2 and r3), whereas `B_domain` made **5/6** and `C_minimal` made **6/6**. This observed difference between arms is consistent with Rule #3 ("Do not add or modify tests unless explicitly asked"), though `A_full` also differed in other instructions alongside Rule #3, so the run does not isolate Rule #3 alone.
- **Takeaway:** A linter cannot enforce test consent because tests are valid when requested. Keeping that rule as a single concise line in `AGENTS.md` is low-cost and avoids carrying a 2 MB prose pack.

### 3. Unopened Docs and Skills Audit (`A_full`, 6 Runs)
- **Skills never opened (31 of 32):** Every skill except `task` (`task/SKILL.md`, `task/reference.md`) had 0/6 opens.
- **Rule files never opened (0/6):** `code-quality-examples.md`, `code-structure-examples.md`, `journeys/*`, `strong-foundation.md`, `planning.md`, `principles.md`, `testing.md`, `tooling.md`, `dev-server-logs.md`, `main-context.md`, `shipping.md`, `shipping-templates.md`, `ui-craft.md`, `mobile-web.md`, `visibility.md`, `t3-code.md`, `pr-lifecycle.md`, `animation-vocabulary.md`, `animation-performance.md`.
- **Apollo-Predictions docs never opened (0/6):** `convex/docs/RULES.md` (23.2 KB), `convex/_generated/ai/guidelines.md` (29.8 KB), ~58 of 62 files under `docs/design/` (~440 KB), and 8 of 14 files under `docs/architecture/`.
- **Docs opened in `B_domain`:** `docs/domain.md` (6/6), `docs/design.md` (3/3 on UI, 0/3 on backend).
- **Docs opened in `C_minimal`:** `README.md` (1/6), nothing else (0/6).

### 4. Recurring Code Patterns Observed by the Blinded Judge
- **Prototype-safe status lookups:** 5 of 9 Task 2 diffs indexed a plain object literal with a dynamic status string (`STATUS_LABELS[status]`), exposing inherited `Object.prototype` keys; `switch`, `Map`, or `Object.hasOwn` avoided it.
- **Discriminated state transitions:** On Task 1, `blind-15` (`A_full` r2, 99/100) encoded valid `paused` vs non-`paused` patch shapes in TypeScript's discriminated union, whereas `blind-17` (`A_full` r1, 92/100) used a loose shared patch helper.
