# AEO audit templates and rubrics

Supporting reference for [`/aeo-audit`](SKILL.md).

## Buyer prompt matrix

Organize test prompts before running any engine so discovery scores stay clean and repeatable across reruns.

| Pool | Category | Dimensions to vary | Example prompt shapes |
| --- | --- | --- | --- |
| Discovery (scored) | Best-in-category | Persona, budget, country/locale, use case | "What is the best [category] for a [size] [industry] team in [country] under [budget]?" |
| Discovery (scored) | Head-to-head comparison | Plain language vs industry jargon | "Compare [Competitor A] vs [Competitor B] for [specific workflow]." |
| Discovery (scored) | Alternatives | Pain point or switching trigger | "What are honest alternatives to [Competitor] that handle [constraint]?" |
| Discovery (scored) | Pricing and total cost | Seat count, usage, add-ons | "How much does [category/competitor] really cost for [team size] including add-ons?" |
| Discovery (scored) | Problem / job-to-be-done | Industry, compliance, language | "How do [persona] teams handle [workflow] in [locale] without [pain point]?" |
| Branded accuracy (never in discovery score) | Fact, price, and entity check | Pricing, data handling, disclaimers, namesake confusion | "How much does [Product] cost?", "Does [Product] train on my data?", "Is [Product] affiliated with [Namesake]?" |

## Measurement scorecard

Record each prompt run with explicit metadata (`date`, `engine`, `model`, `mode: api | consumer`, `country/locale`) and capture **both** all products named and all products explicitly recommended (ordered) so Share of Voice is reproducible straight from the log. Count each product at most **once per answer** (binary presence/recommendation per prompt answer, regardless of how many times the name repeats).

| Prompt ID | Pool | Engine (mode) | Locale | Mentioned | Cited URL(s) | Recommended | Your position | Products named (all) | Products recommended (ordered) | Accuracy / notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `D-01` | Discovery | ChatGPT (consumer) | `en-CA` | Yes | `url` | No | none | `Product, A, B` | `A, B` | Cited pricing page, recommended A then B |
| `B-01` | Branded | Claude (consumer) | `fr-CA` | Yes | `url` | No | none | `Product` | `none` | Quoted old price; missing disclaimer (excluded from discovery metrics) |

### Summary metrics to compute per (engine, mode, locale)

Never pool `api` and `consumer` runs or different locales into a single headline number. Compute each metric per **(engine, mode [`api` | `consumer`], locale)** slice using **one count per product per answer**. All discovery rates and Share of Voice numerators and denominators use **Discovery pool answers only** (exclude Branded pool rows completely). When any denominator is `0`, report `N/A (0 total)` instead of `0%`.

- **Discovery Mention Rate:** `discovery answers mentioning your product / total discovery prompts in slice`.
- **Discovery Citation Rate:** `discovery answers citing your domain / total discovery prompts in slice`.
- **Discovery Recommendation Rate:** `discovery answers explicitly recommending your product / total discovery prompts in slice` (flag the gap between **Cited** and **Recommended** as a conversion-copy fix).
- **Recommendation Position:** Average and median rank position across discovery answers where your product was explicitly recommended (report `none` if recommended in 0 discovery answers).
- **Mention Share of Voice (discovery pool only):** `discovery answers mentioning your product / sum across discovery answers in slice of distinct products named` (report `N/A (0 total)` when denominator is 0).
- **Recommendation Share of Voice (discovery pool only):** `discovery answers explicitly recommending your product / sum across discovery answers in slice of distinct products explicitly recommended` (report `N/A (0 total)` when denominator is 0).
- **Zero-recommendation rate:** `discovery answers with zero explicit product recommendations / total discovery prompts in slice` (counts only discovery prompts returning generic advice or a neutral unpicked list, not answers with multiple explicit picks).
- **Branded defect count (Branded pool only):** Wrong prices, invented features, retired URL citations, missing mandatory disclaimers, or entity confusion in the Branded pool.

## Citation and entity log

| Cited URL | Domain type | Frequency | Observable page traits | Selection hypothesis / issue | Owner action |
| --- | --- | --- | --- | --- | --- |
| `https://...` | Listicle / Reddit / YouTube / Directory / Own site | Count | Benchmarks, clear pricing table, community thread | Hypothesis: cited for pricing table; omits product / outdated price | Outreach email / update profile / hand off page refresh |

### Source-tracing rule for wrong AI claims

Keep reads and writes separate (CQS): log fixes during the audit and route edits to the owning workflow rather than mutating repo files inside `/aeo-audit`.

Whenever an engine outputs a wrong price, false capability, or entity mix-up:

1. Check the cited URLs in that exact answer first (verified source evidence).
2. If uncited, search the exact false phrase against your own site (including retired pages, old blog posts, and localized pages) and major directories (G2, Capterra, GitHub, Reddit, Crunchbase), and mark any uncited match explicitly as a **hypothesis**.
3. Log owned-source fixes in the prioritized fix queue and route them to [`/setup-ai-discovery`](../setup-ai-discovery/SKILL.md) or [`/write-seo-article`](../write-seo-article/SKILL.md); queue polite factual corrections for third-party sources; rerun the branded prompt after fixes ship and re-index.

## Devtool and MCP check

Run this rubric only when the product offers an API, SDK, CLI, or MCP server:

| Check | How to run | Pass bar |
| --- | --- | --- |
| Coding-agent recommendation | Ask target coding agents (Claude Code, Cursor, Codex, etc.) to solve a real task in your domain without naming your product | Product is recommended accurately with current package/protocol names |
| Install from docs only | Give a fresh agent only your public docs URLs and one realistic task (auth + first API call or MCP tool call) | Agent installs, authenticates, and runs the task without human hints |
| Deprecated API / snippet hunt | Inspect code generated by agents for old package names, deprecated endpoints, or broken auth flows | Zero stale snippets in public docs, `/llms-full.txt`, `openapi.json`, or supported MCP discovery metadata (`server/discover` and any Server Card endpoint defined by target clients) |
| Release rerun | Repeat the install-from-docs check after every major SDK, auth, or API breaking change | Recorded pass on the current release version |
