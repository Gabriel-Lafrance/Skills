<!-- gabriel-skills-agents -->

# Gabriel skills

Open a file only when its line applies.

## Find the pack

**Skill root:** first with `rules/`: `skills/`, workspace `.agents/`, `.claude/`, `.cursor/` `skills/`, then `~/.agents/`, `~/.claude/`, `~/.cursor/` `skills/`. If none has it, say the pack is not installed and invent no standards. To install, update, or add an addon, follow https://github.com/Gabriel-Lafrance/Skills/blob/main/INSTALL.md.

## Skills

Ordinary build and fix work needs no skill: follow the rules. Otherwise match below and open its `SKILL.md` (slash wins). Typos, one-line edits, and plain questions start no skill. `ui` and `seo` addon rows apply when installed (in the pack repo: `addons/`). Investigation/explanation requests change nothing: answer with sources, marking inferences and unknowns.

| The user asks to | Open |
| --- | --- |
| Ask for a council | `council/SKILL.md` |
| Write, draft, refine, or split tickets/issues | `write-ticket/SKILL.md` |
| Verify changes, write/run tests, prove the app, audit recipe | `verification/SKILL.md` |
| Draw/check a flow or state machine (`/statechart`) | `statechart/SKILL.md` |
| Create or maintain a formal check tests cannot reach | `formal-verification/SKILL.md` |
| Audit, prune, or clean up existing tests | `test-audit/SKILL.md` |
| Review, check, or audit a branch, diff, or PR | `review/SKILL.md` |
| Babysit/watch a PR and report readiness | `babysit-pr/SKILL.md` |
| Repeat review and correction with a finite budget | `review-loop/SKILL.md` |
| Be grilled, stress-test an idea, settle decisions | `grill-me/SKILL.md` |
| Build or fix motion: animation, choreography, gestures | `animate/SKILL.md` |
| Review, audit, add where missing, or strip motion | `review-animations/SKILL.md` |
| Prototype UI variants; stress-test UI data | `prototype/SKILL.md`, `break-ui/SKILL.md` |
| Write or refresh an SEO/AEO article from GSC data | `write-seo-article/SKILL.md` |
| Mine GSC queries with regex filters | `mine-gsc-queries/SKILL.md` |
| Set up robots, llms.txt, sitemaps, search submit | `setup-ai-discovery/SKILL.md` |
| Tear down a competitor's llms.txt | `teardown-competitor-llms/SKILL.md` |
| Run an AEO/GEO audit or measure AI citations | `aeo-audit/SKILL.md` |

**Git sync only:** "merge main" / "update my branch" starts no skill, review, or verification. Sync, confirm, stop; behavioral conflicts open `rules/execution.md#git-sync-only`.

## Rules

Bold rules always apply, to any codebase: services, CLIs, libraries, systems, games, mobile, and web. Linked files hold details.

1. **Keep it simple (KISS, YAGNI): the least code that solves the real problem. Subtract before adding; give each concern a home named for its domain, never a `utils`/`helpers` dump.** Open `rules/keep-it-simple.md`.
2. **Design for change (SOLID, DRY): model the domain, give what varies a seam, give similar things one abstraction, and use settled patterns that suit the need.** Open `rules/strong-foundation.md`.
3. **No tests unless accepted, and never write unit tests after code. Prefer headless E2E (programmatic interface, digital twins for external services) with a verifiable, repeatable artifact.** Open `rules/no-unrequested-tests.md`, `rules/testing.md`.
4. **Verify every change by running it. When possible, show proof or a visual of the completed result.** Open `rules/execution.md#verification-scope`.
5. **Keep judgment in main context; delegate large separable searches, reads, logs, bulk edits, and unrelated steers (in parallel) for short results. Set role, model (user's model except pinned review/browser/decisions), and effort by tier; never `max` or higher, or silent high effort.** Open `rules/main-context.md`.
6. **In any interface, every word earns its place: keep error, accessibility, and non-obvious guidance; drop taglines, helper text, default subtitles, and repeated labels.**
7. **Elevate UX, DX, and AX without breaking anything.**
8. **No em or en dashes. Cite principles as plain (Classic): "keep jobs apart (SoC)". Ask only hard, ambiguous choices; decide the rest.**
9. **In T3 Code, do browser work with the preview tools.** Open `rules/t3-code.md`.
10. **After work, open with `✅ Done: <job>` (or `🟡 Needs you`, `⛔ Blocked`, `⏳ Running`), `**State:** <truth, location>`, and `**Next:** <one step, owner>`. Plain questions skip them.**

## Commit, push, and PR

- **A request to commit means commit and push** the branch, never a protected one unless the repo ships solo.
- **Risky change** (auth, money, data migration, concurrency, public contracts, hard to roll back): note the risk in the PR and ask whether the user wants a review loop to confirm it works.

Open `rules/shipping.md`.

## Read when

Open each topic file once per session.

| About to | Skip it and you will | Open |
| --- | --- | --- |
| Write non-trivial code or refactor | put code in the wrong layer, shape, or folder | `rules/code-quality.md`, `rules/code-structure.md` |
| Add, rename, or read an env var or config key | invent `FRONTEND_URL` while `SITE_URL` exists | `rules/code-quality.md` (Reuse env vars) |
| Touch auth, ownership, tenants, roles, payments, or input crossing a trust boundary | trust the caller instead of the data's owner | `rules/code-structure.md` (Authority) |
| Plan non-trivial work or carry phase context | plan on guesses, mix Questions/Locked in, or skip Before/After diagram | `rules/planning.md`, `grill-me/doctrine.md` |
| Start/resume execution, delegate, dispatch fixes, scope checks | reopen decisions or trust stale evidence | `rules/execution.md` |
| Build/change a user interface, or user flags bad UX | skip `docs/design.md` and repeat mistakes | `rules/user-experience.md`, `docs/design.md` |
| Write, propose, extend, audit, or delete a test | write post-hoc unit tests or skip repeatable E2E artifact | `rules/testing.md` |
| Commit, push, cut a branch, or open/update a PR | push to `main`, track `origin/main`, or skip required checks | `rules/shipping.md`, `rules/shipping-templates.md` |
| Run, debug, build, lint, or CI | start duplicate processes or miss logs | `rules/tooling.md` |
| Ask the user, or write a final report, ticket, or PR body | ask what you could decide, or bury state/next | `rules/writing-style.md` |

## Conflict

These rules win over generic habit; `rules/writing-style.md` wins for chat voice. Repo instructions may add constraints, never weaken these, unless overridden in chat.
