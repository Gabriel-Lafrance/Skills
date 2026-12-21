# How to maintain this pack

For **authors** of Gabriel Lafrance Skills, not for end users installing the pack.

## Layout

```text
AGENTS.md                # always-on index for every harness; points at the rules
INSTALL.md               # the only installer: steps an agent follows
skills/                  # core, always installed
  rules/                 # rule files AGENTS.md points to (not a skill)
  <skill-name>/SKILL.md
addons/                  # optional packs, chosen at install
  <addon>/
    rules/               # rule files only this addon needs
    <skill-name>/SKILL.md
third-party/             # upstream license notices
.github/scripts/         # check-pack.sh (CI), build-readme-skills.sh
ATTRIBUTIONS.md  LICENSE  README.md  how-to.md
```

Skill folder names: `lowercase-with-hyphens` (e.g. `grill-me`, `write-ticket`).

**The pack holds two kinds of things.** **Rules** are how the user likes things done; they live in a `rules/` folder and apply whenever the topic comes up. **Skills** are procedures the user starts. A contract only one skill uses lives in that skill's folder (for example `review/contract.md`).

## Packages and links

`skills/` and each `addons/<name>/` are packages. An install copies the chosen packages flat into one skill root, so:

- A markdown link stays inside its package (`[ui-craft.md](../rules/ui-craft.md)` within `ui`).
- To point at another package, write the skill-root path in backticks: `rules/code-quality.md`, `verification/SKILL.md`. `check-pack.sh` resolves both forms.
- Two packages never ship the same path.
- Core works with no addon installed: say "with the `ui` addon" where core points at one.

**New addon:** create `addons/<name>/`, add its rows to the `AGENTS.md` Skills table and its line to `INSTALL.md` and the README. **Removed or renamed skill:** add the old folder name to the retired list in `INSTALL.md`.

## Skill folders

Each skill is `SKILL.md` plus optional `doctrine.md`, `examples.md`, and `reference.md`.

