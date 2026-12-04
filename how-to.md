# How to maintain this pack

For **authors** of Gabriel Lafrance Skills, not for end users installing the pack.

## Layout

```text
AGENTS.md                # always-on index for every harness, including Cursor; points at skills/rules/
.cursor-plugin/
  plugin.json            # Cursor plugin manifest (skills, commands)
  marketplace.json       # Cursor marketplace import; category and tags match Claude
.claude-plugin/
  plugin.json            # Claude plugin manifest (same skills and commands)
  marketplace.json       # Claude marketplace; category and tags live on the plugin entry. Copilot reads this too
.agents/
  plugins/
    marketplace.json     # Codex marketplace. Different shape: display name, install policy, auth policy
commands/                # Slash command (setup-gabriel-skills)
skills/
  rules/                 # rule files AGENTS.md points to (NOT user-invoked)
    SKILL.md             # required so npx skills installs this folder
    keep-it-simple.md, strong-foundation.md, no-unrequested-tests.md, main-context.md
                         # a file for each AGENTS.md rule that needs detail
    principles.md          # steering vocabulary; detail stays in the file that owns it
    execution.md         # ready-ticket preflight, evidence, remediation, verification scope, Git sync
    pr-lifecycle.md      # PR watching and takeover, shared by /babysit-pr and /takeover-pr
    dev-server-logs.md   # reading dev server logs while verifying
    journeys/            # one piece of work followed through skills and rules; /ask-gabriel is the map
    code-quality.md      # code quality rules (quality:* cite keys), named principles, mechanical rules
    code-quality-examples.md   # good vs bad snippets for code-quality.md
    code-structure.md    # code structure rules (structure:* cite keys)
    code-structure-examples.md # good vs bad shapes for code-structure.md
    planning.md          # grill first, Before/After change diagram, in-chat execution context
    user-experience.md   # every UI and UX rule (ux:*), React and UI, docs/design.md contract
    ui-craft.md          # on-demand typography, translucent surfaces, and component micro-polish
    mobile-web.md        # on-demand mobile web, PWA, and Tauri mobile WebView layout, gestures, haptics
    animation-performance.md # on-demand motion frame budget, symptom table, and jank diagnostics
    animation-vocabulary.md  # on-demand plain-English to animation-term glossary
    visibility.md            # on-demand SEO, AEO, and GEO rules and per-repo docs/visibility.md profile contract
    writing-style.md     # plain language, asking the user, final report, Unslop
    testing.md           # headless E2E default, digital twins, repeatable artifacts, two-edit bar, TDD exception
    shipping.md          # branch names, shipping rules, create tool, applicable checks and required CI
    shipping-templates.md # ship questions, PR Change diagram, PR body template
    tooling.md           # lint, format, CI, verify terminals first
    convex.md            # Convex-only detail; opened when the repo has a convex/ folder
    t3-code.md           # T3 Code tool mechanics; opened when running in T3 Code
  review/                # /review: a local branch diff or an open GitHub PR
    contract.md          # review evidence, modes, finding record, output fence, severity
  statechart/            # /statechart: vendored TLA+ chart engine in scripts/ (MIT, pinned; see its reference.md)
  setup-gabriel-skills/   # installs skills, including rules/, and places AGENTS.md
  <skill-name>/
    SKILL.md             # required: frontmatter + how-to
    doctrine.md          # optional: durable rules (fixed H2 schema)
    examples.md          # optional: good vs bad
    reference.md         # optional: deep detail (progressive disclosure)
evals/                   # behavioral evals for the rule text (see evals/behavioral/README.md)
.github/
  scripts/               # check-pack.sh (CI), build-readme-skills.sh, set-version.sh
scripts/                 # user install: install.sh and install.ps1; addons.txt lists skills used from other packs
LICENSE
README.md                # install + user-facing catalog (skills table is generated)
how-to.md                # this file
```

Skill folder names: `lowercase-with-hyphens` (e.g. `grill-me`, `write-ticket`).

