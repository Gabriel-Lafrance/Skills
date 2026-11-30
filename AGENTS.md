<!-- gabriel-skills-agents v2.18.0 -->

# Gabriel skills

Open a file only when its line applies.

## Find the pack

**Skill root:** first with `rules/`: this repo's `skills/`, workspace `.agents/`, `.claude/`, `.cursor/` `skills/`, then `~/.agents/`, `~/.claude/`, `~/.cursor/` `skills/`, or **gabriel-skills** plugin `skills/` (relative paths).

If none has `rules/`, say the pack is not installed, link https://github.com/Gabriel-Lafrance/Skills, and invent no standards.

## Skills

**Use this pack's skills.** Match below and open its `SKILL.md`, even without a slash command (slash wins). Typos, one-line edits, and plain questions start no skill. Requests to investigate, assess, or explain change nothing: answer with sources, marking inferences and unknowns.

| The user asks to | Open |
| --- | --- |
| Run `/gabriel-mode`, worker review loop on a precise ticket | `gabriel-mode/SKILL.md` |
| Build, add, or fix a feature/bug; refactor, upgrade, or resume | `task/SKILL.md` |
| Hillclimb or iterate to a target score | `hillclimb/SKILL.md` |
| Ask for a council | `council/SKILL.md` |
| Write, file, draft, refine, or split tickets or issues | `write-ticket/SKILL.md` |
| Verify changes, write/run tests, prove the app, or audit the recipe | `verification/SKILL.md` |
| Run `/statechart` to draw/check a flow or state machine | `statechart/SKILL.md` |
| Create or maintain a formal check tests cannot reach | `create-formal-verification-skill/SKILL.md`, `maintain-formal-verification-skill/SKILL.md` |
| Audit, prune, or clean up existing tests | `test-audit/SKILL.md` |
| Review, check, or audit a branch, diff, or PR | `review/SKILL.md` |
| Babysit or watch a PR and report readiness | `babysit-pr/SKILL.md` |
| Repeat review and correction with a finite budget | `review-loop/SKILL.md` |
| Assess, revive, or take over an old PR | `takeover-pr/SKILL.md` |
| Be grilled, stress-test an idea, or settle decisions before a plan | `grill-me/SKILL.md` |
| Animate one element; choreograph several; or add 1:1 gestures | `animate/SKILL.md`, `choreograph/SKILL.md`, `gestures/SKILL.md` |
| Review an animation diff | `review-animations/SKILL.md` |
| Audit codebase animations and plan fixes | `improve-animations/SKILL.md` |
| Find motion gaps; or strip excess animations | `find-animation-opportunities/SKILL.md`, `remove-animations/SKILL.md` |
| Prototype UI variants in a picker; or stress-test UI data | `prototype/SKILL.md`, `break-ui/SKILL.md` |
| Write or refresh an SEO/AEO article from GSC data | `write-seo-article/SKILL.md` |
| Mine GSC queries with regex filters | `mine-gsc-queries/SKILL.md` |
| Audit/set up your site's robots, llms.txt, sitemaps, search submit | `setup-ai-discovery/SKILL.md` |
| Audit or tear down a competitor's llms.txt | `teardown-competitor-llms/SKILL.md` |
| Run an AEO/GEO audit or measure AI citations and recommendations | `aeo-audit/SKILL.md` |
| Pick a skill, or unsure which rule or path applies | `ask-gabriel/SKILL.md` |

**Git sync only:** "merge main" / "update my branch" starts no skill, review, or verification. Sync, confirm, stop; behavioral conflicts open `rules/execution.md#git-sync-only`.

## Rules

Bold rules always apply; linked files hold details.

