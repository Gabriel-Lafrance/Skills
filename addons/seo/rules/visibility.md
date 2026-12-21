# Visibility standards (SEO, AEO, and GEO)

Cite keys: `visibility:product-profile`, `visibility:fact-safety`, `visibility:bilingual-parity`, `visibility:crawlable-truth`, `visibility:provenance`, `visibility:voice`.

Shared ground rules for the five visibility skills: [`/write-seo-article`](../write-seo-article/SKILL.md), [`/mine-gsc-queries`](../mine-gsc-queries/SKILL.md), [`/setup-ai-discovery`](../setup-ai-discovery/SKILL.md), [`/teardown-competitor-llms`](../teardown-competitor-llms/SKILL.md), and [`/aeo-audit`](../aeo-audit/SKILL.md). Keep product-specific facts in the target repo's profile or user inputs, never hard-coded inside reusable skill steps.

## Product profile

Before drafting copy, auditing citations, or changing discovery endpoints, look for `docs/visibility.md` in the target repo root. If it does not exist, gather available facts from existing repo docs (`docs/design.md`, pricing docs, live `/llms.txt`, `sitemap.xml`, metadata code) and user inputs, then flag any missing fields instead of guessing. Offer to create `docs/visibility.md` only when the user wants a persistent profile.

Use this schema for a repo's `docs/visibility.md` (or inline inputs when running outside a repo):

```markdown
# Visibility profile

- **Product name:** <public brand name; note if untranslated across locales>
- **Legal entity:** <contracting company name, if distinct from product name>
- **Canonical origin:** <exact production https:// origin; never a sibling or parent domain>
- **Non-indexable hosts:** <staging, preview, or tenant subdomains that must disallow indexing>
- **Locales and URLs:** <e.g. en-CA at /path, fr-CA at /fr/path; note if signed-in app stays single-language>
- **Entity disambiguation:** <namesake organizations or products to explicitly distinguish from, once>
- **Facts and pricing source of truth:** <path or URL to live pricing/catalog code or doc>
- **Conversion URLs:** <pricing, signup, demo, contact, or walkthrough URLs>
- **Mandatory disclaimers:** <legal, regulatory, non-advice, data/prompt retention, and hosting-region facts required in every locale>
- **Prohibited claims and holds:** <banned claims, legacy terms, unshipped tiers/integrations, internal margin limits, trademark or paid-ad holds, private personal links>
- **Editorial attribution:** <how comparisons and articles are attributed, e.g. role or company name>
- **Retired URLs:** <removed pages never to link, recreate, or emit in sitemap/llms.txt>
- **Voice notes:** <audience level, extra banned phrases, locale terminology>
```

## Fact safety

1. **Use only verified facts.** Ground every product capability, limit, integration, and price in the product profile, live code, or primary documentation. Never invent pricing, savings, benchmarks, customer logos, testimonials, awards, or unshipped plans.
2. **Never call a free trial "free".** State the trial duration, usage cap, and ongoing price plainly.
3. **Never leak internal pricing mechanics.** State what customers pay (plan rates, metered caps, transaction fees), not internal cost multiples or margin formulas.
4. **Verify competitor claims against live primary docs.** Before publishing a comparison, check the competitor's current pricing and documentation pages. Note variable or excluded costs (extra seats, AI tokens, SMS, add-ons, implementation fees) with sources, acknowledge genuine competitor strengths, and soften or drop any claim you cannot verify.
5. **Respect data, hosting, and trademark truth.** Never promise "never trained on your data" or "we do not keep prompts" if the product retains inputs for improvement. Never claim regional hosting that is not live today. Honor any trademark hold by avoiding paid ads or permanent brand spend on an uncleared name.
6. **Flag gaps instead of guessing.** Mark missing inputs explicitly (`[MISSING FACT: ...]`) and ask the founder for company story, positioning, or unpublished numbers rather than fabricating them from other repos.
7. **Keep structured data honest.** Never put fabricated ratings, review counts, accuracy scores, or placeholder `sameAs` profiles in JSON-LD.

## Bilingual parity

