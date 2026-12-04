# Attribution

The visibility skills (`write-seo-article`, `mine-gsc-queries`, `setup-ai-discovery`, `teardown-competitor-llms`, `aeo-audit`) and shared rule file (`skills/rules/visibility.md`) use original wording for this pack (checked on 2026-11-28), synthesizing public workflow notes from Andrei Saioc (`@asaio87`, GSC-linked SEO article workflow), Jake Ward (`@jakezward`, GSC custom RE2 regex filters), Hridoy Reh (`@hridoyreh`), Rubel (`@builtwithrubel`), and Ron Chumaceiro (`@ronchumaceiro`) on Brave/Bing submission, Jam (`@spreadjam`, DIY AEO checklist via `@vinikloppel`, vendor pitch omitted), Waqas (`@googlewaqas`, competitor `/llms.txt` teardown), and the community [`llmstxt.org`](https://llmstxt.org/) convention. Platform claims are checked against primary vendor documentation and unverified heuristics are labeled explicitly in `skills/rules/visibility.md`. No upstream skill text or tool pitch is vendored.

The UI craft, mobile WebView, animation, prototyping, and UI stress-testing skills and rules are adapted from
[emilkowalski/skills at 64eb3de](https://github.com/emilkowalski/skills/tree/64eb3deb9a5fbfa041faf783e0bc3fd635872e9c)
(MIT, copyright 2026 Emil Kowalski), checked on 2026-11-28. The upstream
[MIT license notice](third-party/emilkowalski-skills-LICENSE.txt) is retained
under `third-party/`, bundled as [skills/rules/emilkowalski-skills-LICENSE.txt](skills/rules/emilkowalski-skills-LICENSE.txt),
and shipped as `LICENSE.txt` inside each of the 9 adapted skill directories so
standalone `npx skills` installs carry the notice.

- **Adapted workflow skills (9):** `animate`, `choreograph`, `gestures`,
  `review-animations`, `improve-animations`, `find-animation-opportunities`,
  `remove-animations`, `prototype`, and `break-ui`. Skill text and supporting
  references (`RECIPES.md`, `STANDARDS.md`, `AUDIT.md`, `PLAN-TEMPLATE.md`,
  `PICKER.md`, `CATALOG.md`) are adapted to this pack's anatomy, review
  contract (`Fix now` / `Follow-up` / `Optional nit`, stable IDs, no findings
  cap, Sol 6.2 `xhigh` reviewer pin), stateless-by-default planning, delegation
  rules, temporary scaffold cleanup, and no-unrequested-tests contract.
- **Synthesized rules (`skills/rules/`):** `ui-craft.md` (non-overlapping UI
  polish, typography, translucent surfaces, and component micro-interactions
  from `emil-design-eng`, `apple-design`, and `ui-cheatsheet.md`),
  `mobile-web.md` (`mobile-native` plus condensed platform-agnostic mobile
  motion, gesture, scroll, and haptics principles from `animate-expo` tailored
  for mobile web, PWAs, and Tauri mobile WebViews), `animation-performance.md`
  (`animation-performance` plus list virtualization from
  `performance-cheatsheet.md`), and `animation-vocabulary.md` (the 12-category
  motion glossary).
- **Not included:** `ask-emil` (covered by `ask-gabriel` and `AGENTS.md`),
  `learn-taste` (covered by `ux:blend-edits` on `docs/design.md`),
  `write-swift`, `ask-sonner`, `pick-ui-library`, and React Native / Expo APIs
  from `animate-expo`.

The headless E2E verification rule (proving it works is the bottleneck, never writing unit tests after code, driving complex features through a programmatic interface rather than UI, replacing external services with local digital-twin servers via base-URL swaps, and producing a verifiable, repeatable artifact at the end of every E2E run) uses original wording informed by Vox (`@Voxyz_ai`, [post](https://x.com/Voxyz_ai/status/2128111953633566855), checked on 2026-12-02), reconciled with this pack's test-consent rules and the `pstack` verification and behavior-testing skills below.

The formal verification skills and the verification upgrades are adapted from
[pstack at b4a4f61](https://github.com/cursor/plugins/tree/b4a4f6151b8e77f8d71045f09f553a733cf0ed37/pstack)
and [backnotprop/pstack at 940b566](https://github.com/backnotprop/pstack/tree/940b566aa2e4443507342e225640a2c7bc4f0377)
(MIT, copyright 2026 Lauren Tan), checked on 2026-11-16 and 2026-12-02. The upstream
[MIT license notice](skills/statechart/LICENSE.txt) ships with the engine.

- `statechart`: the TLA+ checking and chart process, its report and render
  detail, and the chart engine in `skills/statechart/scripts/`, which is the
  one verbatim copy in this pack: 29 source files copied byte for byte,
  launcher executable bit kept. The upstream `scripts/test/` corpus (377
  files, about 3.6 MB) is not vendored; how to run it and re-vendor lives in
  `skills/statechart/reference.md`. Skill text is rewritten to this pack's
  anatomy and stays explicit-start (`disable-model-invocation: true`).
- `create-formal-verification-skill` and
  `maintain-formal-verification-skill`: adapted with light edits. Generated
  project skills land in the skill root the target repo already uses instead
  of upstream's fixed `.cursor/skills/` path.
- `verification` and `skills/rules/testing.md`: proof standards, the recipe,
  the per-feature map, the maintenance pass, the two-edit behavior-testing rule,
  and the test-first (TDD) exception are reconciled from `create-verification-skill`,
  `maintain-verification-skill`, `principle-prove-it-works`,
  `principle-test-behavior-not-implementation`, `tdd`, and
  `docs/guide/06-verify-and-ship.md`. The feature map lives at
  `docs/verification/features/` in the app instead of inside a generated skill,
  maintenance corrections stay behind this pack's recipe-write consent, and
  test-first (TDD) requires explicit pre-code user request or acceptance so it
  never conflicts with the ban on post-hoc unit tests or `no-unrequested-tests.md`.

PR lifecycle and harness refinements use original wording informed by
[t3dotgg/tstack at 7de017b](https://github.com/t3dotgg/tstack/tree/7de017b3fc9d50c03cf3ecb98fb71e0ca65a78bd/skills),
checked on 2026-10-26: `babysit-pr` (parent-owned watch and cleanup), `sol-loop`
(finite review rounds), `modernize` (intent before branch refresh), `takeover`
(authorship and current relevance), and `file-pr` (problem and outcome first).
The pack retains its own review, permissions, no-force-push and draft shipping
contracts. No upstream orchestration script or full skill is vendored. The
upstream [MIT license notice](third-party/tstack-LICENSE.txt) is retained
separately from runtime instructions.

Council is adapted from [tstack council at 1085050](https://github.com/t3dotgg/tstack/blob/1085050f3baed1ac724caa4a8166145fb2ac88af/skills/council/SKILL.md),
checked against current `main` on 2026-11-04. It retains the multi-provider
panel, independent read-only feedback, ratings and round reporting. Our version
uses a fixed four-provider xhigh panel, finite budget, evidence and finding rules,
test consent, and explicit authority for corrections and PR writes. The existing
tstack MIT notice above covers this adaptation; no full upstream skill is
vendored. Current upstream has no standalone hillclimb skill.

The Evaluation variant and UI comparison refinements also draw on Theo's
[Agents Sucked At UI (Until Today)](https://www.youtube.com/watch?v=xq0eB8vxeqk),
published 2026-11-03: subjective comparisons, reference/target-score bias, and
correctness-first optimization followed by reducing instruction context. These
are original instructions for this pack; no transcript or evaluator is copied.

T3 adaptation facts were checked against
[orchestration instructions](https://github.com/pingdotgg/t3code/blob/e762f09e265b31607261ead2b4517c467ff59c28/packages/provider-core/src/server/orchestrationInstructions.ts),
[MCP lifecycle documentation](https://github.com/pingdotgg/t3code/blob/e762f09e265b31607261ead2b4517c467ff59c28/docs/orchestration-v2/orchestrator-mcp-server.md),
and [source-control watch documentation](https://github.com/pingdotgg/t3code/blob/e762f09e265b31607261ead2b4517c467ff59c28/docs/user/source-control.md)
at `e762f09`, checked on 2026-10-26. These are provenance, not frozen tool
schemas: the installed live harness instructions, capabilities and permissions
govern. No T3 source code is copied.

Architecture and navigation refinements use original wording informed by [Matt Pocock's architecture investigation](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md) (friction, deep public boundaries, and change locality; [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE), copyright 2026 Matt Pocock) and [Aider's repository map documentation](https://aider.chat/docs/repomap.html) (relevant paths, symbols, and signatures before implementation detail), checked on 2026-10-05. No upstream text, automatic map, report workflow, or tooling dependency is vendored; this pack uses its existing scoped chat handoffs and authorization rules.

Grill guidance uses original wording informed by [Matt Pocock's grilling skill](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md), checked on 2026-10-05: prerequisite-aware rounds, environment fact lookup, recommendations, and recomputing dependent choices after replies. [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE), copyright 2026 Matt Pocock. No upstream text or tool-specific workflow is vendored. This pack retains its existing announce-only lock, test permissions, and user control over stopping or deferring.

Ticket and working-output guidance uses original wording informed by these methods, checked on 2026-10-05. No upstream template or workflow is vendored; runtime rules are self-contained.

- [Superpowers writing-plans](https://github.com/obra/superpowers/blob/main/skills/writing-plans/SKILL.md): specify affected files, interfaces, fixed values, and observable verification instead of leaving consequential choices implicit.
- [spec-kit tasks template](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md): group work by outcome and use item IDs to make dependencies readable.
- [GSD summary template](https://github.com/gsd-build/get-shit-done/blob/main/get-shit-done/templates/summary.md): lead summaries with delivered outcomes, evidence, decisions, and remaining work.

Provenance for maintainers, not agent workflow instructions. The UX integration uses original wording and selectively synthesizes the ideas below; no upstream skill, checklist, or implementation is vendored. Sources were checked on 2026-10-03.

- [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/477bcb28c9812b385cb51a4605ddf30d7b2266e2/.claude/skills/ui-ux-pro-max/SKILL.md) and [UX guidelines](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/477bcb28c9812b385cb51a4605ddf30d7b2266e2/src/ui-ux-pro-max/data/ux-guidelines.csv): scoped retrieval, redundant entry, control semantics, and feedback. [MIT](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/477bcb28c9812b385cb51a4605ddf30d7b2266e2/LICENSE), copyright 2024 Next Level Builder.
- [Impeccable references](https://github.com/pbakaus/impeccable/tree/e103efe779e2dd01274dabae83531fef00bf2563/skill/reference) (`distill`, `critique`, `operate`, `new-work`, `harden`): purposeful actions, familiar operational UI, reuse, and recovery. [Apache 2.0](https://github.com/pbakaus/impeccable/blob/e103efe779e2dd01274dabae83531fef00bf2563/LICENSE), copyright 2025 Paul Bakaus.
- [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/e3d624baaf29dc1fc645aff3e38f03e564d2d6b1/command.md): state, navigation, keyboard, and focus checks. [MIT](https://github.com/vercel-labs/web-interface-guidelines/blob/e3d624baaf29dc1fc645aff3e38f03e564d2d6b1/LICENSE), copyright 2025 Vercel Labs.
- [Anthropic frontend-design](https://github.com/anthropics/skills/blob/8a1541c4a3ffa5a20a5a91de0dcf3f0bab1d1ef4/skills/frontend-design/SKILL.md): brief, visual hierarchy, type, spacing, and rendered critique. [Apache 2.0](https://github.com/anthropics/skills/blob/8a1541c4a3ffa5a20a5a91de0dcf3f0bab1d1ef4/skills/frontend-design/LICENSE.txt).

Add-ons in [`scripts/addons.txt`](./scripts/addons.txt) are not adapted or vendored. `scripts/install.sh --with-addons` installs each one from its upstream repo with the skills CLI, under the upstream license: [draw-icons](https://skills.ronykax.com/draw-icons) from [ronykax/skills](https://github.com/ronykax/skills), [Apache 2.0](https://github.com/ronykax/skills/blob/main/LICENSE), checked on 2026-11-30. No add-on text ships in this pack or its plugins.