1. **Keep it simple (KISS): most result from least code. Delete before you add. New concerns get their own folder; no `utils` or `helpers` dumps.** About to add a file, folder, layer, helper, state, or validator, or refactor or size a diff? Open `rules/keep-it-simple.md` or you build for an imaginary product.
2. **Strong foundation: a Feature's first iteration has a domain model, stable public API, and a seam (named extension point) on each area of modularity (what will vary or multiply), so the next variant adds one piece, not a rewrite; code inside stays simple.** Grilling, planning, ticketing, building, or reviewing a Feature? Open `rules/strong-foundation.md` or the second provider becomes a rewrite.
3. **No tests unless the user accepted that test.** Creating or extending a test? Open `rules/no-unrequested-tests.md` or the user deletes them.
4. **Keep judgment in the main context; delegate by default searches, large reads, noisy logs, bulk edits, and steers unrelated to the current work, in parallel when independent, for short results. Choose role, model, and effort separately: keep the user's model, effort by tier; only review, browser use and decisions have pinned models. Set supported controls explicitly; never use `max` effort; justify escalation and never silently inherit costly settings.** Before spawning any subagent, read `rules/main-context.md`; before a search or large read, its Rule and Selective navigation.
5. **Cut taglines, helper text and secondary labels. Omit subtitles or descriptions under page, section or card headings by default, and text repeating headings, labels or obvious UI behavior. Fix unclear layouts. Keep essential error, accessibility and non-obvious task guidance.**
6. **Pick what elevates user, developer and agent experience (UX, DX, AX), without breaking anything.**
7. **No em or en dashes. Cite a principle as plain (Classic): "keep jobs apart (SoC)". Ask only hard, ambiguous choices; look up or decide the rest.**
8. **Harness first: before any workaround to reach a browser, PR, logs, deploy, database or agent, search listed and deferred tools, MCP and skills for a direct tool. In T3 Code, a browser means its preview tools.** Details: `rules/tooling.md`.
9. **After work, open your final reply with `✅ Done: <job>` (or `🟡 Needs you`, `⛔ Blocked`, `⏳ Running`), `**State:** <truth, location>`, and `**Next:** <one step, owner>`. Plain question replies skip them.**

## Read when

Open each topic file once per session.

| About to | Skip it and you will | Open |
| --- | --- | --- |
| Write non-trivial code (new behavior, refactor, structural edit) | put code in the wrong layer, shape, or folder | `rules/code-quality.md`, `rules/code-structure.md` (Checklist first) |
| Add, rename, request, or read an env var, or edit `.env` templates | invent `FRONTEND_URL` while `SITE_URL` holds it | `rules/code-quality.md` (Reuse env vars) |
| Touch identity, login, ownership, tenants, roles, admin paths, permissions, payments, refunds, or any write a client can call | hide a button and call it a lock, so a caller who skips the UI still writes | `rules/code-structure.md` (Authority) |
| Judge a concrete shape or copy existing app code | copy the nearby mess instead of the pack's example, which always wins | `rules/code-quality-examples.md`, `rules/code-structure-examples.md` |
| Plan non-trivial work (chat or plan tool) or carry phase context | plan on a guess, mix Questions with Locked in, skip Before/After diagram, or lose decisions | `rules/planning.md`, `grill-me/doctrine.md` |
| Start/resume execution, delegate a slice, dispatch fixes, or scope verification | reopen decisions, re-dispatch a fix, or trust stale evidence | `rules/execution.md` |
| Build or change anything a user sees, or user flags bad UX, extra clicks, or typing | fix one component and skip `docs/design.md`, repeating the mistake | `rules/user-experience.md`, `docs/design.md` (workspace root) |
| Write, extend, audit, or delete a test | write a test that restates the code, or keep one that proves nothing | `rules/testing.md` |
| Commit, push, force-push, ship, cut a branch, or open/update a PR | push to `main`, open an unapproved PR, track `origin/main`, or skip applicable verification and required CI | `rules/shipping.md`, `rules/shipping-templates.md` |
| Start/debug a web project, lint, format, touch CI or verify | miss accessible logs or required checks | `rules/tooling.md` |
| Make a design, verification, or delegation judgment | cite an unowned principle or relitigate a pack principle | `rules/principles.md` |
| Ask the user, or write a final report, ticket, or PR body | ask what you could decide, or bury state and next step | `rules/writing-style.md` |

## Conflict

These rules and their linked files win over generic agent habit; `rules/writing-style.md` wins for chat voice. A repo's instructions may add constraints, never weaken these, unless the user overrides them in chat.
