---
name: mine-gsc-queries
description: Use when the user asks to mine Google Search Console queries, build GSC regex filters, or turn a GSC export into a prioritized SEO refresh and new-page backlog. Writing the resulting article goes to write-seo-article; cross-engine AI visibility audits go to aeo-audit.
category: Web
---

# Mine Google Search Console queries

Turn Google Search Console (GSC) query data into a prioritized list of comparison pages, FAQ/H2 updates, striking-distance refreshes, and cannibalization fixes using RE2 regex filters.

## Read when

- Before filtering or scoping locales and branded terms: [visibility.md](../rules/visibility.md).
- Before processing large CSV/TSV exports: [main-context.md](../rules/main-context.md) (use a bounded read-only script or subagent so raw tables stay out of the main context).
- Before replying: [Plain language](../rules/writing-style.md#plain-language) and [final report](../rules/writing-style.md#final-report).

## Two modes

- **Filter setup mode (no export attached):** Give the exact GSC UI path and copy-ready RE2 regexes tailored to the user's goal and locales.
- **Export analysis mode (CSV, TSV, or pasted table attached):**
  - **Combined `query + page` export** (Search Analytics API, Looker Studio, or filtered GSC Pages drilldowns): run full URL normalization, regex bucketing, cannibalization detection, and URL-specific refresh vs dedicated-page recommendations ready for [`/write-seo-article`](../write-seo-article/SKILL.md).
  - **Query-only export** (no `page` column, which is GSC UI's default Queries CSV): run query-level regex bucketing and demand triage, explicitly mark **URL attribution and cannibalization as unverified**, and instruct the next step to fetch `query + page` data or run a filtered GSC Pages drilldown for top clusters before recommending a specific URL to refresh or replace.

## GSC custom regex setup

In Google Search Console:

`Search Console > Performance > Search results > Add filter > Query > Custom (regex)`

GSC uses **Google RE2** regular expressions and matches **case-insensitively by default** (lookaheads and backreferences are unsupported). For consistent local RE2 matching on exported CSV/TSV files, run patterns with an **RE2 engine** (such as `re2` / `google-re2` or Go `regexp`) using `(?i)` and Unicode NFC-normalized queries. Note that RE2 performs no Unicode normalization itself and Google Search Console documentation does not specify whether GSC normalizes before regex matching, so NFC preprocessing guarantees consistent matching on normalized local exports rather than proven byte-for-byte parity on unnormalized live queries. Do not treat Python stdlib `re` default `\b` as RE2-equivalent: RE2's `\b` is ASCII-only (`[A-Za-z0-9_]`), whereas Python 3's default `\b` is Unicode-aware (for example `\btrial\b` matches `prétrial` in RE2, while Python's default `\b` skips it). If an RE2 engine is unavailable locally, pass ASCII mode (`re.ASCII | re.IGNORECASE`) for ASCII `\b` patterns and note the non-RE2 fallback explicitly.

### RE2 filter library

Use the first two filters from the core comparison and question workflows, and add filters 3 to 5 when mining commercial, pricing, or transactional demand. Each pattern sits in its own fenced block so alternation pipes stay copy-ready; pass `(?i)` when running locally in RE2.

**1. Comparisons and alternatives** (high-intent buyer comparisons: `you vs competitor`, `competitor alternatives`, `A vs B`):

```text
\b(vs|versus|compare|compared|comparing|comparisons?|alternatives?|competitors?|instead of|replacements?|better than|difference between|switch from|switching from)\b
```

**2. Question queries** (H2 and FAQ expansions on pages with high impressions and low clicks):

```text
^(who|what|when|where|why|how|which|can|could|should|would|will|do|does|did|is|are|was|were|has|have)\b
```

**3. Pricing and cost** (pricing clarity, total-cost breakdowns, and conversion-page gaps):

```text
\b(price|prices|pricing|cost|costs|fee|fees|plan|plans|tier|tiers|free|trial|cheap|cheaper|affordable|budget|quote|roi|calculator)\b
```

**4. Commercial investigation** (category hubs, listicles, and use-case landing pages):

```text
\b(best|top|review|reviews|rated|rating|software|tool|tools|platform|app|provider|vendor|for small business|for teams)\b
```

**5. Transactional and setup** (docs, integration pages, and conversion funnels):

```text
\b(buy|demo|signup|sign up|download|install|integrate|integration|api|template|setup|migrate|migration|onboarding)\b
```

**Multilingual and Unicode boundary rule:** In Google RE2, `\b` is **ASCII-only** (`[A-Za-z0-9_]`), so `\b` misses words ending in accents (such as `où`) and falsely matches inside accented words (such as `essai` inside `préessai`). For non-English or accented locales in GSC/RE2, normalize local exports to **NFC** and use Unicode letter, combining-mark, and digit boundaries `(?:^|[^\p{L}\p{M}\p{N}_])` and `(?:[^\p{L}\p{M}\p{N}_]|$)` instead of `\b` (including `\p{M}` prevents decomposed combining marks such as `pre\u0301essai` from acting as separators). Example French filters (run locally with RE2 or a Unicode-property engine such as Node `/iu` or Python `regex` with case-insensitive matching):

```text
(?:^|[^\p{L}\p{M}\p{N}_])(vs|versus|comparatif|comparer|alternatives?|remplacer|meilleur|différence entre)(?:[^\p{L}\p{M}\p{N}_]|$)
```

```text
^(qui|quoi|quand|où|pourquoi|comment|quel|quelle|quels|quelles|est-ce que|peut-on|faut-il)(?:[^\p{L}\p{M}\p{N}_]|$)
```

```text
(?:^|[^\p{L}\p{M}\p{N}_])(prix|tarif|tarifs|coût|coûts|gratuit|essai|forfait|soumission|devis)(?:[^\p{L}\p{M}\p{N}_]|$)
```

## Process (Export analysis mode)

### 1. Clean and segment the export

1. Read `docs/visibility.md` if present to identify canonical origin, locales, branded terms, non-indexable hosts, and retired URLs.
2. Check whether a `page` column is present. If absent, mark URL attribution and cannibalization as unverified and skip URL-level steps below until `query + page` data or GSC Pages drilldowns are supplied.
3. When `page` is present, normalize URLs (strip query params and fragments, normalize trailing slashes), exclude staging/preview/tenant URLs, and separate each locale path (such as `/` vs `/fr/`) so cross-locale URLs are never misread as cannibalization.
4. Tag branded queries separately from non-branded discovery queries. Keep branded queries out of discovery opportunity scores, but inspect them for unexpected landing pages or pricing/feature mismatches.

### 2. Bucket and score opportunities

Apply the RE2 filter library case-insensitively (`(?i)`) to non-branded queries, sort by **impressions descending**, and flag four concrete signals:

1. **Striking-distance wins (positions 4 to 20):** High impressions where a focused content refresh, clearer pricing/comparison table, or internal links can push the page into the top 3.
2. **High impressions, low clicks (CTR gap):** Queries with substantial impressions (for example `>200` impressions and `<1%` CTR, or notably below peers at the same position) signaling a weak title/meta, missing direct answer, or mismatched page type.
3. **Question H2 and FAQ gaps:** Question queries with high impressions and low clicks pointing at an existing page; plan to add the exact question as an H2 or FAQ and answer it directly in the first sentence underneath.
4. **Same-locale cannibalization signal (`query + page` only):** Two or more URLs in the same locale splitting impressions on the same query cluster is a **signal**, not automatic cannibalization. Inspect both pages to verify whether they **compete for the same search intent** before recommending consolidation, de-optimization, or redirect. A generic hub (homepage or broad category page) sharing impressions with a dedicated comparison or guide serves distinct intents and is not cannibalization; handle generic-only rankings under Step 3 instead.

### 3. Decide: refresh existing page vs create dedicated page

Use the same gate shared with [`/write-seo-article`](../write-seo-article/SKILL.md) (only when `query + page` evidence is available; otherwise mark URL action pending page-level drilldown):

- **Refresh existing page** when an **intent-matched** live page already ranks in **positions 1 to 30**: specify what to add (side-by-side comparison, verified pricing, honest pros and cons, direct question H2/FAQ, or internal links from stronger pages). If an intent-matched page ranks below position 30 (`>30`), explicitly choose refresh vs consolidate/redirect rather than creating a duplicate.
- **Create dedicated page** when **only a generic or mismatched page** (homepage, broad category hub, or unrelated post) ranks for a clear comparison or buyer-intent cluster: propose the exact slug type (`you-vs-competitor`, `competitor-alternatives`, `a-vs-b`, or dedicated buyer guide) and note the generic ranking URL in the handoff so `/write-seo-article` knows the intent-matched positions 1 to 30 stop gate does not block it.
- **Never propose retired or out-of-scope pages** listed in `docs/visibility.md`, and flag any comparison or pricing claim that needs live verification before publishing.

## Output

Open with the [final report](../rules/writing-style.md#final-report) three-line header, then provide:

1. **Data scope:** Date range, row count, excluded hosts/locales, and branded vs non-branded split (or `Filter setup only` when no export was given).
2. **Prioritized backlog** grouped into:
   - **Refresh now**
   - **Create dedicated page**
   - **Add question H2 / FAQ**
   - **Fix cannibalization**
   Each table uses: `Priority | Query cluster | Ranking URL(s) | Impressions | Clicks | CTR | Avg pos | Recommended action`.
3. **Next handoff:** Name the top 1 to 3 items ready to draft immediately with [`/write-seo-article`](../write-seo-article/SKILL.md) (or competitor comparisons that should run [`/teardown-competitor-llms`](../teardown-competitor-llms/SKILL.md) first).
