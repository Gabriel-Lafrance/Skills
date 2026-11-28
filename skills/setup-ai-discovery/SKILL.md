---
name: setup-ai-discovery
description: Use when the user asks to audit, build, or submit a site's search and AI-agent discovery surface (robots.txt, WAF crawler checks, SSR HTML, sitemap, JSON-LD, llms.txt, llms-full.txt, OpenAPI/MCP metadata, or GSC, Bing, and Brave Search submission). Competitor teardowns go to teardown-competitor-llms; cross-engine AI visibility measurement goes to aeo-audit.
category: Web
---

# Set up search and AI discovery

Audit, implement, verify, and submit a site's technical search and AI-agent discovery stack so search engines, answer engines, and coding agents can read live product truth without hitting auth gates, stale copies, or unintended crawler blocks.

## Read when

- Before starting: [visibility.md](../rules/visibility.md) for the product profile contract, bilingual parity, crawlable truth, and provenance honesty.
- For crawler lists, `llms.txt` templates, structured data, and submission steps: [reference.md](reference.md).
- Before writing or editing application code: [code-quality.md](../rules/code-quality.md) and [code-structure.md](../rules/code-structure.md).
- Before checking live URLs, browser state, or server logs: [harness-first discovery](../rules/tooling.md#harness-first-discovery).
- Before writing any automated test: [no-unrequested-tests.md](../rules/no-unrequested-tests.md) (live HTTP and HTML checks are expected; never add unrequested automated tests).
- Before asking choices or replying: [Plain language](../rules/writing-style.md#plain-language), [Asking the user](../rules/writing-style.md#asking-the-user), and [final report](../rules/writing-style.md#final-report).

## Operating modes

Keep reads and writes separate (CQS). Treat **audit**, **code changes**, and **external search-engine submission** as three independent authorizations based on what the user asked:

- **Audit (read-only):** Inspect the codebase and live HTTP endpoints (Steps 1 and 2, plus read-only checks against Steps 3 to 6 and the [Technical hygiene checklist](reference.md#technical-hygiene-checklist)). Make **no repo file edits and no external submissions**; return blockers, gaps, exact recommendations, and a submission checklist.
- **Build / edit repo (only when asked to implement or fix):** Implement in-scope discovery and [Technical hygiene checklist](reference.md#technical-hygiene-checklist) fixes in the repo (Steps 3 to 5) and verify the changed endpoints and touched hygiene checks (Step 7). Do **not** submit URLs to external search consoles unless submission was also explicitly requested.
- **Submit externally (only when explicitly asked to submit):** Use **existing** verified properties/proofs (and already-configured IndexNow) to submit sitemaps or URLs in Google Search Console, Bing Webmaster Tools, and Brave Search (Step 6), without editing repo files or changing DNS/account links. Adding new DNS records, publishing verification tags/files in the repo, enabling IndexNow, or linking Bing to Search Console each require separate explicit authorization.

A user may explicitly combine authorizations (for example "audit and fix" or "fix and submit"); perform only what was requested.

## Process

### 1. Verify canonical origin and non-indexable host controls

1. Load `docs/visibility.md` (or live site config and metadata modules).
2. Confirm that the canonical production origin (`PRODUCTION_ORIGIN`, `SITE_URL`, metadata base, `sitemap.xml`, `robots.txt`, and `llms.txt`) resolves to this product's own live host, never a sibling or parent domain.
3. Match host protection to its real purpose ([Crawlable truth](../rules/visibility.md#crawlable-truth)):
   - **Private app, admin, auth, and private staging:** enforce authentication.
   - **Publicly reachable staging, preview, or tenant hosts that must stay out of search indexes:** keep them **crawlable** (do not block with `robots.txt` `Disallow: /`) and send `X-Robots-Tag: noindex, nofollow` (or `<meta name="robots" content="noindex">`) so crawlers can read the directive.
   - **Crawl-budget limits only:** use `robots.txt` `Disallow`.

### 2. Check live crawlability, WAF blocks, and SSR HTML

1. Fetch `/robots.txt`, `/sitemap.xml`, `/llms.txt`, `/llms-full.txt`, the homepage, and the pricing page directly over HTTP without executing JavaScript.
2. **Validate response status and format:** Check HTTP status codes, `Content-Type`, and body structure (confirm `/llms.txt` and `/llms-full.txt` return Markdown or plain text rather than a catch-all SPA `200` HTML shell, and `/sitemap.xml` returns valid XML).
3. **Check for WAF or bot-challenge blocks:** Inspect headers and bodies for Cloudflare Bot Fight, Vercel Attack Challenge, or similar middleware (for example HTTP `403` or `429`, `x-vercel-mitigated: challenge`, or challenge HTML returned on `/robots.txt`, `/sitemap.xml`, or `/llms.txt`). **Never try to bypass a challenge.** Record it as a top-priority blocker so the site owner can exempt public discovery routes or allow verified crawlers.
4. **Check SSR truth without JS:** Confirm headlines, core answers, pricing/plan limits, canonical links, and JSON-LD render in server HTML without waiting on client auth gates or hydration.
5. **Check URL hygiene, internal link graph, Core Web Vitals, images, and logs:**
   - Flag broken canonicals, non-content tracking/sort/filter parameters (`?utm_`, `?sort=`, `?filter=`) that spawn duplicate indexable URLs instead of canonicalizing cleanly, pagination sequences (`?page=2`) whose distinct pages lack self-referencing canonicals ([Google pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)), redirect chains, soft-404s on removed URLs, and dead/retired URLs still linked.
   - Check internal link graph health: orphan public pages (in `sitemap.xml` or routes with zero inbound internal links), internal links pointing to `3xx`/`4xx` URLs, priority revenue pages sitting deeper than 3 clicks from the homepage (practitioner heuristic), and any newly proposed evergreen slugs containing dates.
   - Check [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals) cleanly by separating **field data** (CrUX / RUM telemetry: LCP, INP, CLS) from **lab runs** (Lighthouse / PageSpeed lab: LCP, CLS, TBT; standard Lighthouse runs do not measure INP and lab scores alone cannot establish a field pass; [Chrome Web Vitals lab guidance](https://web.dev/articles/vitals#lab_tools_to_measure_core_web_vitals)). Mark `Not checked` **per unavailable metric**.
   - Independently of performance telemetry, inspect public HTML/code for image hygiene (WebP/AVIF compression, explicit `width`/`height` or aspect ratio to reserve image space, descriptive filenames, descriptive `alt` on informative images, and `alt=""` on decorative images).
   - Inspect server logs for AI crawler activity when logs are available.

### 3. Configure `robots.txt`, `sitemap.xml`, and bilingual routing (Audit: inspect; Build: edit)

Use [AI crawler robots.txt reference](reference.md#ai-crawler-robotstxt-reference) as the starting matrix.

1. **`robots.txt` and effective per-crawler policy:**
   - Separate **search/citation crawlers** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`), **user-triggered live fetchers** (`ChatGPT-User`, `Claude-User`, `Perplexity-User`; note OpenAI states `ChatGPT-User` may ignore `robots.txt` for direct user-requested visits), and **training/AI-platform controls** (`GPTBot`, `ClaudeBot`, `Google-Extended` which also affects some non-Search grounding, `CCBot`, `Meta-ExternalAgent`, `Amazonbot`, `Applebot-Extended`). Ask the user if policy on training/platform controls is undecided.
   - **Watch `robots.txt` group precedence (RFC 9309):** A specific `User-agent: <bot>` group completely supersedes `User-agent: *` and does **not** inherit its `Disallow:` lines. Either omit redundant bot-specific allow groups when `User-agent: *` already allows public routes, or repeat every private-path `Disallow:` rule inside each specific group.
   - Verify **effective access per crawler** for private paths, `/robots.txt`, `/sitemap.xml`, `/llms.txt`, `/llms-full.txt`, and the URLs listed inside those files.
   - Declare the canonical `Sitemap:` URL on production.
2. **`sitemap.xml`:**
   - Generate from the live public route catalog rather than a hand-copied list. Include only live HTTP 200 canonical URLs; exclude retired pages, aliases, and redirects.
   - Include accurate `lastmod` timestamps and reciprocal `xhtml:link` `hreflang` alternates for multilingual sites.
3. **Bilingual routing ([Bilingual parity](../rules/visibility.md#bilingual-parity)):**
   - Serve each locale at its own crawlable path (`/path` and `/fr/path`), keeping explicitly localized URLs stable without redirect, with matching `<html lang>`, self-referencing `canonical`, and reciprocal `hreflang` + `x-default`.
   - If an unlocalized entry route auto-redirects visitors from `Accept-Language` and skips crawlers via `User-Agent`, apply consistent cache protection to **both** the redirect response and the crawler `200` response (either set `Cache-Control: private, no-store` on both, or vary shared caches on every controlling input: `Accept-Language`, `Cookie`, and bot-detection input) so neither a human's cached redirect leaks to a bot nor a bot's cached `200` suppresses a human's redirect.

### 4. Build `/llms.txt`, `/llms-full.txt`, and agent endpoints (Audit: inspect; Build: edit)

Follow [llms.txt and llms-full.txt contract](reference.md#llmstxt-and-llms-fulltxt-contract).

1. **Generate from code truth:** Build `/llms.txt` and `/llms-full.txt` from the same route, catalog, and pricing modules that power the site so numbers and URLs stay in sync automatically.
2. **Structure intentionally:** Open `/llms.txt` with `# <Product Name>`, a concise `> <one-line summary>` (including mandatory disclaimers when required), and curated sections in positioning priority order (core product, pricing/limits, comparisons, docs/API, legal). Never include retired or removed routes.
3. **Link from HTML and add agent endpoints where relevant:**
   - Add `<link rel="describedby" type="text/markdown" href="/llms.txt">` (or locale equivalent) when supported.
   - When the product exposes an API, MCP server, or agent workflow, wire `/api/.../openapi.json` and optional `Accept: text/markdown` content negotiation. For MCP discovery, check actual target protocol and client support first (such as protocol-level `server/discover` and OAuth metadata, publishing a Server Card endpoint only where the target spec or client ecosystem defines and consumes it).
4. **State Google provenance clearly ([Provenance](../rules/visibility.md#provenance)):** Google Search states it does not use `llms.txt` for Search, AI Overviews, and AI Mode, so `llms.txt` supplements rather than replaces SSR HTML, `robots.txt`, canonicals, and structured data.

### 5. Wire structured data and in-scope technical hygiene (Audit: inspect; Build: edit)

Follow [Structured data checklist](reference.md#structured-data-checklist) and [Technical hygiene checklist](reference.md#technical-hygiene-checklist):

1. Emit JSON-LD matching visible server-rendered HTML (`Organization`, `WebSite`, `SoftwareApplication` or `Product` with real `Offer` pricing, `FAQPage`, `BreadcrumbList`).
2. Follow [Fact safety](../rules/visibility.md#fact-safety): never emit fabricated ratings, review counts, accuracy claims, placeholder `sameAs` links, or personal social profiles forbidden by `docs/visibility.md`.
3. In **Build** mode, fix in-scope technical hygiene defects discovered in Step 2 (canonical parameter handling while preserving distinct paginated pages, broken or redirecting internal links, orphan links, image dimensions and `alt` attributes, or Core Web Vitals bottlenecks).

### 6. Submit to Google, Bing, and Brave Search (explicit submit authorization only)

Only execute external submissions when the user explicitly authorized submission. In **Audit** or **Build-only** runs, inspect existing verification tags/DNS records without submitting URLs and return this section as a checklist. When submission is authorized, use existing ownership proofs (never add DNS records, edit repo verification tags/files, configure IndexNow, or grant Bing ongoing Search Console access without separate explicit authorization), follow [Search engine submission](reference.md#search-engine-submission), and record provenance honestly:

1. **Google Search Console:** On an already-verified property, submit `sitemap.xml` and inspect key canonical URLs. If the site is unverified, pause and ask for separate authorization matching the property type: **Domain properties** require **DNS (TXT/CNAME) verification** (cannot use an HTML meta tag); **URL-prefix properties** support HTML meta tag (`google-site-verification`), HTML file, or DNS.
2. **Bing Webmaster Tools:** On an already-verified site, submit `sitemap.xml`, and submit URLs via IndexNow only when IndexNow (including its hosted ownership key file) is already configured. Adding new verification proofs (`msvalidate.01`, DNS, or granting Bing ongoing access via GSC import) or setting up IndexNow requires separate explicit authorization.
3. **Brave Search:** Submit canonical URLs via Brave's [URL submission form](https://search.brave.com/submit-url), which requests a crawl/refetch with its own outcome and is separate from ownership verification or confirmed indexing. Confirm effective `Googlebot` and `*` `robots.txt` access because Brave's crawler does not advertise a distinct user-agent and skips URLs `Googlebot` cannot crawl.
4. Keep claims grounded: [Anthropic Trust Center](https://trust.anthropic.com/updates) lists Brave Search among Anthropic's search subprocessors, [OpenAI crawler docs](https://developers.openai.com/api/docs/bots) document `OAI-SearchBot`, and [Microsoft's Build 2023 announcement](https://blogs.bing.com/search/2023/5/Bing-at-Microsoft-Build-2023/) documented ChatGPT's historical Bing integration; current weighting and exact ranking lift from Brave or Bing submission remain unverified heuristics.

### 7. Verify before finishing

Run concrete checks on the changed or live target (no unrequested automated tests):

- HTTP 200, expected `Content-Type`, and valid body structure on `/robots.txt`, `/sitemap.xml`, `/llms.txt`, `/llms-full.txt`, and key public pages (zero unexpected 403/429 challenge responses and no catch-all HTML served for text/XML endpoints).
- Effective `robots.txt` access verified per crawler for private paths, discovery files, and listed URLs.
- Non-empty SSR HTML without JS containing H1, pricing, canonical, `hreflang`, and valid JSON-LD.
- Expected HTTP behavior on retired or unknown paths (`404` or `410` for removed pages, `301`/`308` only for a true replacement, never a soft-404 `200`) and verified host protection matching each non-production/tenant host's purpose (auth for private hosts, crawlable `X-Robots-Tag: noindex` for public previews).
- Any [Technical hygiene checklist](reference.md#technical-hygiene-checklist) items edited in Build mode verified directly (canonical behavior on non-content params vs distinct paginated pages, fixed internal links returning `200`, updated image dimensions and `alt` attributes, and field vs lab Core Web Vitals reported separately with `Not checked` per unavailable metric).
- Existing repo typecheck, lint, or build checks pass when code was edited.

## Output

Open with the [final report](../rules/writing-style.md#final-report) three-line header, then return:

1. **Endpoint audit table:** `Surface | Status | Evidence | Action` covering `/robots.txt`, WAF/challenges, SSR HTML, canonicals/`hreflang`/parameter hygiene, `/sitemap.xml`, internal link graph (orphans, `3xx`/`4xx` links, click depth), Core Web Vitals/image hygiene, `/llms.txt`, `/llms-full.txt`, JSON-LD, and agent endpoints.
2. **Code changes made** (when in build mode), linked by path.
3. **Search engine submission status:** For Google Search Console, Bing Webmaster Tools, and Brave Search, report **ownership verification** (`verified`, `needs separate verification setup`, `needs owner login`, `not checked`, or `does not apply` for Brave) separately from **submission / crawl-request outcome** (sitemap accepted/rejected, URL inspection result, IndexNow status, Brave refetch result, or `not submitted`).
4. **Next handoff:** Point to [`/aeo-audit`](../aeo-audit/SKILL.md) to measure live AI visibility or [`/teardown-competitor-llms`](../teardown-competitor-llms/SKILL.md) to benchmark competitor `/llms.txt` files.
