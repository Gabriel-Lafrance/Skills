---
name: write-seo-article
description: Use when the user asks to write, draft, or refresh an SEO or AEO article, guide, listicle, or comparison page using Google Search Console data and product facts. Query mining goes to mine-gsc-queries; competitor llms.txt analysis goes to teardown-competitor-llms; technical setup goes to setup-ai-discovery.
category: Documents
---

# Write SEO and AEO articles

Draft or refresh one intent-matched article grounded in Google Search Console (GSC) data and verified product facts. Keep this simple (KISS): one article or refresh per run, backed by real data rather than guessed links or invented claims.

## Read when

- Before starting: [visibility.md](../rules/visibility.md) for the product profile schema, fact safety, bilingual parity, and banned phrases.
- Before drafting copy or asking questions: [Plain language](../rules/writing-style.md#plain-language), [No em dash](../rules/writing-style.md#no-em-dash), [Unslop](../rules/writing-style.md#unslop), [Asking the user](../rules/writing-style.md#asking-the-user), and [final report](../rules/writing-style.md#final-report).
- When checking or editing code/content inside a repo: [no-unrequested-tests.md](../rules/no-unrequested-tests.md) and [harness-first discovery](../rules/tooling.md#harness-first-discovery).

## Inputs

Gather these before writing (read `docs/visibility.md` in the repo first, then check user-supplied inputs):

- **Topic and target URL (if refreshing):** the primary subject, target country, and target locale.
- **GSC export:** Prefer a combined `query + page` export (`query`, `page`, `clicks`, `impressions`, `CTR`, `position` from the Search Analytics API, Looker Studio, or filtered GSC Pages drilldowns). Handle partial or missing exports explicitly:
  - **Query-only export (no `page` column, GSC UI's default Queries CSV):** Use the real queries for intent, H2s, and FAQs, mark URL attribution and cannibalization as **unverified**, and request `query + page` data or filtered GSC Pages drilldowns before recommending a refresh of a specific URL.
  - **No GSC export or thin URL evidence:** Verify internal link targets directly from the repo's routes or live `sitemap.xml` (never invent URLs), and mark cannibalization and query metrics as unverified.
- **Product profile:** product facts, pricing source of truth, prohibited claims, mandatory disclaimers, conversion page URL(s), editorial attribution rule, retired URLs, and voice notes ([Product profile](../rules/visibility.md#product-profile)).

## Process

### 1. Load product facts and boundaries

1. Read `docs/visibility.md` (or existing pricing/design docs and user inputs).
2. List the exact conversion page URL(s), mandatory disclaimers, prohibited claims, and banned terms for the target locale.
3. If critical product facts or disclaimers are missing and cannot be verified in the repo, pause and ask only the consequential missing items, or mark non-blocking gaps as `[MISSING FACT: ...]`. Never guess pricing, features, or benchmarks.

### 2. Inspect GSC data before writing

Run a quick read-only script for large exports so raw tables stay out of the main context ([main-context.md](../rules/main-context.md)).

1. **Normalize and filter:** Strip only parameters known to be non-content or equivalent (such as `utm_*` tracking or session params) and URL fragments; preserve verified content-bearing parameters (such as distinct paginated URLs like `?page=2` or canonical product/filter IDs). Normalize trailing slashes, and drop excluded locales, staging/preview/tenant URLs, retired URLs, and branded queries (unless the topic itself is branded). If the export has no `page` column, skip page-level cannibalization and mark URL attribution unverified.
2. **Cannibalization gate (requires `query + page` evidence; shared with [`/mine-gsc-queries`](../mine-gsc-queries/SKILL.md)):**
   - **STOP and recommend a refresh** if an existing **intent-matched** live page in the target locale already ranks in **positions 1 to 30** for the topic's main queries and the user asked for a new article. Output a **Refresh recommendation** naming the existing URL, its GSC metrics (top queries, impressions, clicks, CTR, average position), and the exact sections, H2s, or FAQs to update. Wait for confirmation before writing a competing URL.
   - **Proceed with a dedicated new page** when **only a generic or mismatched page** (homepage, broad category hub, or unrelated post) ranks for a clear comparison or buyer-intent cluster. Record that generic URL in fact-check notes so readers see why it cleared the gate, and avoid competing exact-match anchors between them.
   - **Existing intent-matched page below position 30 (`>30`):** Note its URL and metrics and explicitly decide refresh vs consolidate/redirect rather than silently publishing a duplicate.
   - If the user already asked to **refresh** the ranking page, proceed directly with that refresh.
3. **Select 4 to 8 internal link targets** strictly from real URLs in the `query + page` export (falling back to verified live routes or `sitemap.xml` when URL evidence is absent or too thin to reach 4 targets; never invent URLs). Prioritize by topical relevance plus evidence:
   - **Priority 1:** Relevant conversion or product pages (pricing, signup, demo, walkthrough) when they fit the reader's next step.
   - **Priority 2:** Page-2 pages (average position 11 to 30) on related queries, where internal links carry the most leverage.
   - **Priority 3:** High-impression, low-CTR pages (>200 impressions and CTR <1%) on related intents.
4. **Plan anchor text:** For links backed by `query + page` GSC data, phrase each anchor naturally from the target page's actual ranking queries. For fallback links from verified routes or `sitemap.xml` (when page-level GSC evidence is absent or too thin), derive natural anchor text from the verified target page's title, heading, or documented topic and record `"page-level GSC evidence unavailable"` alongside its route/sitemap source. Never reuse the same exact-match anchor twice in one article, and never link two pages that compete for the same search intent.

### 3. Check live SERP, winnability, and information gain

1. **Inspect live page 1 (when web/SERP tools are available):** Check the current top 5 to 10 results for the target query and locale. If live SERP access is unavailable, mark **both** SERP format/winnability and SERP gap as `Not checked: live SERP unavailable`, state the assumed format transparently, and continue without fabricating SERP findings.
2. **Match the winning format and check winnability:**
   - Identify what format actually ranks (interactive calculator/tool, template, comparison matrix, editorial guide, community thread, video, or reference docs). If positions 1 to 5 are working tools, calculators, or templates, carry that decision forward: output a **utility-first outline** (tool/template spec plus concise supporting copy) or flag that a text-only post is unlikely to win #1.
   - Return a **pivot recommendation** instead of forcing a mismatched article whenever either (a) the winning SERP format falls outside the five supported page outlines (such as a forum/community-thread or video-dominated SERP where an editorial post does not match what ranks), or (b) page 1 is dominated by high-authority incumbents (major reference sites, government domains, entrenched category leaders) and the site lacks comparable authority. Propose 2 to 3 sharper buyer-intent modifiers (or direct participation on the ranking channel when forums/video dominate).
3. **Identify the SERP gap and lock one information-gain asset:** When live SERP results were inspected, list what top results already cover (table stakes) and what they missed, hid, or left outdated (otherwise mark SERP gap unverified). Per [Google's people-first content guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content), avoid merely summarizing existing results; lock at least **one** original proof point or asset before drafting (verified first-party data or benchmarks, hands-on product screenshots or measured timings, verified total-cost pricing math from primary docs, or an interactive tool). If no original asset exists yet, flag it explicitly as `[INFO GAIN NEEDED: ...]` in the Asset queue instead of inventing fake benchmarks.
4. **Plan cluster placement and dateless slug:** Name which commercial pillar/hub links to this page and which sibling spokes it links back to. For a new evergreen page, propose a short, lowercase, **dateless permanent slug** (put the current year only in the title/H1 when freshness matters, never in the URL path). On a refresh, keep the existing indexed URL intact unless a deliberate `301`/`308` migration is planned.

### 4. Match intent and build the outline

1. **Carry Step 3's format and winnability decision forward:** Pick the matching format (`how-to`, `listicle`, `comparison`, `use-case guide`, or `utility-first` tool/template page) grounded in Step 3's live SERP check (or explicitly note the assumed format when live SERP access was unavailable). If Step 3 recommended a **pivot** (either because page 1 is unwinnable or because the winning SERP format sits outside these five outlines), stop here and present the pivot recommendation rather than forcing a mismatched draft.
2. **Top-of-page structure:**
   - **H1:** Include the primary query naturally. Put the primary query in the first 100 words.
   - **TL;DR block at the top:**
     - How-to: 2 to 3 sentence summary of the steps and outcome.
     - Listicle: every named item with its link.
     - Comparison: clear verdict on who should pick which option.
     - Utility-first: 1 to 2 sentences stating what the tool/template computes or outputs and who it is for.
   - **Answer-first block:** Immediately after the TL;DR, write 2 to 4 direct sentences answering the main query cleanly so both readers and answer engines can quote it without digging.
   - **Intro:** At most 2 to 3 short paragraphs. Skip scene-setting and history lessons.
3. **Body rules by format:**
   - **How-to:** Put actionable steps before background context.
   - **Listicle:** Name every tool early; give each item a real link, an honest drawback, and an image placeholder (`[IMAGE: ...]`) describing what to show.
   - **Comparison:** State the verdict early, include a scannable comparison table, verify competitor pricing and capabilities against live primary docs ([Fact safety](../rules/visibility.md#fact-safety)), note variable or hidden costs with sources, and acknowledge real competitor strengths.
   - **Use-case guide:** Tie each section to the buyer's real workflow, constraints, and decision criteria.
   - **Utility-first (calculator/tool/template):** Put the interactive tool or copyable template specification above the fold, followed by concise methodology, verified assumptions/inputs, and decision FAQs.
4. **Headings, conclusion, and FAQs:**
   - Use question-style H2s where they match real GSC queries (especially high-impression, low-CTR question queries) and answer directly in the first sentence under each H2.
   - End with a short, decision-oriented conclusion pointing to the right next step (never just rephrasing the intro).
   - Add concise FAQs drawn from real GSC queries in the data (or verified buyer questions when no GSC export exists).
   - Omit decorative subtitles under headings and keep paragraphs scannable.

### 5. Draft with voice, fact safety, and locale parity

1. Apply [Voice](../rules/visibility.md#voice) and [Fact safety](../rules/visibility.md#fact-safety): simple words, short paragraphs, varied sentence rhythm and list structures, concrete numbers and tradeoffs, zero em/en dashes, zero banned SEO clichés, and no fake hedging.
2. Apply [Bilingual parity](../rules/visibility.md#bilingual-parity) when drafting in a non-English or multilingual site: natural target-locale phrasing, every mandatory legal or data disclaimer intact, brand name rules respected, and exact signed-in UI labels quoted when the app UI is single-language.
3. Follow the product profile's editorial attribution rule (for example attributing comparisons to the company or role rather than a personal name when configured).

### 6. Self-QA before returning

Check every item below and fix failures before outputting the final response:

- Cannibalization checked with `query + page` evidence (or explicitly marked unverified if GSC data was missing or query-only, and any cleared generic ranking page noted).
- Live SERP format, winnability, and SERP gap checked (or explicitly marked `Not checked: live SERP unavailable` with the assumed format stated); at least one concrete information-gain asset included or flagged as `[INFO GAIN NEEDED: ...]`.
- Proposed slug for a new evergreen page is short, lowercase, and dateless (refreshes preserve the existing indexed URL).
- TL;DR and 2 to 4 sentence answer-first block both present at the top (or stopped early with a refresh or pivot recommendation).
- Structure matches Step 3's chosen format (`how-to`, `listicle`, `comparison`, `use-case guide`, or `utility-first`).
- Primary keyword appears in H1 and first 100 words; question H2s and FAQs map to real queries.
- 4 to 8 internal links, all real URLs from `query + page` GSC data or verified site routes/sitemap, natural anchors (from ranking queries when page-level GSC data exists, otherwise from verified target content), every fallback row recording its verified route/sitemap source alongside `"page-level GSC evidence unavailable"`, zero duplicate exact-match anchors, zero competing-intent cross-links.
- Zero invented facts, pricing, testimonials, benchmarks, or unshipped features; free trials never called "free"; competitor claims sourced or softened; mandatory disclaimers included.
- Meta title is 60 characters or fewer; meta description is 155 characters or fewer.
- Zero em/en dashes and zero banned phrases.

## Output

Open with the [final report](../rules/writing-style.md#final-report) three-line header.

If the **cannibalization gate tripped**, stop after the header and return:
- Existing URL, GSC metrics table (queries, impressions, clicks, CTR, average position), and a concrete refresh outline.

If Step 3 returned a **pivot recommendation** (unwinnable incumbents or winning SERP format outside the five supported outlines), stop after the header and return:
- Observed page-1 incumbents and winning formats, why an article or utility page does not fit as framed, and 2 to 3 sharper buyer-intent modifiers (or ranking-channel participation steps when forums/video dominate) to confirm.

Otherwise return these five sections (or write the article into the user-requested file path and link it):

1. **Article (Markdown) or utility-first page outline/draft** with inline internal links and `[IMAGE: ...]` placeholders where helpful.
2. **Metadata and slug:** Chosen format (and whether SERP-verified or assumed), recommended dateless slug (or existing URL on a refresh), pillar/spoke cluster placement, meta title (`<= 60` chars, exact count), and meta description (`<= 155` chars, exact count).
3. **Internal link table:** `Anchor | Target URL | Evidence (GSC query, position, impressions; or verified route/sitemap source + "page-level GSC evidence unavailable") | Reason`.
4. **Asset queue and fact-check notes:** Needed screenshots/diagrams, `[INFO GAIN NEEDED: ...]` items, sourced competitor checks, and any `[MISSING FACT: ...]` items.
5. **Self-QA verdict:** Compact pass/fail list (plus `Not checked:` if `query + page` GSC evidence, live SERP check/gap, or live competitor docs were unavailable).