**The pack holds two kinds of things.** **Rules** are how the user likes things done; they live in `skills/rules/` and apply whenever the topic comes up. **Skills** are procedures the user starts. A contract only one skill uses lives in that skill's folder (for example `review/contract.md`).

**Install rule:** `npx skills` only copies folders that contain `SKILL.md`. Pack-wide rules must live under `rules/` (or another skill folder). Bare `skills/*.md` files are **not** installed; other skills will fail looking for `../rules/...`.

**Plugin vs `npx skills`:** the Cursor plugin is optional. It auto-discovers `commands/` and `skills/`. It does not ship a Cursor rules folder. `npx skills` still copies **only** skill folders, and can target Claude, Cursor, or both (`-a claude`, `-a cursor`). It does not install root `AGENTS.md`. `/setup-gabriel-skills` installs the other skills and places that file from the pack root or from GitHub. Cursor reads the repo file. Do not add a `.cursor/rules` or `.mdc` copy.

Do not add plugin **hooks** unless the pack explicitly wants scripts on agent/Tab events. Do not add **MCP** unless there is a real server to ship. Do not add ESLint or Prettier as plugin components.

## Skill folders

Each skill is `SKILL.md` plus optional `doctrine.md`, `examples.md`, and `reference.md`.

Numbered how-to lives in `SKILL.md`. Nested vs one-off (who ships, who asks the next question) is a short fork in that file. Do not paste pack-wide ask rules. Link [Asking the user](./skills/rules/writing-style.md#asking-the-user). User starts that must not nest (`/review` on a GitHub PR, `/write-ticket`, `/setup-gabriel-skills`) say that in `SKILL.md`.

## Frontmatter

```yaml
---
name: skill-name          # matches folder name
description: WHEN to use it first, then only what separates it from a neighbor. One line, 60 words or fewer.
category: Code            # one of Code, Data, Design, Documents, General, Web
disable-model-invocation: true   # setup-gabriel-skills, rules
---
```

Keep `description` on one line. Ono's Add a skill card prints the rest of that line. A folded block (`description: >-`) shows up as `>-`.

`category` is the one chip on that card. Use the chip names as written: Code, Data, Design, Documents, General, Web.

The `description` is how a model decides to open the skill. Open it with the trigger, naming the user's requests ("Use when the user asks to write, file, or draft a ticket"), or "Use only when" for explicit-only skills. Then add only what steers the choice: where a near miss goes instead, or what the skill never does. Leave the process to `SKILL.md`. The Skills table in `AGENTS.md` maps the same requests for harnesses that ignore descriptions; keep the two in step. [`setup-gabriel-skills`](./skills/setup-gabriel-skills/SKILL.md) and [`rules`](./skills/rules/SKILL.md) keep `disable-model-invocation: true`. A build request goes to `/task`.

## Shared rules

- **Plain language:** every skill that talks to the user links the [Plain language](./skills/rules/writing-style.md#plain-language) section of `writing-style.md`. Chat uses ordinary words. Named principles use **plain (Classic)**, for example `keep this simple (KISS)`. Never acronym-only (`SoC violation`) and never the paraphrase without the classic name. Pack jargon (a bare Rule 1) stays banned.
- **Unslop:** chat replies follow the **Unslop** section of [`skills/rules/writing-style.md`](./skills/rules/writing-style.md#unslop). Not a user skill. Do not add `/unslop`. `/setup-gabriel-skills` places `AGENTS.md`. It does not rewrite it from memory.
- **Standards:** every skill that writes, plans, or judges code links and applies [`skills/rules/code-quality.md`](./skills/rules/code-quality.md) and [`skills/rules/code-structure.md`](./skills/rules/code-structure.md) on every run. `/ask-gabriel` stays thin and does not restate those rules.
- **Final report:** every run ends with the [final report](./skills/rules/writing-style.md#final-report): status, state, and next step first, with the skill's own template under it.
- **Asking:** ask only hard, ambiguous choices. Every skill that needs decisions links the [Asking the user](./skills/rules/writing-style.md#asking-the-user) section of `writing-style.md`: batch Questions, mark `recommended`, one-row `Reply like: 1a 2b 3c` (codes only, no descriptions). Do not add skill-specific freeform grill exceptions.
- **Process:** numbered how-to lives in that skill’s `SKILL.md`. Nested vs one-off is a short fork in that file, not a second process file.
- **Execution context:** parent orchestrators link the [Execution context](./skills/rules/planning.md#execution-context) section of `planning.md`, keep outcome, decisions, rules that must stay true, scope, and handoff visible in chat. Do not create agent-owned runtime trees.
- **Execution handoffs:** reuse [execution.md](./skills/rules/execution.md) for ready-ticket preflight, evidence, remediation, recovery, and completion. The chosen build skill owns its execution sequence; the active orchestrator owns dispatch and acceptance. Nested capabilities follow [planning.md](./skills/rules/planning.md#nested-capabilities), returning bounded updates to their parent.
- **Review:** `/review` keeps its [contract](./skills/review/contract.md) for evidence, modes, finding records, the review output fence, correctness hunt, and severity mapping.
- **PR workflows:** `/babysit-pr` and `/takeover-pr` reuse [PR lifecycle](./skills/rules/pr-lifecycle.md); `/review-loop` reuses [review budget](./skills/review/contract.md#review-budget) and execution remediation. Keep these entries thin. Tool selection uses [harness-first discovery](./skills/rules/tooling.md#harness-first-discovery); delegation lifecycle stays in [main-context.md](./skills/rules/main-context.md#delegation-lifecycle).
- **PR ship:** every agent that creates a GitHub PR follows [`skills/rules/shipping.md`](./skills/rules/shipping.md): the harness pull-request tool when it has one, otherwise `gh`, a standalone branch that does not track `dev`, `main`, or `master`, a [review loop](./skills/rules/shipping.md#review-loop-gate) before a merge into `main`, run only when the user asks (never on draft pushes), applicable verification, and required CI. Select local checks by [behavior, dependencies, and risk](./skills/rules/execution.md#verification-scope); a full local CI mirror is required only when the repository or user requires it, or the risk warrants it.
- **Ticket stacks:** `/write-ticket` defaults larger work to a parent and PR-sized child tickets with dependencies and explicit PR bases. Use its [stack handoff](./skills/write-ticket/reference.md#stack-handoff) for a single request to implement all children; builds follow the [whole-stack handoff](./skills/task/doctrine.md#whole-stack-ticket-handoff) and [stack shipping rules](./skills/rules/shipping.md#stacked-pull-requests).
- **Do not** put shared rules at `skills/*.md`: they will not install.
- **Tests:** tests require the user's acceptance under [`no-unrequested-tests.md`](./skills/rules/no-unrequested-tests.md), and agents never write unit tests after code. [`testing.md`](./skills/rules/testing.md) makes headless E2E tests (programmatic interface, digital twins for external services, verifiable repeatable artifact) the preferred sole testing mechanism, with explicit pre-code TDD reconciled with pstack `tdd`. [`/verification`](./skills/verification/SKILL.md) proposes E2E tests worth keeping without waiting and writes only the ones the user names. [`/test-audit`](./skills/test-audit/SKILL.md) only prunes and repairs existing tests against the two-edit test and retention bar, one evidenced batch at a time, and reports how to restore it. Reuse accepted and refused decisions with their sources from the [ready-ticket preflight](./skills/rules/execution.md#ready-ticket-preflight); changing execution entry point does not reset consent. [`/review`](./skills/review/SKILL.md) may recommend a headless E2E test, never write it unasked. `/task` build slices and `/write-ticket` do not write tests.

## Runtime and visual checks

Only [`/verification`](./skills/verification/SKILL.md) drives the running app (under [`verification/doctrine.md`](./skills/verification/doctrine.md#proof-standards)), migrations, endpoints, and jobs. Its checks follow [verification scope](./skills/rules/execution.md#verification-scope), including all configured suites when explicitly requested or warranted by risk. Build workflows select applicable review and verification under that policy; `/gabriel-mode` accepts worker self-reviews and the combined review before its applicable verification (except an explicit pre-code TDD run, which enters `/verification` before slice 1). Verification may delegate independent expensive checks to isolated runners, while its parent owns coverage and verdict. Follow [evidence validity](./skills/rules/execution.md#handoffs-and-evidence) after fixes; reuse proof only when the relevant code and context still match. Every other skill stays on the diff, path walks, and terminal output except when running applicable automated checks. Repeatable proof artifacts and evidence live outside the repo, survive cleanup with their replay inputs, and are never committed. PR bodies stay text and summarize actual checks, artifact rerun details, and unverified scope.

[`/hillclimb`](./skills/hillclimb/SKILL.md): a new variant is one file in [`skills/hillclimb/variants/`](./skills/hillclimb/variants/) with the same sections as the others, plus one row in the skill's Variants table.

[`/council`](./skills/council/SKILL.md): the panel's models and effort live in that skill and its [challenger](./skills/council/challenger.md); change them there only.

[Git sync only](./skills/rules/execution.md#git-sync-only) bypasses build, review, and verification pipelines: check Git safety, conflicts, and incorporation, then stop after a clean sync. Meaningful conflict resolutions require affected-behavior checks. This does not change repository hooks, security rules, or required CI.

## Add a skill

1. Create `skills/<skill-name>/SKILL.md` with frontmatter above. Put numbered how-to in that file. If nested vs one-off differs (who ships, who asks the next question), put that fork in `SKILL.md`. Inner steps say they are not a typical user start. User starts that must not nest under `/task` say so in `SKILL.md`. If the steps are really a preference that applies whenever a topic comes up (how tests look, how PRs are shipped), write a rule in `skills/rules/` instead of a skill.
2. Add `doctrine.md` / `examples.md` / `reference.md` only when progressive disclosure helps (bars vs examples vs deep detail). Every `doctrine.md` follows the [skill file layout](./.github/CONTRIBUTING.md#skill-file-layout): Job, Owns, Does not own, Bars, Output, Apply, Anti-patterns, in that order. Process steps go in `SKILL.md`, not doctrine. Code quality and code structure rules live in [`skills/rules/code-quality.md`](./skills/rules/code-quality.md) and [`skills/rules/code-structure.md`](./skills/rules/code-structure.md), not in a skill doctrine.
3. Link the Asking the user section of `rules/writing-style.md` if the skill asks the user anything. Link `rules/code-quality.md` and `rules/code-structure.md` in the Read when list of any skill that writes or judges code. Link the Plain language section of `rules/writing-style.md` if the skill talks to the user.
4. Wire discovery:
   - User-facing → add a row to the Skills table in [`AGENTS.md`](./AGENTS.md); that table is the hand-written routing source. The README catalog is generated from each `SKILL.md`: run `bash .github/scripts/build-readme-skills.sh` after changing a description or category (CI runs it with `--check`). `ask-gabriel` needs no row.
   - Inner step → only the orchestrator `SKILL.md` / doctrine that should call it (do not put it on the README as a typical entry).
5. Smoke-check locally:

```bash
npx skills@latest add . --list
```

## Add a command

Do not add a root or `.cursor/rules` folder or a `.mdc` file. The always-on index is [`AGENTS.md`](./AGENTS.md) for every harness, including Cursor; the rule text lives in `skills/rules/`. Do not add a `CLAUDE.md` to the pack. In an app, setup writes only a one-line `@AGENTS.md` pointer in `CLAUDE.md`; never copy rule text into it.
- **Command:** `commands/<name>.md`. Do not create a command with the same name as an existing skill unless they share one job (today: `setup-gabriel-skills` only).
- This pack does not copy ESLint, Prettier, or editor files into an app. Missing `docs/design.md` is offered before UI work and written from the routes in code when the user says yes ([`ux:initialization`](./skills/rules/user-experience.md#initialization)), not by copying a stub from this pack. `/setup-gabriel-skills` does not write that file.

## Conventions

- One skill = one job. Prefer new skill over bloating an existing one.
- Doctrine files share one layout ([skill file layout](./.github/CONTRIBUTING.md#skill-file-layout)). Cite another skill's keys instead of restating its Bars.
- Harness tools: use the plan tool after the grill when the harness has one, otherwise write the plan in chat. Open a pull request with the harness tool when it has one, otherwise `gh` (`rules/shipping.md`). Acceptance evidence is the `/verification` handoff.
- Teach in ordinary words, no explainer-video links in skill bodies. Do not make agents dump acronyms at the user (`rules/writing-style.md`, Plain language).
- No secrets in skills.
- New long-running orchestrators should reuse `rules/writing-style.md` (asking), `rules/planning.md` (execution context), and `rules/shipping.md` without editing those files for skill-specific names. Any orchestrator that opens a PR must follow `shipping.md`; do not fork a private ship recipe into that skill.
- Never create `.agents/temp`, status/registry files, or hidden process artifacts by default. Persist only an artifact the user explicitly requested at a user-approved destination.
- Do not list `/rules` in the README catalog. It is an install vehicle, not an on-ramp.
- Do not add Cursor-only rules. The code quality and code structure rules live in `skills/rules/code-quality.md` and `skills/rules/code-structure.md`, with their examples beside them. Do not keep a second copy in a skill doctrine.
- Do not add ESLint or Prettier to **this** markdown repo. This pack does not ship them.
- There is one `AGENTS.md`, at the pack root. Do not keep a second copy inside a skill.

## Read budgets

`check-pack.sh` caps the words an agent reads on each journey (`build-start`, `build-full`, `review-start`, `pack-total`). It counts words, not lines, so rewrapping a paragraph cannot move the number. The caps and file lists live in the `BUDGETS` table in `.github/scripts/check-pack.sh`. When a cap fails, cut or move text. Raise a cap only with a reason stated in the PR. Stack and harness detail goes in its own rule file (`convex.md`, `t3-code.md`) with one pointer at the point of use, not in a shared rule.

## Evals

Before cutting or moving rule text, run the smoke split in [`evals/behavioral/README.md`](./evals/behavioral/README.md) and compare against the baseline.

## Release

Bump the version everywhere with `bash .github/scripts/set-version.sh X.Y.Z`. It writes the five plugin manifests and the first line of `AGENTS.md`; `check-pack.sh` fails if they drift.

## Publish / install

The contract is [`AGENTS.md`](./AGENTS.md) plus the rule files in `skills/rules/`. The Cursor plugin is optional. After you push a plugin change, refresh the marketplace (or Auto Refresh).

Skills from GitHub, for every harness the CLI already sees:

```bash
npx skills@latest add gabriel-lafrance/skills@setup-gabriel-skills -g -y
```

Then run `/setup-gabriel-skills` in an app. It verifies, then installs the rest of this pack and places `AGENTS.md` (it asks where). If that install cannot be done, it offers a manual copy.

To copy every skill without running setup:

```bash
npx skills@latest add gabriel-lafrance/skills --all -g
npx skills@latest update -g -y
```

Use `-a claude` or `-a cursor` alone when you only need one harness.

From a clone, [`scripts/install.sh`](./scripts/install.sh) (or `scripts/install.ps1` on Windows) runs that `add --all` line. `--with-addons` (or `-WithAddons`) then installs each line of [`scripts/addons.txt`](./scripts/addons.txt): skills Gabriel uses from other packs, always from upstream, never vendored into `skills/`. Keep the README add-ons table and `addons.txt` in step, and check a new pick's folder name against `skills/` first: the CLI installs by folder name and overwrites a collision. Add-ons do not ship in the marketplace plugins, which carry only this repo.

After you push, `npx skills` users refresh with `update`. The skills.sh on-ramp is [`setup-gabriel-skills`](https://skills.sh/gabriel-lafrance/skills/setup-gabriel-skills). While developing the pack itself, list from the repo root with `npx skills@latest add . --list`.

The skills.sh repo page still lists retired names (`goal`, `orchestrate`, `create-plan`, `setup-toolkit`) from older installs. Those folders are retired; `/setup-gabriel-skills` deletes old copies that link to the pack. `/goal` is [`/task`](./skills/task/SKILL.md). `/task-with-tests` was retired: `/task` writes no tests and [`/verification`](./skills/verification/SKILL.md) owns proving behavior and writing accepted E2E tests. `/setup-toolkit` is [`/setup-gabriel-skills`](./skills/setup-gabriel-skills/SKILL.md). `/code-review` and `/pr-review` were merged into [`/review`](./skills/review/SKILL.md). `/taste` and `/architecture` were removed: their examples live in [`skills/rules/`](./skills/rules/SKILL.md). `/trackers` and `/design` were removed: `/task` reads a ticket or PR directly, and the UI and UX rules live in [`user-experience.md`](./skills/rules/user-experience.md). `/create-test` was removed: how tests are written lives in [`testing.md`](./skills/rules/testing.md). The old `pack-shared` folder was folded into [`skills/rules/`](./skills/rules/SKILL.md) (asking and plain language in `writing-style.md`, execution context in `planning.md`, ship steps in `shipping.md`); the review contract moved into `/review`.

### Cursor plugin / marketplace

This repo is one Cursor plugin (`gabriel-skills`). Keep it **one plugin** until a second installable product is truly independent (do not split one plugin per skill; they share `rules/`).

Cursor manifests live in [`.cursor-plugin/`](./.cursor-plugin/). Claude manifests live in [`.claude-plugin/`](./.claude-plugin/). Keep those two `plugin.json` files and those two `marketplace.json` files on the same version, description, category, and tags. Category and tags belong on the Claude and Cursor marketplace plugin entry, not in `plugin.json`. Codex uses [`.agents/plugins/marketplace.json`](./.agents/plugins/marketplace.json) instead: display name, `policy.installation`, `policy.authentication`, and category `Productivity`. Do not copy the Claude JSON into that file. After you push, refresh the marketplace (or turn on Auto Refresh). `npx skills` is unchanged and still skills-only.

Plugin components (folder discovery, or explicit paths in `plugin.json`):

| Component | This pack |
| --- | --- |
| Skills | `skills/` |
| Commands | `commands/`: do not alias every skill (avoids slash-command collisions with Cursor builtins and with skills) |
| Hooks / MCP | none until there is a concrete server or an explicit format-on-edit decision |

### Contract

[`AGENTS.md`](./AGENTS.md) is the always-on index for every harness, including Cursor and including chats that never invoke a skill. It tells agents which file in [`skills/rules/`](./skills/rules/SKILL.md) to open for which job. [`skills/rules/code-quality.md`](./skills/rules/code-quality.md) and [`skills/rules/code-structure.md`](./skills/rules/code-structure.md) are the code quality and code structure rules. Every skill that writes, plans, or judges code links them in its Read when list.

- Do **not** add a root `rules/` folder, a `.mdc` file, or a `.cursor/rules` copy. Rule text lives only in `skills/rules/`.
- Do **not** paste `AGENTS.md` into a User Rules box.
- Rule text lives in `skills/rules/`: one file for each `AGENTS.md` rule that needs more than its bold line, and one file per topic in the Read when table. `AGENTS.md` is only the index: a short intro, how to find the pack, the Rules section (each line states the rule in bold, then the moment, the file, and the mistake), the **Read when** table, and the Conflict line. Change a rule in its `skills/rules/` file. Do not grow `AGENTS.md` back into the full rulebook, and keep it under 8,192 bytes.
- Every pointer, in `AGENTS.md` and in a skill's Read when list, names the action the agent is about to take, the file, and the mistake it makes without that file.
- Do **not** copy the code quality or code structure rules into a skill doctrine. The Unslop catalog lives in `skills/rules/writing-style.md` because it is not a user skill.
- When the index or the Rules section changes, edit root `AGENTS.md`. There is no second copy.
- Do **not** add a `CLAUDE.md` to the pack. In an app, setup writes only a one-line `@AGENTS.md` pointer in `CLAUDE.md`; rule text is never copied there.
- `npx skills` does not install root `AGENTS.md` by itself. `/setup-gabriel-skills` places that file from the pack root or from GitHub. Cursor reads the repo file.
