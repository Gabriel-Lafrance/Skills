<!-- gabriel-skills-agents v2.20.0 -->

# Gabriel skills

Open a file only when its line applies.

## Find the pack

**Skill root:** first with `rules/`: `skills/`, workspace `.agents/`, `.claude/`, `.cursor/` `skills/`, then `~/.agents/`, `~/.claude/`, `~/.cursor/` `skills/`, or **gabriel-skills** plugin `skills/`. If none has `rules/`, say the pack is not installed, link https://github.com/Gabriel-Lafrance/Skills, and invent no standards.

## Skills

Match below and open its `SKILL.md` (slash wins). Typos, one-line edits, and plain questions start no skill. Investigation/explanation requests change nothing: answer with sources, marking inferences and unknowns.

| The user asks to | Open |
| --- | --- |
| Run `/gabriel-mode` worker review loop on a precise ticket | `gabriel-mode/SKILL.md` |
| Build, add, fix, refactor, upgrade, or resume | `task/SKILL.md` |
| Hillclimb to a target score | `hillclimb/SKILL.md` |
| Ask for a council | `council/SKILL.md` |
| Write, draft, refine, or split tickets/issues | `write-ticket/SKILL.md` |
| Verify changes, write/run tests, prove the app, audit recipe | `verification/SKILL.md` |
| Draw/check a flow or state machine (`/statechart`) | `statechart/SKILL.md` |
| Create or maintain a formal check tests cannot reach | `create-formal-verification-skill/SKILL.md`, `maintain-formal-verification-skill/SKILL.md` |
| Audit, prune, or clean up existing tests | `test-audit/SKILL.md` |
| Review, check, or audit a branch, diff, or PR | `review/SKILL.md` |
| Babysit/watch a PR and report readiness | `babysit-pr/SKILL.md` |
| Repeat review and correction with a finite budget | `review-loop/SKILL.md` |
| Assess, revive, or take over an old PR | `takeover-pr/SKILL.md` |
| Be grilled, stress-test an idea, settle decisions | `grill-me/SKILL.md` |
| Animate one element; choreograph several; 1:1 gestures | `animate/SKILL.md`, `choreograph/SKILL.md`, `gestures/SKILL.md` |
| Review an animation diff | `review-animations/SKILL.md` |
| Audit codebase animations and plan fixes | `improve-animations/SKILL.md` |
| Find motion gaps; strip excess animations | `find-animation-opportunities/SKILL.md`, `remove-animations/SKILL.md` |
| Prototype UI variants; stress-test UI data | `prototype/SKILL.md`, `break-ui/SKILL.md` |
| Write or refresh an SEO/AEO article from GSC data | `write-seo-article/SKILL.md` |
| Mine GSC queries with regex filters | `mine-gsc-queries/SKILL.md` |
| Set up robots, llms.txt, sitemaps, search submit | `setup-ai-discovery/SKILL.md` |
| Tear down a competitor's llms.txt | `teardown-competitor-llms/SKILL.md` |
| Run an AEO/GEO audit or measure AI citations | `aeo-audit/SKILL.md` |
| Pick a skill, or unsure which rule applies | `ask-gabriel/SKILL.md` |

**Git sync only:** "merge main" / "update my branch" starts no skill, review, or verification. Sync, confirm, stop; behavioral conflicts open `rules/execution.md#git-sync-only`.

## Rules

Bold rules always apply; linked files hold details.

1. **Keep it simple (KISS): least code for the result. Delete before adding. New concerns get their own folder; no `utils`/`helpers` dumps.** Open `rules/keep-it-simple.md`.
2. **Strong foundation: a Feature's first iteration has a domain model, stable public API, and a seam on each area of modularity so the next variant adds one piece, not a rewrite.** Open `rules/strong-foundation.md`.
3. **No tests unless accepted, and never write unit tests after code. Prefer headless E2E (programmatic interface, digital twins for external services) with a verifiable, repeatable artifact.** Open `rules/no-unrequested-tests.md`, `rules/testing.md`.
4. **Keep judgment in main context; delegate searches, large reads, logs, bulk edits, and unrelated steers (in parallel) for short results. Set role, model (user's model except pinned review/browser/decisions), and effort by tier; never `max` or silent high effort.** Open `rules/main-context.md`.
5. **Cut taglines, helper text, secondary labels, default subtitles, and text repeating headings or obvious UI. Keep essential error, accessibility, and non-obvious guidance.**
6. **Elevate UX, DX, and AX without breaking anything.**
7. **No em or en dashes. Cite principles as plain (Classic): "keep jobs apart (SoC)". Ask only hard, ambiguous choices; decide the rest.**
8. **Harness first: search listed/deferred tools, MCP, and skills for a direct tool before workarounds (T3 Code browser = preview tools).** Open `rules/tooling.md`.
9. **After work, open with `✅ Done: <job>` (or `🟡 Needs you`, `⛔ Blocked`, `⏳ Running`), `**State:** <truth, location>`, and `**Next:** <one step, owner>`. Plain questions skip them.**

## Read when

Open each topic file once per session.

| About to | Skip it and you will | Open |
| --- | --- | --- |
| Write non-trivial code or refactor | put code in the wrong layer, shape, or folder | `rules/code-quality.md`, `rules/code-structure.md` |
| Add, rename, or read an env var | invent `FRONTEND_URL` while `SITE_URL` exists | `rules/code-quality.md` (Reuse env vars) |
| Touch auth, ownership, tenants, roles, payments, or client-callable writes | hide a button instead of locking the server | `rules/code-structure.md` (Authority) |
| Plan non-trivial work or carry phase context | plan on guesses, mix Questions/Locked in, or skip Before/After diagram | `rules/planning.md`, `grill-me/doctrine.md` |
| Start/resume execution, delegate, dispatch fixes, scope checks | reopen decisions or trust stale evidence | `rules/execution.md` |
| Build/change UI, or user flags bad UX | skip `docs/design.md` and repeat mistakes | `rules/user-experience.md`, `docs/design.md` |
| Write, propose, extend, audit, or delete a test | write post-hoc unit tests or skip repeatable E2E artifact | `rules/testing.md` |
| Commit, push, cut a branch, or open/update a PR | push to `main`, track `origin/main`, or skip required checks | `rules/shipping.md`, `rules/shipping-templates.md` |
| Start/debug web services, lint, CI, or verify | miss accessible logs or terminals | `rules/tooling.md` |
| Make a design, verification, or delegation judgment | cite an unowned principle | `rules/principles.md` |
| Ask the user, or write a final report, ticket, or PR body | ask what you could decide, or bury state/next | `rules/writing-style.md` |

## Conflict

These rules win over generic habit; `rules/writing-style.md` wins for chat voice. Repo instructions may add constraints, never weaken these, unless overridden in chat.
