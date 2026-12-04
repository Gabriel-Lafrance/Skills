# Gabriel Lafrance Skills

Engineering toolkit for any harness: agent skills and an always-on [`AGENTS.md`](./AGENTS.md) contract. Claude, Cursor, and Codex each install it as one plugin. Ono's skill browser reads each skill's description and category.

## Quick start

```bash
npx skills@latest add gabriel-lafrance/skills@setup-gabriel-skills -g -y
```

Then, in your app's agent chat:

1. Run `/setup-gabriel-skills`. It installs the other skills and places `AGENTS.md`, the always-on contract.
2. Describe the work in plain words ("fix the checkout total bug"). Unsure which skill fits? Type `/ask-gabriel`.

## Install

Pick one surface. They all read this repo. They do not all copy the same files.

### skills.sh

This pack is on [skills.sh](https://skills.sh/gabriel-lafrance/skills/setup-gabriel-skills). Install **one** skill, then run it. That installs the rest of the skills, including `rules/`, and places `AGENTS.md` where the harness reads it. It does not install ESLint or Prettier.

```bash
npx skills@latest add gabriel-lafrance/skills@setup-gabriel-skills -g -y
```

In an app chat, run `/setup-gabriel-skills`. Do not copy the rules into a project `CLAUDE.md`; setup adds only a one-line `@AGENTS.md` pointer there.

`npx skills find setup-gabriel-skills` ranks by install count. Use the command above, not the leaderboard.

To copy every skill without running setup:

```bash
npx skills@latest add gabriel-lafrance/skills --all -g
npx skills@latest update -g -y
```

`--all` is every skill, every harness the CLI already sees. Use `-a claude` or `-a cursor` alone when you only want one.

`npx skills` copies skill folders. It does not copy root `AGENTS.md`. `/setup-gabriel-skills` installs the other skills and places that file from the pack root or from GitHub. If it cannot, it offers a manual copy.

### Claude marketplace

Claude Code reads [`.claude-plugin/marketplace.json`](./.claude-plugin/marketplace.json). That plugin entry is category `productivity`, with tags for search. Add this repo, then install the one plugin:

```text
/plugin marketplace add Gabriel-Lafrance/Skills
/plugin install gabriel-skills@gabriel-skills
```

### Codex marketplace

Codex and ChatGPT read [`.agents/plugins/marketplace.json`](./.agents/plugins/marketplace.json). That file is not a copy of the Claude listing. It names the same plugin, category Productivity, and points `source.path` at this repo. Add the marketplace, then add the plugin:

```text
codex plugin marketplace add Gabriel-Lafrance/Skills
codex plugin add gabriel-skills@gabriel-skills
```

### Cursor plugin

Install **gabriel-skills** from **Customize → Marketplace** (public listing or your team marketplace). Team admins can import this repo from **Cursor Dashboard → Plugins → Add Marketplace → Import from Repo** using `https://github.com/Gabriel-Lafrance/Skills`. The Cursor manifests are in [`.cursor-plugin/`](./.cursor-plugin/), with the same category and tags as the Claude listing. Cursor follows [`AGENTS.md`](./AGENTS.md). There is no Cursor rules copy.

## Add-ons: skills I use from other packs

These are not part of this pack. Each stays in its upstream repo under its own license and rules, and installs beside the pack skills with the same skills CLI. The list lives in [`scripts/addons.txt`](./scripts/addons.txt): one skill and source repo per line.

| Skill | Source | What I use it for |
| --- | --- | --- |
| [draw-icons](https://skills.ronykax.com/draw-icons) | [ronykax/skills](https://github.com/ronykax/skills) | Drawing a product's custom SVG icon set in its own visual style, from one icon to a full set |

One command installs every Gabriel skill, and `--with-addons` adds every add-on in the list:

```bash
# macOS / Linux, from a clone of this repo (user level by default)
./scripts/install.sh                  # this pack only
./scripts/install.sh --with-addons    # this pack plus add-ons
```

```powershell
# Windows PowerShell
.\scripts\install.ps1
.\scripts\install.ps1 -WithAddons
```

Add `--project` (or `-Project` in PowerShell) to install into the current repo instead of user level, and `--dry-run` (or `-DryRun`) to print the commands first. The script copies skill folders only; run `/setup-gabriel-skills` after it to place `AGENTS.md`. Refresh the pack and the add-ons together with `npx skills@latest update -g -y`. Marketplace plugins ship only this repo, so add-ons always install through the script or their own `npx skills add` line.

## How it works

[`AGENTS.md`](./AGENTS.md) is the always-on index. The rules it points to live in [`skills/rules/`](./skills/rules/SKILL.md); [`code-quality.md`](./skills/rules/code-quality.md) and [`code-structure.md`](./skills/rules/code-structure.md) always apply, with good and bad snippets in [`code-quality-examples.md`](./skills/rules/code-quality-examples.md) and [`code-structure-examples.md`](./skills/rules/code-structure-examples.md). Agents talk to you in ordinary words, and chat replies follow [`writing-style.md`](./skills/rules/writing-style.md). `/ask-gabriel` stays a thin router and does not restate those rules.

If you previously pasted gold standards into a harness text box, remove that paste. `AGENTS.md` is the one copy.

The build skill is [`/task`](./skills/task/SKILL.md); it writes no tests. [`/verification`](./skills/verification/SKILL.md) proves changes and writes only accepted tests under [`testing.md`](./skills/rules/testing.md) (no unit tests after code). `/task` replaced this pack's old `/goal`, which Cursor now owns. For an already precise ticket, [`/gabriel-mode`](./skills/gabriel-mode/SKILL.md) coordinates workers that implement and review their own slices, with the main agent checking each result and the combined change before verification. It stops at a ready-for-PR assessment.

All three build entry points share a [ready-ticket preflight](./skills/rules/execution.md#ready-ticket-preflight): check current code, reuse settled decisions and test consent, and reopen only new material gaps. `/write-ticket` checks nontrivial final drafts with a fresh reader before handoff. The active orchestrator owns remediation and final acceptance; research, review, and verification return bounded evidence.

For meaningful boundary changes, ticket preparation checks what callers need to know and how public behavior will be verified before splitting the work. Combined review uses fresh standards context; the implementer still receives essential constraints.

## What ships

The contract and the skills work in any harness. There is no Cursor-only ruleset. The Claude, Cursor, and Codex plugins ship the same skills. They do **not** ship MCP servers or hooks yet (hooks run scripts on every edit; that stays a later, explicit choice).

| Piece | Where | What it does |
| --- | --- | --- |
| **Contract** | `AGENTS.md` | Always-on index for every harness, including Cursor. It points to the rule files in `skills/rules/`. `/setup-gabriel-skills` places this file where the harness reads it |
| **Skills** | `skills/` | Workflows you invoke (`/task`, `/grill-me`, `/setup-gabriel-skills`, …). Each `SKILL.md` has a one-line `description` and one `category` for the Ono skill card |
| **Claude marketplace** | `.claude-plugin/` | Plugin listing Claude Code installs. Copilot reads this file too. Category `productivity`, plus search tags |
| **Codex marketplace** | `.agents/plugins/marketplace.json` | Codex and ChatGPT listing. Category Productivity, with an install policy. Not a copy of the Claude file |
| **Cursor marketplace** | `.cursor-plugin/` | Same plugin listing as Claude, for Cursor |
| **Setup command** | `commands/setup-gabriel-skills.md` | Slash entry for the same `/setup-gabriel-skills` skill |

## Skills

<!-- skills:start -->
| Skill | Category | Description |
| --- | --- | --- |
| [`/babysit-pr`](./skills/babysit-pr/SKILL.md) | Code | Use when the user asks to babysit, watch, or monitor a PR until its checks or reviews change. Watches and reports only. |
| [`/council`](./skills/council/SKILL.md) | Code | Use when the user asks for a council or a panel of models to review code, compare alternatives, or give feedback. |
| [`/create-formal-verification-skill`](./skills/create-formal-verification-skill/SKILL.md) | Code | Use only when the user asks for /create-formal-verification-skill, to model-check a race, retry, state machine, parser, or unsafe code, or to prove an invariant that tests cannot reach. |
| [`/gabriel-mode`](./skills/gabriel-mode/SKILL.md) | Code | Use when the user invokes /gabriel-mode or asks to run a precise ticket through worker subagents with main-agent review of each slice. An unclear ticket goes to write-ticket; an ordinary build goes to task. |
| [`/hillclimb`](./skills/hillclimb/SKILL.md) | Code | Use when the user asks to hillclimb, or to raise one UI, performance, or evaluation target to a score or goal over repeated rounds, such as "get this page to 9/10". A one-off polish, speed-up, or fix goes to task. |
| [`/maintain-formal-verification-skill`](./skills/maintain-formal-verification-skill/SKILL.md) | Code | Use only when the user asks for /maintain-formal-verification-skill, asks whether a formal model is still true to the code, or after merges and refactors touched verified code without rechecking it. |
| [`/review`](./skills/review/SKILL.md) | Code | Use when the user asks to review, check, or audit a branch, a diff, or a PR, or a build reaches its review gate. Repeated review and fix rounds go to review-loop. |
| [`/review-loop`](./skills/review-loop/SKILL.md) | Code | Use only when the user asks for repeated review and correction rounds on a branch or PR, with their round count or three by default. Never starts on its own. A single pass goes to review. |
| [`/statechart`](./skills/statechart/SKILL.md) | Code | Use only when the user asks for /statechart, to model-check or draw a flow, protocol, service, or state machine as a checked statechart, or to show a bug as a path through states. |
| [`/takeover-pr`](./skills/takeover-pr/SKILL.md) | Code | Use only when the user explicitly asks to assess, revive, or take over an old PR. Checks it against current code before recommending continue, rework, or closure. |
| [`/task`](./skills/task/SKILL.md) | Code | Default build skill. Use when the user asks to build, implement, add, or fix a feature or a bug, refactor, upgrade, speed something up, or resume a build. Writes no tests. |
| [`/test-audit`](./skills/test-audit/SKILL.md) | Code | Use when the user asks to audit, prune, sweep, or clean up existing tests, or to find low-value ones. Not for writing new tests. |
| [`/verification`](./skills/verification/SKILL.md) | Code | Use when the user asks to verify or prove a change works, to write or add tests, to run all repository tests, to prove the running app, a migration, an endpoint, or a job, or to audit the verification recipe and feature map, or a build reaches its verification gate. |
| [`/animate`](./skills/animate/SKILL.md) | Design | Use when the user asks to animate a component, add motion, or build a transition from scratch. Decides whether to animate, picks the tool, properties, curve, duration, interruption, and exit, then writes the code. Critiquing existing motion goes to review-animations; auditing a codebase goes to improve-animations; multi-element timing goes to choreograph. |
| [`/break-ui`](./skills/break-ui/SKILL.md) | Design | Use when the user asks to stress-test, break, or find edge cases in a component or screen with realistic worst-case data behind a dev-only toggle. Not for visual redesigns, new UI exploration, or motion audits. |
| [`/choreograph`](./skills/choreograph/SKILL.md) | Design | Use when the user asks to coordinate several elements animating together, such as a staggered list, hero entrance, view swap, multi-step flow, or layout morph. Decides roles, order, overlap, and stillness so groups read as one motion. Single-element animations go to animate; finding or removing motion goes to find-animation-opportunities or remove-animations. |
| [`/find-animation-opportunities`](./skills/find-animation-opportunities/SKILL.md) | Design | Use when the user asks to find places in a codebase or UI that should animate while rejecting motion that hurts speed or clarity. For fixing existing motion use improve-animations or review-animations; for stripping motion use remove-animations. |
| [`/gestures`](./skills/gestures/SKILL.md) | Design | Use when the user asks to build or fix drag, swipe, fling, hold, or sheet interactions that track the pointer 1:1 and stay interruptible, such as drawers, swipe-to-dismiss toasts, or hold-to-confirm controls. Non-gesture transitions go to animate; multi-element timing goes to choreograph; animation performance audits go to review-animations or improve-animations. |
| [`/improve-animations`](./skills/improve-animations/SKILL.md) | Design | Use when the user asks to audit a codebase's animations and produce prioritized, self-contained motion improvement plans. For reviewing a single diff use review-animations; for finding missing motion use find-animation-opportunities; for stripping excess motion use remove-animations. |
| [`/prototype`](./skills/prototype/SKILL.md) | Design | Use when the user asks to prototype or explore multiple distinct UI directions for a component or view behind a live visual picker. Not for reviewing existing UI, stress-testing worst-case data, or implementing a single settled design. |
| [`/remove-animations`](./skills/remove-animations/SKILL.md) | Design | Use when the user asks to remove, tone down, or prune unnecessary animations so an interface feels faster, without adding or retuning motion. For adding motion use find-animation-opportunities; for fixing motion that stays use improve-animations or review-animations. |
| [`/review-animations`](./skills/review-animations/SKILL.md) | Design | Use when the user asks to review or audit animation and motion code in a diff or branch against motion craft standards. For general code review use review; for a repo-wide motion improvement roadmap use improve-animations. |
| [`/write-seo-article`](./skills/write-seo-article/SKILL.md) | Documents | Use when the user asks to write, draft, or refresh an SEO or AEO article, guide, listicle, or comparison page using Google Search Console data and product facts. Query mining goes to mine-gsc-queries; competitor llms.txt analysis goes to teardown-competitor-llms; technical setup goes to setup-ai-discovery. |
| [`/write-ticket`](./skills/write-ticket/SKILL.md) | Documents | Use when the user asks to write, file, open, draft, refine, or split an implementation-ready Linear or GitHub ticket or issue. Drafts in chat unless asked to write it. Never runs inside /task. |
| [`/ask-gabriel`](./skills/ask-gabriel/SKILL.md) | General | Use when the user or the agent is unsure which skill, rule, or path applies. Points to the path; does not do the work. |
| [`/grill-me`](./skills/grill-me/SKILL.md) | General | Use when the user asks to be grilled, to challenge or stress-test an idea, or to settle decisions before a plan. Interviews and locks decisions in chat; writes no code. |
| [`/setup-gabriel-skills`](./skills/setup-gabriel-skills/SKILL.md) | General | Use when the user runs /setup-gabriel-skills or asks to install, set up, or update Gabriel skills. |
| [`/aeo-audit`](./skills/aeo-audit/SKILL.md) | Web | Use when the user asks for an AEO or GEO audit, to measure how AI engines recommend or cite a product, to audit third-party citations and entity confusion, or to test coding-agent and MCP discoverability. Technical site fixes go to setup-ai-discovery; article drafting goes to write-seo-article; competitor llms.txt teardowns go to teardown-competitor-llms. |
| [`/mine-gsc-queries`](./skills/mine-gsc-queries/SKILL.md) | Web | Use when the user asks to mine Google Search Console queries, build GSC regex filters, or turn a GSC export into a prioritized SEO refresh and new-page backlog. Writing the resulting article goes to write-seo-article; cross-engine AI visibility audits go to aeo-audit. |
| [`/setup-ai-discovery`](./skills/setup-ai-discovery/SKILL.md) | Web | Use when the user asks to audit, build, or submit a site's search and AI-agent discovery surface (robots.txt, WAF crawler checks, SSR HTML, sitemap, JSON-LD, llms.txt, llms-full.txt, OpenAPI/MCP metadata, or GSC, Bing, and Brave Search submission). Competitor teardowns go to teardown-competitor-llms; cross-engine AI visibility measurement goes to aeo-audit. |
| [`/teardown-competitor-llms`](./skills/teardown-competitor-llms/SKILL.md) | Web | Use when the user asks to inspect a competitor's llms.txt or llms-full.txt, reverse-engineer their AI positioning, or build a verified counter-comparison brief. Writing the full article goes to write-seo-article; configuring your own llms.txt goes to setup-ai-discovery. |
<!-- skills:end -->

**Unsure which to run?** Start with [`/ask-gabriel`](./skills/ask-gabriel/SKILL.md).

## What to expect

[Verification](./skills/rules/execution.md#verification-scope) follows changed behavior, dependencies, and risk. Proving it works is the bottleneck: feature and backend verification prefers headless E2E through a programmatic interface (with local digital twins mirroring external services via base-URL swaps) and ends with a verifiable, repeatable artifact outside the repo; UI driving is reserved for UI-specific behavior or flows with no programmatic surface. A localized bug fix gets a reproduction check, relevant existing tests, and affected lint or type checks. Shared infrastructure, authentication, or migrations can warrant broader E2E checks or full suites even when the diff is tiny. Documentation gets relevant link and consumer checks. Explicit requests for full verification and mandatory repository checks, security requirements, and CI still apply. Shipping reports what actually ran and any unverified scope; valid evidence is reused only for the same relevant code and context.

For [Git sync alone](./skills/rules/execution.md#git-sync-only), such as merging main into your branch, the agent checks Git safety, conflicts, and incorporation, then stops after a clean sync. Meaningful conflict resolutions get checks for affected behavior. A clean merge does not prove application behavior or start the whole build pipeline.

[Code organization](./skills/rules/code-structure.md#responsibility-boundaries) favors predictable domain folders, a small clear public entry, and private collaborators that own meaningful behavior. A distinct job can earn its own file even with one consumer; cohesive small code stays together. Agents use task-relevant paths, signatures, and responsibilities to find the right implementations, then verify them. Existing Structure maps or ticket pointers suffice; no new navigation tool or giant repository map is required. Reviews check responsibilities added to existing files as well as new-file placement. More files and guaranteed token savings are not the goal.

[`/grill-me`](./skills/grill-me/SKILL.md) stress-tests an idea or plan in rounds. The agent researches facts first, then asks the independent decisions you can answer now, with recommendations and consequences. Upstream choices come before dependent details. Vague or partial answers get concrete follow-ups; contradictions reopen only the affected decisions. Before calling the work ready, it traces the relevant user journey, system and data flow, including failure, retry, permissions, cleanup, or rollout where they matter. Small fixes stay focused. You can stop, narrow, or defer the interview; remaining blockers stay explicit. A standalone grill ends at shared understanding unless you requested the next step.

[`/write-ticket`](./skills/write-ticket/SKILL.md) turns that understanding into a ticket an executor can use without the old chat. Outcome and work come first. Substantial items have numbered headings with local **Do / Why / How / Verify** details. Agreed signatures, types, payloads, and fixed values stay in code blocks beside the owning work; consumers refer to one shared contract. Useful diagrams explain ordering or handoffs. Reasons, dependencies, blockers, and test decisions survive, while empty sections and repeated background are omitted. Backend-only work needs no UX section.

Every run ends with a [final report](./skills/rules/writing-style.md#final-report) that leads with status, state, and the next step. [Working updates](./skills/rules/writing-style.md#working-output) report findings, consequences, decisions, blockers, checks, and next steps without repeating the full context. The complete final ticket appears once; after an authorized tracker write, the response gives links, applied metadata, relationships, and any incomplete work. Build completion reports the delivered change and verification evidence, with failed or unrun checks explicit. Planned checks and narrative inspection are not reported as executed proof. Creating or extending tests still requires your explicit acceptance under [`testing.md`](./skills/rules/testing.md), while running relevant existing tests does not.

## Common paths

- Sync main into a branch: [Git sync only](./skills/rules/execution.md#git-sync-only), with a clean-sync stop
- Verify affected behavior: `/verification`, using [verification scope](./skills/rules/execution.md#verification-scope)
- Idea to keep → capture it in chat; a rough note does not create a ticket
- Implementation-ready ticket → `/write-ticket` researches, restates the intent, and settles decisions before writing the final ticket. Then use `/task` or explicitly choose `/gabriel-mode` for its worker review loop
- Big task with small PRs → `/write-ticket` creates a parent with reviewable child tickets, dependencies, and PR bases. Then ask: "Implement all children of <parent URL> and open stacked draft PRs." One request covers the stack; each child keeps its own checks and review.
- Add tests for finished work → `/verification` proposes headless E2E tests under [`testing.md`](./skills/rules/testing.md) and writes the ones you name (`tests 1`)
- Build a screen → `/task` (applies [`user-experience.md`](./skills/rules/user-experience.md) and `docs/design.md`)
- Ship a PR → [`skills/rules/shipping.md`](./skills/rules/shipping.md) (any agent, including a cloud agent). Every path that
  opens a GitHub PR follows the same ship contract: typed body and Change
  diagram.
- Ask several models for independent feedback → [`/council`](./skills/council/SKILL.md) uses the latest available releases of Opus, Sol, Grok and Gemini Neon at xhigh, followed by an Astra xhigh [challenger](./skills/council/challenger.md)
- Hillclimb a scoped outcome → `/hillclimb UI`, `/hillclimb performance`, or `/hillclimb evaluation`; add `with a council` for a panel on UI or performance. Evaluation is judged by an existing scorer, with no reviewer or council; authoring new tests or evals still needs acceptance
- Repeat review and authorized correction → [`/review-loop`](./skills/review-loop/SKILL.md), five rounds by default; unresolved required work ends with a choice to stop or authorize up to three more rounds
- Watch a PR → [`/babysit-pr`](./skills/babysit-pr/SKILL.md), one parent-owned watcher, latest-head readiness, cleanup before yielding, default stop unmerged
- Assess or revive an old PR → [`/takeover-pr`](./skills/takeover-pr/SKILL.md), relevance and current invariants before continue/rework/closure; preserve authorship and action permissions

Tool selection follows [harness-first discovery](./skills/rules/tooling.md#harness-first-discovery): before any script or workaround, agents search the harness's listed tools, deferred tools, MCP servers and skills for a direct tool, such as T3's preview tools for a browser. Live restrictions, required repository Playwright E2E/CI, and explicit user tool choices still apply.

Skill details live under [`skills/`](./skills/). Pack maintenance: [how-to.md](./how-to.md).

## License

MIT. See [LICENSE](./LICENSE).

## Community

- [Contributing](.github/CONTRIBUTING.md)
- [Code of Conduct](.github/CODE_OF_CONDUCT.md)
- [Security policy](.github/SECURITY.md)

Inspired by [Matt Pocock](https://github.com/mattpocock/skills).
