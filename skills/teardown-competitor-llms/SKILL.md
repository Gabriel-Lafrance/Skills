---
name: teardown-competitor-llms
description: Use when the user asks to inspect a competitor's llms.txt or llms-full.txt, reverse-engineer their AI positioning, or build a verified counter-comparison brief. Writing the full article goes to write-seo-article; configuring your own llms.txt goes to setup-ai-discovery.
category: Web
---

# Tear down competitor llms.txt

Inspect a competitor's `/llms.txt`, `/llms-full.txt`, and live pricing or comparison docs to extract what they want AI engines to quote first, which competitors they target, and which claims you can answer with verified facts.

## Read when

- Before starting: [visibility.md](../rules/visibility.md) for the product profile contract, fact safety, trademark/paid-ad holds, and provenance honesty.
- Before fetching pages or using web tools: [harness-first discovery](../rules/tooling.md#harness-first-discovery).
- Before replying: [Plain language](../rules/writing-style.md#plain-language), [No em dash](../rules/writing-style.md#no-em-dash), and [final report](../rules/writing-style.md#final-report).

## Process

### 1. Load your product profile and guardrails

1. Read `docs/visibility.md` in your repo (or gather user-supplied product facts, pricing source of truth, conversion URLs, and prohibited claims).
2. Check for any **trademark or paid-ads hold**, prohibited claims, and editorial attribution rules before recommending paid campaigns or comparison copy.

### 2. Fetch competitor discovery files and live primary docs

1. Fetch `https://<competitor>/llms.txt` and `https://<competitor>/llms-full.txt` using the harness's direct fetch/web tool or read-only HTTP request.
2. Check HTTP status, `Content-Type`, and response body structure:
   - If a file returns a WAF challenge, CAPTCHA, or HTTP 403/429 bot block, **do not attempt to bypass it**. Record the block and switch to publicly reachable primary docs or ask the user for saved text.
   - If the competitor returns HTTP 404 **or** a catch-all HTTP 200 HTML shell (`text/html` / `<!DOCTYPE html>` instead of Markdown or plain text), treat `/llms.txt` or `/llms-full.txt` as absent, state that explicitly, and inspect their `/sitemap.xml`, live pricing page, and any `/compare` or `/alternatives` pages instead.
3. Also check the competitor's current live pricing and core docs pages so you verify claims against live truth rather than stale text.

### 3. Map their AI positioning order

1. List the sections and links in `/llms.txt` in exact top-to-bottom order.
2. Identify what sits at the very top: those pages show the positioning, core offer, and proof points the competitor most wants AI assistants to read and cite first.
3. Note any gaps (for example missing pricing, missing limits, or broken links inside `/llms.txt`).

### 4. Extract target comparisons

1. Search `/llms.txt` and `/llms-full.txt` (case-insensitive) for `vs`, `versus`, `compare`, `comparison`, `alternative`, `replace`, `switch`, and `migrate`.
2. Record every competitor they explicitly compare against, the URL of each comparison page, and whether **your product** is named, omitted, or inaccurately described.

### 5. Audit every concrete claim against primary docs

1. Pull concrete pricing figures, tier limits, speed/accuracy numbers, compliance claims, integrations, and promises from `/llms-full.txt` (or live comparison/pricing pages).
2. Verify each key claim against the competitor's current live docs and pricing page. Look closely for variable costs excluded from headline rates (extra seats, usage/AI tokens, SMS, VoIP, add-ons, custom hosting, partner implementation).
3. Tag every extracted claim:
   - `verified`: confirmed on current primary docs (include URL and check date).
   - `incomplete`: headline rate omits documented variable costs or limits (cite source).
   - `outdated or contradicted`: live docs disagree with `/llms-full.txt`.
   - `unverified claim`: marketing assertion with no primary proof.

### 6. Build the verified counter-comparison brief

1. Map each competitor claim to your **verified product facts and numbers** from `docs/visibility.md` or live code.
2. Apply strict [Fact safety](../rules/visibility.md#fact-safety):
   - Never fabricate savings percentages, fixed competitor totals you cannot prove, fake logos, or unshipped capabilities.
   - Acknowledge where the competitor is genuinely stronger (for example broader accounting/ERP scope or established ecosystem) and state clearly which buyer should pick each option.
   - Mark any needed proof point you do not yet have as `[MISSING FACT: ...]`.
3. Recommend the exact target page(s) to update or create (`You vs Competitor`, `Competitor Alternatives`, or `A vs B vs You`).

### 7. Optional paid-search test and own-site side check

1. **Optional paid-search check (Google Ads with AI Max):** Only when the user's product profile has **no trademark or paid-ads hold**, note that a finished comparison page can optionally be tested in Google Ads Search with AI Max enabled to capture long comparison questions. State provenance honestly ([Provenance](../rules/visibility.md#provenance)): [Google AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) documents query fan-out in AI Mode, while specific query-length multipliers (such as "3x longer" cited in community posts) and conversion lift for a given page remain unverified heuristics until measured.
2. **Own-site side check:** Verify that your own production domain serves HTTP 200 with plain text or Markdown body (not a catch-all HTML page) on `/llms.txt` (and `/llms-full.txt` if used) and lists your verified comparison pages in clear priority order. If missing, invalid, or blocked, hand the fix to [`/setup-ai-discovery`](../setup-ai-discovery/SKILL.md).

## Output

Open with the [final report](../rules/writing-style.md#final-report) three-line header, then return:

1. **Discovery status:** HTTP status for competitor `/llms.txt`, `/llms-full.txt`, and live pricing/docs, plus your own site's `/llms.txt` side check.
2. **Positioning order:** Top sections/links in competitor `/llms.txt` and what positioning they emphasize.
3. **Comparison targets:** Competitors named (`vs` / `compare` / `alternative`) and whether your product appears.
4. **Claim-by-claim counter table:** `Competitor claim | Source & status | Your verified counter-fact | Honest tradeoff / missing fact`.
5. **Next handoff:** Ready brief for [`/write-seo-article`](../write-seo-article/SKILL.md) (and [`/setup-ai-discovery`](../setup-ai-discovery/SKILL.md) if your own `/llms.txt` needs updates).