1. **Separate crawlable URLs per locale.** Serve each public locale at its own stable path (such as `/path` and `/fr/path`) with matching `<html lang>`, self-referencing `canonical`, and reciprocal `hreflang` links (including `x-default`).
2. **Keep locale redirects cache-safe for bots and humans.** Keep explicitly localized URLs (`/path`, `/fr/path`) stable without redirect. If an unlocalized entry route auto-redirects visitors from `Accept-Language` and skips redirects for crawlers via `User-Agent`, apply consistent cache controls to **both** the redirect response and the crawler `200` response: either mark both non-cacheable (`Cache-Control: private, no-store`) or ensure the shared cache key and `Vary` header cover every input controlling the response (`Accept-Language`, `Cookie`, and bot-detection input per [RFC 9111 Section 4.1](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.1)) so a human's cached redirect never leaks to a bot and a bot's cached `200` never suppresses a human's redirect.
3. **Keep legal and disclosure parity.** Every mandatory disclaimer (non-advice, no guarantees, approval defaults, data retention, hosting region) must appear with equal force in every public locale. Never drop a legal qualification during translation.
4. **Write natural target-locale copy.** Follow `ux:spoken-locale` (`rules/user-experience.md#spoken-locale`): use the words native speakers use for the job rather than literal translation. When the signed-in app runs in one language (such as English), quote the exact signed-in UI labels inside localized docs so users can find them.
5. **Keep brand translation rules consistent.** Follow the product profile on whether the brand name stays untranslated and how articles or prepositions attach to it.

## Crawlable truth

1. **Render public truth in server HTML.** Headlines, core answers, pricing tables, limits, and JSON-LD must arrive in the initial SSR or static HTML without waiting on client JavaScript or auth checks.
2. **Match host controls to the real goal (access, indexing, or crawl budget):**
   - **Private content** (app, admin, private previews): enforce **authentication**; never rely on `robots.txt` for privacy.
   - **Publicly reachable URLs that must stay out of search indexes** (public staging/preview hosts, tenant pages, duplicate views): keep them **crawlable** (do not block with `robots.txt` `Disallow: /`) and send `X-Robots-Tag: noindex, nofollow` or `<meta name="robots" content="noindex">` so crawlers can fetch and obey the directive. Blocking a URL in `robots.txt` prevents crawlers from reading `noindex` and can still leave linked URLs indexed.
   - **Crawl-budget control only** (infinite faceted URLs or already auth-protected endpoints): use `robots.txt` `Disallow`.
