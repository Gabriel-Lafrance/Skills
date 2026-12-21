# Gabriel Lafrance Skills

Engineering skills and an always-on [`AGENTS.md`](./AGENTS.md) contract for any coding agent.

## Install

Give your agent this repo:

```text
Install the skills from https://github.com/Gabriel-Lafrance/Skills by following INSTALL.md
```

It asks where to install and which addons you want, then copies the files. Ask it the same way to update, add an addon, or remove the pack. Steps live in [INSTALL.md](./INSTALL.md).

| Part | What you get |
| --- | --- |
| Core ([`skills/`](./skills/)) | The rules, review, verification, tickets, PR watching, planning |
| `ui` addon ([`addons/ui/`](./addons/ui/)) | Motion, UI prototypes, data stress tests, UI craft rules |
| `seo` addon ([`addons/seo/`](./addons/seo/)) | SEO, AEO, and GEO audits, articles, discovery |

## How it works

[`AGENTS.md`](./AGENTS.md) is the always-on index and [`skills/rules/`](./skills/rules/) holds the rules it points to. Building and fixing need no skill: describe the work in plain words. The agent verifies each change by running it, reads "commit" as commit and push, and on a risky change notes it in the PR and asks whether you want a review loop. Tests are written only when you accept them.

## Skills

<!-- skills:start -->
| Skill | Pack | Description |
| --- | --- | --- |
| [`/babysit-pr`](./skills/babysit-pr/SKILL.md) | core | Use when the user asks to babysit, watch, or monitor a PR until its checks or reviews change. Watches and reports only. |
| [`/council`](./skills/council/SKILL.md) | core | Use when the user asks for a council or a panel of models to review code, compare alternatives, or give feedback. |
| [`/formal-verification`](./skills/formal-verification/SKILL.md) | core | Use only when the user asks for /formal-verification, to model-check a race, retry, state machine, parser, or unsafe code, to prove an invariant tests cannot reach, or to check that an existing formal model still matches the code. |
| [`/grill-me`](./skills/grill-me/SKILL.md) | core | Use when the user asks to be grilled, to challenge or stress-test an idea, or to settle decisions before a plan. Interviews and locks decisions in chat; writes no code. |
| [`/review-loop`](./skills/review-loop/SKILL.md) | core | Use only when the user asks for repeated review and correction rounds on a branch or PR, with their round count or three by default. Never starts on its own. A single pass goes to review. |
| [`/review`](./skills/review/SKILL.md) | core | Use when the user asks to review, check, or audit a branch, a diff, or a PR. Repeated review and fix rounds go to review-loop. |
| [`/statechart`](./skills/statechart/SKILL.md) | core | Use only when the user asks for /statechart, to model-check or draw a flow, protocol, service, or state machine as a checked statechart, or to show a bug as a path through states. |
| [`/test-audit`](./skills/test-audit/SKILL.md) | core | Use when the user asks to audit, prune, sweep, or clean up existing tests, or to find low-value ones. Not for writing new tests. |
| [`/verification`](./skills/verification/SKILL.md) | core | Use when the user asks to verify or prove a change works, to write or add tests, to run all repository tests, to prove the running app, a migration, an endpoint, or a job, or to audit the verification recipe and feature map. |
| [`/write-ticket`](./skills/write-ticket/SKILL.md) | core | Use when the user asks to write, file, open, draft, refine, or split an implementation-ready Linear or GitHub ticket or issue. Drafts in chat unless asked to write it. Never runs inside a build. |
| [`/aeo-audit`](./addons/seo/aeo-audit/SKILL.md) | seo | Use when the user asks for an AEO or GEO audit, to measure how AI engines recommend or cite a product, to audit third-party citations and entity confusion, or to test coding-agent and MCP discoverability. Technical site fixes go to setup-ai-discovery; article drafting goes to write-seo-article; competitor llms.txt teardowns go to teardown-competitor-llms. |
| [`/mine-gsc-queries`](./addons/seo/mine-gsc-queries/SKILL.md) | seo | Use when the user asks to mine Google Search Console queries, build GSC regex filters, or turn a GSC export into a prioritized SEO refresh and new-page backlog. Writing the resulting article goes to write-seo-article; cross-engine AI visibility audits go to aeo-audit. |
| [`/setup-ai-discovery`](./addons/seo/setup-ai-discovery/SKILL.md) | seo | Use when the user asks to audit, build, or submit a site's search and AI-agent discovery surface (robots.txt, WAF crawler checks, SSR HTML, sitemap, JSON-LD, llms.txt, llms-full.txt, OpenAPI/MCP metadata, or GSC, Bing, and Brave Search submission). Competitor teardowns go to teardown-competitor-llms; cross-engine AI visibility measurement goes to aeo-audit. |
| [`/teardown-competitor-llms`](./addons/seo/teardown-competitor-llms/SKILL.md) | seo | Use when the user asks to inspect a competitor's llms.txt or llms-full.txt, reverse-engineer their AI positioning, or build a verified counter-comparison brief. Writing the full article goes to write-seo-article; configuring your own llms.txt goes to setup-ai-discovery. |
| [`/write-seo-article`](./addons/seo/write-seo-article/SKILL.md) | seo | Use when the user asks to write, draft, or refresh an SEO or AEO article, guide, listicle, or comparison page using Google Search Console data and product facts. Query mining goes to mine-gsc-queries; competitor llms.txt analysis goes to teardown-competitor-llms; technical setup goes to setup-ai-discovery. |
| [`/animate`](./addons/ui/animate/SKILL.md) | ui | Use when the user asks to build or fix motion: an animation or transition, several elements moving together, or drag, swipe, hold, and sheet gestures that track the pointer. Reviewing, auditing, finding, or stripping motion goes to review-animations. |
| [`/break-ui`](./addons/ui/break-ui/SKILL.md) | ui | Use when the user asks to stress-test, break, or find edge cases in a component or screen with realistic worst-case data behind a dev-only toggle. Not for visual redesigns, new UI exploration, or motion audits. |
| [`/prototype`](./addons/ui/prototype/SKILL.md) | ui | Use when the user asks to prototype or explore multiple distinct UI directions for a component or view behind a live visual picker. Not for reviewing existing UI, stress-testing worst-case data, or implementing a single settled design. |
| [`/review-animations`](./addons/ui/review-animations/SKILL.md) | ui | Use when the user asks to review motion in a diff, audit a codebase's animations and plan fixes, find where motion is missing, or remove or tone down excess animation. Building or fixing a specific animation goes to animate; general code review goes to review. |
<!-- skills:end -->

## Common asks

- "Write a ticket for X": `/write-ticket`, then ask to implement it.
- "Implement all children of <parent URL> and open stacked draft PRs."
- "Review my branch": `/review`. Repeated fix rounds: `/review-loop`.
- "Prove it works": `/verification`.
- "Stress-test this plan": `/grill-me`.
- "Get a second opinion from several models": `/council`.

## License and community

MIT, see [LICENSE](./LICENSE) and [ATTRIBUTIONS.md](./ATTRIBUTIONS.md). [Contributing](.github/CONTRIBUTING.md), [Code of Conduct](.github/CODE_OF_CONDUCT.md), [Security policy](.github/SECURITY.md). Maintaining the pack: [how-to.md](./how-to.md).

Inspired by [Matt Pocock](https://github.com/mattpocock/skills).
