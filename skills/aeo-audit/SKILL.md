---
name: aeo-audit
description: Use when the user asks for an AEO or GEO audit, to measure how AI engines recommend or cite a product, to audit third-party citations and entity confusion, or to test coding-agent and MCP discoverability. Technical site fixes go to setup-ai-discovery; article drafting goes to write-seo-article; competitor llms.txt teardowns go to teardown-competitor-llms.
category: Web
---

# Run an AEO and GEO visibility audit

Run a repeatable, tool-agnostic Answer Engine Optimization (AEO / GEO) audit loop: research real buyer prompts, measure mentions, citations, and recommendations across AI engines, audit third-party authority and entity confusion, test coding-agent discoverability when relevant, and prioritize fixes by revenue impact.

## Read when

- Before starting: [visibility.md](../rules/visibility.md) for the product profile contract, fact safety, bilingual parity, and provenance honesty.
- For reusable prompt matrices, scoring tables, citation logs, and the devtool/MCP rubric: [reference.md](reference.md).
- Before using browser, search, or analytics tools: [harness-first discovery](../rules/tooling.md#harness-first-discovery).
- Before writing any automated test: [no-unrequested-tests.md](../rules/no-unrequested-tests.md).
- Before asking choices or replying: [Plain language](../rules/writing-style.md#plain-language), [Asking the user](../rules/writing-style.md#asking-the-user), and [final report](../rules/writing-style.md#final-report).

## Operating posture

1. **Tool-agnostic by design.** Work with whatever access the user has right now: direct engine APIs, manual consumer-app transcripts, web search tools, GSC/Bing exports, analytics exports (GA4, PostHog, server logs), or a local repo. Never require a paid AEO SaaS subscription.
2. **Separate verified measurement from unrun scope.** Only score engines, locales, and prompts you actually ran. Mark untested engines or consumer-app checks under `Not checked` with the reason.
3. **Keep jobs apart (SoC).** This skill diagnoses, measures, and prioritizes. Hand technical crawlability and `llms.txt` fixes to [`/setup-ai-discovery`](../setup-ai-discovery/SKILL.md), new or refreshed articles to [`/write-seo-article`](../write-seo-article/SKILL.md), GSC mining to [`/mine-gsc-queries`](../mine-gsc-queries/SKILL.md), and competitor `/llms.txt` teardowns to [`/teardown-competitor-llms`](../teardown-competitor-llms/SKILL.md).

## Process

### 1. Load product profile and build the buyer prompt set

Use [Buyer prompt matrix](reference.md#buyer-prompt-matrix).

1. Read `docs/visibility.md` (or repo docs + user inputs) for canonical product facts, pricing, locales, mandatory disclaimers, entity disambiguation, retired pages, and prohibited claims.
2. Research what buyers **actually ask AI assistants** (longer conversational questions, not only short search keywords):
   - Pull real wording from sales calls, support tickets, community threads (Reddit, forums), and GSC question/comparison queries ([`/mine-gsc-queries`](../mine-gsc-queries/SKILL.md)).
   - Test both industry jargon and plain buyer language.
   - Segment prompts by **persona**, **budget**, **country/locale**, and **use case**.
3. Build two strictly separated prompt pools:
   - **Discovery pool (non-branded):** `best X for Y`, `X vs Y`, `X alternatives`, `X pricing / total cost`, and workflow problem questions. Only this pool counts toward discovery share of voice.
   - **Branded accuracy pool:** Direct questions about your product's pricing, limits, data retention, hosting, integrations, and company identity. Use this pool strictly to catch wrong prices, invented features, retired pages, and entity confusion with namesake brands.

### 2. Measure across engines, modes, and regions

Use [Measurement scorecard](reference.md#measurement-scorecard).

1. Run the prompt set across the target engines available to the session (ChatGPT, Claude, Gemini, Perplexity, Google AI Mode / AI Overviews). Record run date, engine, model, region/locale, and whether each run used an **API** or the **consumer app** (API outputs can differ from consumer web search and personalization).
2. Test target countries and languages separately because recommendations and cited domains shift by locale.
3. For every discovery prompt answer, capture all **products named** and all **products explicitly recommended (in rank order)**, counting each product at most once per answer, and record four fields for your product **independently**:
   - **Mentioned:** product named anywhere in the answer.
   - **Cited:** your domain linked as a source URL.
   - **Recommended:** explicitly suggested as a pick (not merely listed or warned against).
   - **Position:** rank order among explicitly recommended options.
4. From the **Discovery pool only** (never including Branded pool rows), compute **Mention Share of Voice** and **Recommendation Share of Voice** separately per **(engine, mode, locale)** (one count per product per discovery answer; report `N/A (0 total)` if a denominator is zero), record average/median **recommendation position** when recommended, list **untracked competitors** discovered in answers, and isolate **zero-recommendation prompts** (discovery prompts where the engine makes no explicit product recommendation at all, giving only generic advice or a neutral unpicked list).
5. On the **Branded accuracy pool**, log every hallucinated feature, outdated price, missing mandatory disclaimer, dead URL citation, or namesake brand confusion.

### 3. Audit citations, third-party surfaces, and entity consistency

Use [Citation and entity log](reference.md#citation-and-entity-log).

1. Save every URL cited across the measured answers and tally which third-party domains dominate citations in the niche. Record **observable page traits** (structured tables, original benchmarks, community consensus, directory profiles) and label any inference about *why* an engine selected a URL, or any uncited source match, explicitly as a **hypothesis**.
2. Map concrete off-site actions (read-only audit recommendations; do not send outreach or edit external profiles during the audit):
   - **"Best X" listicles:** Note recurring articles AI keeps citing; prepare factual author outreach with verified numbers and clear product positioning.
   - **Competitor link-gap and unlinked brand mentions:** Identify authoritative domains citing or linking to competitors' comparison or resource pages that omit your product, plus unlinked mentions of your brand where a factual link request fits.
   - **Linkable-asset gaps:** Note observed niche examples where comparable original assets (public benchmarks, interactive calculators, or hands-on teardowns) are already cited or linked, and flag missing assets as **hypotheses** for earning third-party citations and backlinks.
   - **Community and video sources:** Capture specific Reddit threads and YouTube videos cited in answers.
   - **Directories and profiles:** Audit G2, Capterra, GitHub, Crunchbase, social bios, and app stores for stale pricing, dead links, or retired product descriptions.
3. **Enforce entity consistency:** Confirm your one-line company and product description matches across your site, `llms.txt`, JSON-LD, and third-party profiles. Where AI confuses you with an unrelated namesake or repeats a wrong claim, trace the claim to its cited URL (or mark an uncited match as a hypothesis) and route owned-source fixes to the owning workflow rather than editing files during a read-only audit.

### 4. Triage technical and content gaps

Do not duplicate the full technical or writing workflows here; check the signals and route fixes to the owning skill:

- **Technical signals -> [`/setup-ai-discovery`](../setup-ai-discovery/SKILL.md):** Blocked AI crawlers (`robots.txt` or Cloudflare/Vercel WAF challenges), content missing without JS, missing/stale `/llms.txt` or `/llms-full.txt`, wrong canonical origin, broken `hreflang`, uncrawlable pricing/limits, dead/retired URLs still cited, or zero AI bot hits in server logs.
- **Content signals -> [`/write-seo-article`](../write-seo-article/SKILL.md) and [`/teardown-competitor-llms`](../teardown-competitor-llms/SKILL.md):** Missing pages for top buyer questions, weak or outdated competitor comparisons, missing original benchmarks/data, stale pricing/feature/integration pages, pages **cited by AI without recommending your product** (tighten verdict, answer-first summary, and clear buyer-fit criteria), and outdated docs or changelogs.

### 5. Run the devtool, API, and MCP addendum (when applicable)

Skip this step if the product has no public API, SDK, CLI, or MCP server. Otherwise follow [Devtool and MCP check](reference.md#devtool-and-mcp-check):

1. Check whether coding agents recommend the product for relevant implementation tasks.
2. Run a clean **install-from-docs-only** test: provide only public docs URLs and verify whether an agent can authenticate, install the SDK or configure the MCP server, and complete one realistic task without human intervention.
3. Identify outdated code snippets, deprecated endpoints, or stale package versions that models keep copying; log fixes to docs, `openapi.json`, protocol-appropriate MCP discovery (`server/discover` and any Server Card endpoint defined by target clients), and `/llms-full.txt` for the owning workflow.
4. Schedule a rerun after every major API, SDK, or auth release.

### 6. Close the measurement loop

1. **Connect to business outcomes:** Track AI referrals, signups, and demos in the repo's analytics stack (GA4, PostHog, server referrer logs, and self-reported signup attribution). Separately, when comparable **branded-filtered property-level Google Search Console totals** are available (do not sum `query + page` rows or use capped row exports; [GSC data aggregation](https://support.google.com/webmasters/answer/7576553)), report directional branded search impressions and clicks alongside AI referrals as a practitioner brand-demand signal (mark `Not checked: branded-filtered GSC property totals unavailable` when only incomplete, page-level, or single-period data are available).
2. **Prioritize by revenue impact:** Fix in this order: (1) crawler/WAF blocks and wrong branded pricing/disclaimers, (2) high-intent comparisons and cited-but-not-recommended pages, (3) dominant third-party citation gaps, (4) zero-recommendation buyer questions.
3. **Ship and rerun:** After fixes ship through their owning skills, rerun the exact saved baseline prompt set under the same engine, mode, and locale conditions and record the before/after delta. Repeat on a regular cadence and whenever competitors or frontier models change materially.

## Output

Open with the [final report](../rules/writing-style.md#final-report) three-line header, then return:

1. **Audit scope and conditions:** Date, engines/models tested, API vs consumer mode, countries/locales, prompt count, and anything `Not checked`.
2. **Scorecard summary (segmented by engine, mode, and locale):** Discovery mention, citation, and recommendation rates, average/median **recommendation position**, separate **Mention Share of Voice** and **Recommendation Share of Voice** vs competitors (including newly discovered competitors), zero-recommendation gaps, and Branded accuracy defects.
3. **Citation, off-site, and entity findings:** Top cited domains, third-party outreach/correction list (including competitor link-gaps, unlinked mentions, and linkable-asset hypotheses), traced false claims, and branded search demand trend from comparable branded-filtered GSC property totals alongside AI referrals (or `Not checked: branded-filtered GSC property totals unavailable`).
4. **Devtool / MCP check** (if applicable, otherwise `Does not apply`).
5. **Prioritized fix queue:** Ranked by customer/revenue impact, tagging each item with its owning skill (`setup-ai-discovery`, `write-seo-article`, `teardown-competitor-llms`, or off-site outreach) and the exact baseline prompts to rerun after shipping.