Numbered how-to lives in `SKILL.md`. Nested vs one-off (who ships, who asks the next question) is a short fork in that file. Do not paste pack-wide ask rules. Link [Asking the user](./skills/rules/writing-style.md#asking-the-user). User starts that must not nest (`/review` on a GitHub PR, `/write-ticket`) say that in `SKILL.md`.

## Frontmatter

```yaml
---
name: skill-name          # matches folder name
description: WHEN to use it first, then only what separates it from a neighbor. One line, 60 words or fewer.
category: Code            # one of Code, Data, Design, Documents, General, Web
disable-model-invocation: true   # explicit-start skills only
---
```

Keep `description` on one line: skill browsers print the rest of that line, and a folded block (`description: >-`) shows up as `>-`.

`category` is the one chip on a skill card. Use the chip names as written: Code, Data, Design, Documents, General, Web.

The `description` is how a model decides to open the skill. Open it with the trigger, naming the user's requests ("Use when the user asks to write, file, or draft a ticket"), or "Use only when" for explicit-only skills. Then add only what steers the choice: where a near miss goes instead, or what the skill never does. Leave the process to `SKILL.md`. The Skills table in `AGENTS.md` maps the same requests for harnesses that ignore descriptions; keep the two in step. An ordinary build or fix needs no skill.

## Shared rules

- **Plain language:** every skill that talks to the user links the [Plain language](./skills/rules/writing-style.md#plain-language) section of `writing-style.md`. Chat uses ordinary words. Named principles use **plain (Classic)**, for example `keep this simple (KISS)`. Never acronym-only (`SoC violation`) and never the paraphrase without the classic name. Pack jargon (a bare Rule 1) stays banned.
- **Unslop:** chat replies follow the **Unslop** section of [`skills/rules/writing-style.md`](./skills/rules/writing-style.md#unslop). Not a user skill. Do not add `/unslop`.
- **Standards:** every skill that writes, plans, or judges code links and applies [`skills/rules/code-quality.md`](./skills/rules/code-quality.md) and [`skills/rules/code-structure.md`](./skills/rules/code-structure.md) on every run.
- **Final report:** every run ends with the [final report](./skills/rules/writing-style.md#final-report): status, state, and next step first, with the skill's own template under it.
- **Asking:** ask only hard, ambiguous choices. Every skill that needs decisions links the [Asking the user](./skills/rules/writing-style.md#asking-the-user) section of `writing-style.md`: batch Questions, mark `recommended`, one-row `Reply like: 1a 2b 3c` (codes only, no descriptions). Do not add skill-specific freeform grill exceptions.
- **Process:** numbered how-to lives in that skill’s `SKILL.md`. Nested vs one-off is a short fork in that file, not a second process file.
- **Execution context:** parent orchestrators link the [Execution context](./skills/rules/planning.md#execution-context) section of `planning.md`, keep outcome, decisions, rules that must stay true, scope, and handoff visible in chat. Do not create agent-owned runtime trees.
- **Execution handoffs:** reuse [execution.md](./skills/rules/execution.md) for ready-ticket preflight, evidence, remediation, recovery, and completion. The model owns its build sequence; the active orchestrator owns dispatch and acceptance. Nested capabilities follow [planning.md](./skills/rules/planning.md#nested-capabilities), returning bounded updates to their parent.
- **Review:** `/review` keeps its [contract](./skills/review/contract.md) for evidence, modes, finding records, the review output fence, correctness hunt, and severity mapping.
- **PR workflows:** `/babysit-pr` reuses [PR lifecycle](./skills/rules/pr-lifecycle.md); `/review-loop` reuses [review budget](./skills/review/contract.md#review-budget) and execution remediation. Keep these entries thin. Tool limits live in [tooling.md](./skills/rules/tooling.md#tools); delegation lifecycle stays in [main-context.md](./skills/rules/main-context.md#delegation-lifecycle).
- **PR ship:** every agent that creates a GitHub PR follows [`skills/rules/shipping.md`](./skills/rules/shipping.md): the harness pull-request tool when it has one, otherwise `gh`, a standalone branch that does not track `dev`, `main`, or `master`, a [review loop](./skills/rules/shipping.md#risky-changes-and-the-review-loop) offered on risky changes and run only on the user's yes, applicable verification, and required CI. Select local checks by [behavior, dependencies, and risk](./skills/rules/execution.md#verification-scope); a full local CI mirror is required only when the repository or user requires it, or the risk warrants it.
- **Ticket stacks:** `/write-ticket` defaults larger work to a parent and PR-sized child tickets with dependencies and explicit PR bases. Use its [stack handoff](./skills/write-ticket/reference.md#stack-handoff) for a single request to implement all children; builds follow the [stack shipping rules](./skills/rules/shipping.md#stacked-pull-requests).
- **Do not** put shared rules at `skills/*.md`: rule files live in a `rules/` folder.
- **Tests:** tests require the user's acceptance under [`no-unrequested-tests.md`](./skills/rules/no-unrequested-tests.md), and agents never write unit tests after code. [`testing.md`](./skills/rules/testing.md) makes headless E2E tests (programmatic interface, digital twins for external services, verifiable repeatable artifact) the preferred sole testing mechanism, with explicit pre-code TDD reconciled with pstack `tdd`. [`/verification`](./skills/verification/SKILL.md) proposes E2E tests worth keeping without waiting and writes only the ones the user names. [`/test-audit`](./skills/test-audit/SKILL.md) only prunes and repairs existing tests against the two-edit test and retention bar, one evidenced batch at a time, and reports how to restore it. Reuse accepted and refused decisions with their sources from the [ready-ticket preflight](./skills/rules/execution.md#ready-ticket-preflight); changing execution entry point does not reset consent. [`/review`](./skills/review/SKILL.md) may recommend a headless E2E test, never write it unasked. Build slices and `/write-ticket` do not write tests.

## Runtime and visual checks

Only [`/verification`](./skills/verification/SKILL.md) drives the running app (under [`verification/doctrine.md`](./skills/verification/doctrine.md#proof-standards)), migrations, endpoints, and jobs. Its checks follow [verification scope](./skills/rules/execution.md#verification-scope), including all configured suites when explicitly requested or warranted by risk. Builds verify every change by running it, under that policy; An explicit pre-code TDD run enters `/verification` before the first change. Verification may delegate independent expensive checks to isolated runners, while its parent owns coverage and verdict. Follow [evidence validity](./skills/rules/execution.md#handoffs-and-evidence) after fixes; reuse proof only when the relevant code and context still match. Every other skill stays on the diff, path walks, and terminal output except when running applicable automated checks. Repeatable proof artifacts and evidence live outside the repo, survive cleanup with their replay inputs, and are never committed. PR bodies stay text and summarize actual checks, artifact rerun details, and unverified scope.

[`/council`](./skills/council/SKILL.md): the panel's models and effort live in that skill and its [challenger](./skills/council/challenger.md); change them there only.

[Git sync only](./skills/rules/execution.md#git-sync-only) bypasses build, review, and verification pipelines: check Git safety, conflicts, and incorporation, then stop after a clean sync. Meaningful conflict resolutions require affected-behavior checks. This does not change repository hooks, security rules, or required CI.

## Add a skill

1. Create `skills/<skill-name>/SKILL.md` (or `addons/<addon>/<skill-name>/SKILL.md`) with the frontmatter above. Put numbered how-to in that file. If the steps are really a preference that applies whenever a topic comes up (how tests look, how PRs are shipped), write a rule instead.
2. Add `doctrine.md` / `examples.md` / `reference.md` only when progressive disclosure helps. Every `doctrine.md` follows the [skill file layout](./.github/CONTRIBUTING.md#skill-file-layout). Code quality and structure rules live in [`code-quality.md`](./skills/rules/code-quality.md) and [`code-structure.md`](./skills/rules/code-structure.md), not in a skill doctrine.
3. Point at the Asking the user and Plain language sections of `rules/writing-style.md` if the skill talks to the user, and at `rules/code-quality.md` and `rules/code-structure.md` if it writes or judges code.
4. Add a row to the Skills table in [`AGENTS.md`](./AGENTS.md), then run `bash .github/scripts/build-readme-skills.sh` to regenerate the README catalog (CI runs it with `--check`).
5. Run `bash .github/scripts/check-pack.sh`.

## Writing for current models

Frontier models follow text closely, so a stale line costs more than a missing one.

- State the outcome, constraints, reasons, and done when. Number steps only where order matters or a mistake is costly.
- Name the principle instead of explaining it (SOLID, DRY, ports and adapters), and say what to do. Keep "never" for hard safety gates.
- Write only what the model cannot know: taste, project facts, fragile exact commands.
- Rules apply to any codebase. Put stack specifics (web, Convex, mobile) in on-demand files.
- Use normal volume: no all-caps pressure, no "be thorough".
- Set depth with effort, not "think step by step". Never ask a model to write out its reasoning; some refuse.
- Name the check to run, not "double-check your work".
- Delegation, approval, and caution lines say when and which actions, with the reason. Delete cautions whose reason is gone.
- Do not silence progress updates or trade grammar for brevity.
- Add a vendor's prompt snippet only for a behavior you have seen; many target bare API apps, not coding harnesses.
- Keep `SKILL.md` under 500 lines and link the files it needs directly.
- At each model release, check pinned releases in [task affinity](./skills/rules/main-context.md#task-affinity), audit with `/claude-api prompt-audit` in Claude Code, then try removing broad formatting, coding-style, and frontend rules one at a time.

Sources: [Claude prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [skill authoring](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [GPT-6.3 Astra](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra.md), [Gemini](https://aistudio.google.com/docs/prompting-strategies).

## Conventions

- One skill = one job. Prefer new skill over bloating an existing one.
- Doctrine files share one layout ([skill file layout](./.github/CONTRIBUTING.md#skill-file-layout)). Cite another skill's keys instead of restating its Bars.
- Harness tools: use the plan tool after the grill when the harness has one, otherwise write the plan in chat. Open a pull request with the harness tool when it has one, otherwise `gh` (`rules/shipping.md`). Acceptance evidence is the `/verification` handoff.
- Teach in ordinary words, no explainer-video links in skill bodies. Do not make agents dump acronyms at the user (`rules/writing-style.md`, Plain language).
- No secrets in skills.
- New long-running orchestrators should reuse `rules/writing-style.md` (asking), `rules/planning.md` (execution context), and `rules/shipping.md` without editing those files for skill-specific names. Any orchestrator that opens a PR must follow `shipping.md`; do not fork a private ship recipe into that skill.
- Never create `.agents/temp`, status/registry files, or hidden process artifacts by default. Persist only an artifact the user explicitly requested at a user-approved destination.
- Do not add Cursor-only rules. The code quality and code structure rules live in `skills/rules/code-quality.md` and `skills/rules/code-structure.md`, with their examples beside them. Do not keep a second copy in a skill doctrine.
- Do not add ESLint or Prettier to **this** markdown repo. This pack does not ship them.
- There is one `AGENTS.md`, at the pack root. Do not keep a second copy inside a skill.

## Read budgets

`check-pack.sh` caps the words an agent reads on each journey (`build-start`, `build-full`, `review-start`, `pack-total`). It counts words, not lines, so rewrapping a paragraph cannot move the number. The caps and file lists live in the `BUDGETS` table in `.github/scripts/check-pack.sh`. When a cap fails, cut or move text. Raise a cap only with a reason stated in the PR. Stack and harness detail goes in its own rule file (`convex.md`, `t3-code.md`) with one pointer at the point of use, not in a shared rule.

## The contract

[`AGENTS.md`](./AGENTS.md) is the only index, for every harness. Rule text lives in `rules/` folders: one file for each `AGENTS.md` rule that needs more than its bold line, and one per topic in the Read when table. Keep it under 8,192 bytes and do not grow it back into the rulebook.

- No root `rules/` folder, `.mdc` file, `.cursor/rules` copy, or `CLAUDE.md` in the pack. An install writes only a one-line `@AGENTS.md` pointer in `CLAUDE.md`.
- Every pointer names the action the agent is about to take, the file, and the mistake it makes without that file.
- Keep the line `<!-- gabriel-skills-agents -->` first: the installer uses it to recognize pack files.

## Release

Merge to `main`. Users update by asking their agent to follow [`INSTALL.md`](./INSTALL.md), which records the installed commit.
