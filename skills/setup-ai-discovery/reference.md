# AI discovery technical reference

Supporting reference for [`/setup-ai-discovery`](SKILL.md).

## AI crawler robots.txt reference

Separate **search indexing crawlers**, **user-triggered live fetchers**, and **training / AI-platform controls** so the site owner makes an intentional policy choice rather than blocking everything blindly. Recheck vendor bot documentation before enforcing strict allow/deny rules ([OpenAI bots](https://developers.openai.com/api/docs/bots), [Google gen-AI controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls), [Brave crawler](https://search.brave.com/help/brave-search-crawler)).

| Bot user-agent | Operator | Category | Behavior notes |
| --- | --- | --- | --- |
| `OAI-SearchBot` | OpenAI | Search indexing | Indexes pages for citations in ChatGPT search (published IP ranges at `openai.com/searchbot.json`) |
| `Claude-SearchBot` | Anthropic | Search indexing | Search indexing for Claude web search |
| `PerplexityBot` | Perplexity | Search indexing | Search indexing for Perplexity |
| `Googlebot` | Google | Search indexing | Google Search, AI Overviews, and AI Mode indexing |
| `Bingbot` | Microsoft | Search indexing | Bing Search indexing |
| *(No distinct token; follows `Googlebot` / `*`)* | Brave | Search indexing | Per [Brave crawler docs](https://search.brave.com/help/brave-search-crawler), Brave Search does not advertise a distinct user-agent and skips URLs `Googlebot` cannot crawl; check effective `Googlebot` and `*` access |
| `Applebot` | Apple | Search indexing | Apple Search indexing |
| `ChatGPT-User` | OpenAI | User-triggered live fetch | Direct user-initiated fetches; separate from `OAI-SearchBot`, and OpenAI documents that it may ignore `robots.txt` when a user explicitly asks ChatGPT to visit a URL |
| `Claude-User` | Anthropic | User-triggered live fetch | Direct user-initiated fetches from Claude |
| `Perplexity-User` | Perplexity | User-triggered live fetch | Direct user-initiated fetches from Perplexity |
| `GPTBot` | OpenAI | Training / AI platform | Model training crawler |
| `ClaudeBot` | Anthropic | Training / AI platform | Model training crawler |
| `Google-Extended` | Google | Training / AI platform | Controls Gemini/Vertex model training and some non-Search grounding features; does not block Google Search |
| `Applebot-Extended` | Apple | Training / AI platform | Apple Intelligence training control; does not block Apple Search |
| `CCBot` | Common Crawl | Training / corpus | Open web crawl corpus |
| `Meta-ExternalAgent` | Meta | Training / AI platform | Meta AI crawling |
| `Amazonbot` | Amazon | Search / AI platform | Amazon search and AI crawling |

### Baseline production `robots.txt` shape and group precedence

Under RFC 9309 ([Google robots.txt spec](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec)), a specific `User-agent: <bot>` group **completely supersedes** `User-agent: *` and does **not** inherit its `Disallow:` rules. If `User-agent: *` already expresses the allow policy, avoid redundant bot-specific `Allow: /` groups; whenever you add a specific group to allow or restrict a bot, repeat all private-path `Disallow:` rules inside that group.

```text
User-agent: *
Allow: /
Disallow: /app
Disallow: /admin
Disallow: /api/private
Disallow: /settings
Disallow: /sign-in

# Example: if adding a specific bot group, repeat private Disallow rules inside it:
# User-agent: OAI-SearchBot
# Allow: /
# Disallow: /app
# Disallow: /admin
# Disallow: /api/private
# Disallow: /settings
# Disallow: /sign-in

# Example: explicitly block a training crawler if the owner chooses to opt out:
# User-agent: GPTBot
# Disallow: /

Sitemap: https://example.com/sitemap.xml
```

### Non-production and tenant host controls

Choose the control that matches the host's real purpose:

- **Private staging, preview, or admin hosts:** Enforce **authentication** (HTTP auth, SSO, or VPN). Never rely on `robots.txt` to keep private content confidential.
- **Publicly reachable preview, staging, or tenant hosts that must stay out of search indexes:** Keep them **crawlable** (do **not** serve `Disallow: /`) and send `X-Robots-Tag: noindex, nofollow` (or `<meta name="robots" content="noindex">`) on responses. If `robots.txt` blocks crawling, crawlers cannot fetch the page to read `noindex` and may still index the URL from external links.
- **Crawl-budget control only (already auth-gated paths or infinite facet traps):** Use `robots.txt` `Disallow`.

## llms.txt and llms-full.txt contract

Based on the public community convention at `llmstxt.org`:

- **`/llms.txt`**: Concise index (typically `text/markdown; charset=utf-8` or `text/plain; charset=utf-8`), ordered by what AI assistants should quote first.
- **`/llms-full.txt`**: Complete self-contained Markdown reference concatenating core product pages, pricing, limits, comparisons, and docs so an agent can ingest accurate facts in one request.

```markdown
# Product Name

> One-line verified summary of what the product does, who it serves, and any mandatory disclaimer.

Canonical site: https://example.com/

## Core product
- [Overview](https://example.com/): What the product does in one factual sentence.
- [Pricing](https://example.com/pricing): Current plans, billing units, trial limits, and caps.

## Comparisons
- [Product vs Competitor](https://example.com/compare/competitor): Verified differences and who should pick each.

## Documentation and API
- [API Reference](https://example.com/docs/api): Endpoints, auth, and rate limits.
- [OpenAPI spec](https://example.com/api/v1/openapi.json): Machine-readable REST schema.

## Legal and data handling
- [Privacy](https://example.com/privacy): Verified data retention and hosting region.
```

### Generation checklist

- Build from live route, catalog, and pricing modules in code rather than hand-copying prices.
- Strip retired/404 URLs and private/authenticated routes.
- Include mandatory disclaimers and entity disambiguation (once, not repeated).
- If the site is multilingual, either expose localized discovery files (`/fr/llms.txt`) or clearly list canonical URLs per locale.
- Set `Cache-Control` appropriately and confirm static/edge caching serves HTTP 200 without triggering bot challenges.

## Structured data checklist

Emit valid JSON-LD in server HTML matching visible page content:

| Schema type | Where | Must include / avoid |
| --- | --- | --- |
| `Organization` | Global or homepage | Exact legal/brand name, canonical `url`, real logo URL, verified `sameAs` links only (no placeholders or private personal links) |
| `WebSite` | Global or homepage | Canonical `url`, `name`, `inLanguage` list matching shipped locales |
| `SoftwareApplication` / `Product` | Product and pricing pages | Real `Offer` / `AggregateOffer` currency and prices matching the visible pricing table; never fabricate `AggregateRating` or accuracy scores |
| `FAQPage` | Pages with visible Q&A sections | Questions and answers matching the visible server-rendered text verbatim |
| `BreadcrumbList` | Nested marketing, docs, and comparison pages | Exact canonical URL hierarchy matching the current locale |

## Technical hygiene checklist

Check alongside crawlability and structured data (in **Audit** mode, report gaps without editing; in **Build** mode, fix in-scope items under Step 5 and verify every edited hygiene item in Step 7):

| Area | What to verify | Pass bar |
| --- | --- | --- |
| Core Web Vitals | Report **field data** (CrUX / RUM: LCP, INP, CLS) and **lab runs** (Lighthouse / PageSpeed lab: LCP, CLS, TBT) separately ([Google Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals), [lab limits](https://web.dev/articles/vitals#lab_tools_to_measure_core_web_vitals)) | Good thresholds reported per source; never treat lab LCP/CLS alone as a field pass or claim Lighthouse measured INP; mark `Not checked` per unavailable metric |
| Images and media | Public marketing and guide images (inspectable in HTML/code even without Web Vitals telemetry) | Compressed WebP/AVIF, explicit `width`/`height` or aspect ratio to reserve image layout space (measured CLS still covers the whole page), descriptive filenames, descriptive `alt` on informative images, and `alt=""` on decorative images ([W3C decorative images](https://www.w3.org/WAI/tutorials/images/decorative/)) |
| Internal link graph | Links across navigation, hubs, and articles | Zero orphan public pages, zero internal links pointing to `3xx` redirects or `4xx` URLs, priority revenue pages reachable within 3 clicks from home (practitioner heuristic) |
| Query parameters, facets, and pagination | Non-content params (`?utm_*`, `?sort=`, `?filter=`) vs content-bearing sequences (`?page=2`, canonical item IDs) | Self-referencing canonical strips only non-content/equivalent parameters; distinct paginated pages keep their own self-referencing canonicals ([Google pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)); duplicate facet views use crawlable `noindex` or clean parameter handling without blocking canonical discovery |
| Evergreen URL hygiene | New permanent marketing, guide, and comparison slugs | Short, lowercase, hyphenated, dateless slugs; never rename already-indexed URLs without an explicit `301`/`308` migration plan |

## Search engine submission

Run submission actions **only when the user explicitly authorized external submission** (requires owner account access for dashboard steps; in Audit or Build-only runs, output this section as a checklist without submitting URLs). Submit mode uses **existing** verified ownership proofs only: creating production DNS records, publishing a verification HTML file/meta tag in the repo, configuring IndexNow, or granting Bing ongoing Search Console access via GSC import each require **separate explicit authorization** beyond Submit mode.

1. **Google Search Console (`search.google.com/search-console`)**
   - On an already-verified property, submit `https://<domain>/sitemap.xml` and inspect the homepage, pricing page, and top localized entry points; record both verification status and submission/inspection outcome separately.
   - If ownership is unverified, request separate authorization matching property type ([Google ownership verification](https://support.google.com/webmasters/answer/9008080)):
     - **Domain property:** DNS (TXT or CNAME) record only (HTML meta tags do not verify Domain properties).
     - **URL-prefix property** (`https://example.com/`): `<meta name="google-site-verification" ...>` env var, HTML file upload, or DNS.
2. **Bing Webmaster Tools (`bing.com/webmasters`)**
   - On an already-verified site, submit `https://<domain>/sitemap.xml` and record the submission outcome separately from verification status.
   - If ownership is unverified, request separate authorization before adding DNS records, publishing `<meta name="msvalidate.01" ...>` or an XML file, or granting Bing ongoing access to Google Search Console via GSC import ([Bing site verification](https://www.bing.com/webmasters/help/add-and-verify-site-12184f8b)).
   - Use IndexNow only when it is already configured (with its hosted ownership key file in place) and submission is authorized; configuring IndexNow or publishing a new key file requires separate **Build / edit repo** authorization ([IndexNow ownership verification](https://www.indexnow.org/documentation#verifying-ownership-via-the-key)).
3. **Brave Search (`https://search.brave.com/submit-url`)**
   - Submit the canonical domain and key public URLs through Brave's URL submission form and record the crawl/refetch request outcome separately (`ownership verification: does not apply`). This requests a crawl/refetch with its own outcome and does not confirm indexing.
   - Verify effective `Googlebot` and `*` `robots.txt` access: per [Brave crawler docs](https://search.brave.com/help/brave-search-crawler), Brave's crawler does not advertise a distinct user-agent and skips URLs `Googlebot` cannot crawl.
   - Provenance note: [Anthropic Trust Center](https://trust.anthropic.com/updates) lists Brave Search among Anthropic's search subprocessors; exact ranking impact from manual submission is an unverified heuristic.