3. **Derive discovery catalogs from code truth.** Prefer generating `sitemap.xml`, `/llms.txt`, and `/llms-full.txt` from the same route, pricing, and catalog modules that render the site so numbers and URLs cannot drift.
4. **Verify live HTTP access and body format, never bypass blocks.** Check real HTTP status codes, `Content-Type`, and body structure (confirm `/llms.txt` is plain text or Markdown rather than a catch-all SPA `200` HTML shell). If a WAF, Cloudflare Bot Fight, or hosting challenge (for example HTTP 403/429 challenge headers) intercepts automated fetches, stop and report it as a crawlability blocker instead of attempting to bypass the challenge.
5. **Cut decorative chrome on public pages.** Follow the pack's UI rules in `rules/user-experience.md`: omit heading subtitles that repeat titles, break up walls of text with tables, diagrams, and crisp screenshots, and keep retired pages out of navigation, sitemaps, and `llms.txt`.
6. **Keep URLs evergreen and programmatic pages genuinely useful:**
   - **Dateless permanent slugs:** For new evergreen guides and comparisons, use short, lowercase, hyphenated slugs without years (`/best-crm`, not `/best-crm-2026`). Put freshness years in the title or H1 so annual updates keep the same URL and retain accumulated links. Never rename an already-indexed URL on a refresh without a deliberate `301`/`308` migration plan.
   - **Utility-first programmatic guardrail:** Generate programmatic pages (calculators, comparison matrices, integration hubs, public entity briefs) only when every URL delivers genuinely unique data, calculations, or workflow steps. Never stamp identical boilerplate across swapped city or industry nouns ([Google spam policies on scaled content abuse](https://developers.google.com/search/docs/essentials/spam-policies)).
   - **Hub-and-spoke links, speed, and media:** Connect commercial pillar pages with supporting spokes so important pages avoid orphan status and redirect chains, preserve distinct canonicals on paginated sequences (`?page=2`, per [Google pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)) while stripping only non-content parameters, target healthy [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals) (reporting field and lab metrics separately), and serve compressed images (WebP/AVIF) with explicit dimensions to reserve layout space, descriptive filenames, descriptive `alt` text on informative images, and `alt=""` on decorative images. Treat click-depth targets (such as keeping revenue pages within 3 clicks of home) and branded search demand growth as practitioner heuristics rather than official ranking guarantees.

## Provenance

Separate verified platform facts (checked 2026-11-28 against primary docs; recheck live docs before enforcing strict rules) from unverified community heuristics in every visibility recommendation and audit report. Never promise guaranteed rankings or AI citations.

| Topic | Verified primary-source fact | Unverified heuristic (label as unverified) |
| --- | --- | --- |
| Claude web search | [Anthropic Trust Center](https://trust.anthropic.com/updates) lists Brave Search among Anthropic's search subprocessors (alongside other subprocessors; vendor mix can change). [Brave crawler docs](https://search.brave.com/help/brave-search-crawler) note Brave does not advertise a distinct user-agent and skips URLs blocked for `Googlebot`; [Brave's URL submission form](https://search.brave.com/submit-url) requests a crawl/refetch with its own outcome, separate from ownership verification or confirmed indexing. | Exact ranking impact or speed of citation lift from manual Brave Search submission. |
| ChatGPT search | [OpenAI crawler docs](https://developers.openai.com/api/docs/bots) separate `OAI-SearchBot` (search indexing and citations, published IP ranges), `ChatGPT-User` (user-triggered live fetches, which may ignore `robots.txt` for direct user-requested visits), and `GPTBot` (training). [Microsoft's Build 2023 announcement](https://blogs.bing.com/search/2023/5/Bing-at-Microsoft-Build-2023/) documented ChatGPT's historical Bing integration. | Exact current weighting between Bing and OpenAI's own index, or guaranteed citation lift from Bing submission alone. |
| Google AI search and `llms.txt` | [Google AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) states standard Search fundamentals (HTML semantics, `robots.txt`, canonicals, structured data) govern AI Overviews and AI Mode, documents query fan-out in AI Mode, and notes Google Search does not use `llms.txt`. [Google gen-AI controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) note `Google-Extended` affects Gemini/Vertex training and some non-Search grounding, without blocking Google Search. | Specific query-length multipliers (such as "2x to 3x longer" in community posts) unless backed by a cited primary report, or guaranteed ROAS from Google Ads AI Max tests. |
| `/llms.txt` and `/llms-full.txt` | Published community convention ([llmstxt.org](https://llmstxt.org/)) useful for AI agents, developer tools, and structured site summaries. | Whether hosting `/llms.txt` alone increases citations in consumer AI apps. |

## Voice

All published copy and chat summaries follow No em dash (`rules/writing-style.md#no-em-dash`), Plain language (`rules/writing-style.md#plain-language`), and Unslop (`rules/writing-style.md#unslop`).

In SEO and AEO articles, also ban common AI-copy clichés unless the product's style guide explicitly requires a technical term:

- "in today's fast-paced world", "let's dive in", "it's important to note", "whether you're a..."
- `unlock`, `harness`, `delve`, `seamless`, `robust`, `powerful`, `cutting-edge`, `game-changer`

Keep paragraphs short, vary sentence length and list shapes, use concrete numbers and honest tradeoffs, hedge only when uncertainty is real, and never write a conclusion that merely restates the introduction.

## Check

- Did you load the repo's `docs/visibility.md` (or flag missing facts) before writing or auditing?
- Are verified primary-doc facts clearly separated from unverified heuristics?
- Do all locales keep the same legal disclaimers, real pricing, and zero banned phrases or em dashes?
