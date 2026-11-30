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
3. When `page` is present, normalize URLs carefully: strip fragments and only parameters known to be non-content or equivalent (such as `utm_*` tracking or session params); preserve verified content-bearing parameters (such as distinct paginated URLs like `?page=2` or canonical product/filter IDs) so distinct pages are never merged together. Normalize trailing slashes, exclude staging/preview/tenant URLs, and separate each locale path (such as `/` vs `/fr/`) so cross-locale URLs are never misread as cannibalization.
4. Tag branded queries separately from non-branded discovery queries. Keep branded queries out of discovery opportunity scores, but inspect them for unexpected landing pages or pricing/feature mismatches.

### 2. Bucket and score opportunities

Apply the RE2 filter library case-insensitively (`(?i)`) to non-branded queries, sort by **impressions descending**, and flag six concrete signals:

1. **Content decay (comparable period-over-period exports only):** Run decay checks only when the export provides **comparable windows** (equal length or year-over-year) from the **same GSC property, dimensions, and filters**. Because GSC UI exports truncate rows (for example at 1,000 rows; [Search Console export limits](https://support.google.com/webmasters/answer/96568)) and Compare exports can convert unavailable values to `0` ([Google export rules](https://support.google.com/webmasters/answer/12919797)), require observed values for each compared metric in both periods, treat missing rows, unavailable positions, and ambiguous export zeros as **unknown** until verified against the source report, and **never compare summed cluster or page totals built from different query sets across periods** (a query dropping out of a capped Period B export can manufacture a fake click drop). Use either comparable full-segment totals (for example a GSC Compare view filtered to that exact page or query segment without truncation) or compare **matched rows with observed metrics in both periods only** and label the result **partial (matched rows only)**. Flag pages (or query clusters, keeping query-only decay strictly at cluster level until `query + page` attribution is available) with verified drops in clicks or top positions (for example dropping from positions 1 to 3 down to 4 to 10), reporting **both periods and the delta**. Use decay to prioritize investigation ahead of net-new posts, then apply Step 3's shared URL decision gate. If only a single period or non-comparable exports were supplied, record `Not checked: single-period or non-comparable export`.
2. **Striking-distance wins (positions 4 to 20):** High impressions where a focused content refresh, clearer pricing/comparison table, or internal links can push the page into the top 3.
3. **High impressions, low clicks (CTR gap) and structured title/CTR tests:** Queries or pages with substantial impressions (for example `>200` impressions and `<1%` CTR, or notably below peers at the same position), especially in **positions 1 to 8**, signaling a weak title/meta, missing direct answer, or mismatched page type. For positions 1 to 8 pages where content already matches intent, queue a **structured title/CTR test**: define comparable pre-change and post-change windows (same page and query segment, same length, such as 28 days as a practitioner window), keep the URL unchanged, log the edit date, avoid unrelated multi-variable edits on that URL during the test, verify **when Google actually displays the updated title link** (Google can take days or weeks to reprocess titles and may rewrite title links; [Google title-link guidance](https://developers.google.com/search/docs/appearance/title-link)) before starting the post-change window, and mark the result **inconclusive** if the updated title did not appear, impressions were too low, or ranking/SERP shifts confound the comparison.
4. **Question H2 and FAQ gaps:** Question queries with high impressions and low clicks pointing at an existing page; plan to add the exact question as an H2 or FAQ and answer it directly in the first sentence underneath.
5. **Same-locale cannibalization signal (`query + page` only):** Two or more URLs in the same locale splitting impressions on the same query cluster is a **signal**, not automatic cannibalization. Inspect both pages to verify whether they **compete for the same search intent** before recommending consolidation, de-optimization, or redirect. A generic hub (homepage or broad category page) sharing impressions with a dedicated comparison or guide serves distinct intents and is not cannibalization; handle generic-only rankings under Step 3 instead.
6. **Branded demand trend (comparable branded-filtered property totals only):** Because capped row exports can shift branded coverage across periods and summing `query + page` rows overcounts impressions when multiple URLs appear on one results page ([GSC data aggregation](https://support.google.com/webmasters/answer/7576553)), compute directional branded-query impressions and clicks only from **comparable branded-filtered property-level totals** (Period A, Period B, and delta; practitioner brand-demand signal). Report this trend separately from discovery opportunity scores, and record `Not checked: branded-filtered property totals unavailable` when only single-period, capped row exports, or page-level sums are available.

### 3. Decide: refresh existing page vs create dedicated page

Use the same gate shared with [`/write-seo-article`](../write-seo-article/SKILL.md) (only when `query + page` evidence is available; otherwise mark URL action pending page-level drilldown). Decay raises priority in the queue, not an exemption from the position threshold below:

- **Refresh existing page** when an **intent-matched** live page already ranks in **positions 1 to 30**: specify what to add (side-by-side comparison, verified pricing, honest pros and cons, direct question H2/FAQ, or internal links from stronger pages while keeping the existing URL intact). If an intent-matched page ranks below position 30 (`>30`), including a decaying page that fell past 30, explicitly choose refresh vs consolidate/redirect rather than silently refreshing or creating a duplicate.
- **Create dedicated page** when **only a generic or mismatched page** (homepage, broad category hub, or unrelated post) ranks for a clear comparison or buyer-intent cluster: propose a **dateless permanent slug** (`you-vs-competitor`, `competitor-alternatives`, `a-vs-b`, or dedicated buyer guide) and note the generic ranking URL in the handoff so `/write-seo-article` knows the intent-matched positions 1 to 30 stop gate does not block it.
- **Never propose retired or out-of-scope pages** listed in `docs/visibility.md`, and flag any comparison or pricing claim that needs live verification before publishing.

## Output

Open with the [final report](../rules/writing-style.md#final-report) three-line header, then provide:

1. **Data scope:** Date range (single-period vs comparable period-over-period), matching property/dimensions/filters confirmation, row count (noting any export truncation risk), `query + page` vs query-only status, excluded hosts/locales, and branded vs non-branded split (or `Filter setup only` when no export was given).
2. **Branded demand trend (separate from discovery scores):** Period A vs Period B branded-filtered property-level impressions, clicks, and delta when comparable property totals were supplied; otherwise `Not checked: branded-filtered property totals unavailable`.
3. **Prioritized backlog** grouped into:
   - **Recover decaying winners** (comparable period-over-period exports only; table includes `Period A | Period B | Delta | Coverage (full segment or partial matched rows)` alongside `Priority | Query cluster | Ranking URL(s) or cluster-only | Recommended action`; otherwise state `Not checked: single-period or non-comparable export`)
   - **Refresh now**
   - **Run structured title / CTR test** (positions 1 to 8 low-CTR pages with baseline window, proposed title hypothesis, unchanged URL, live title-display check, and inconclusive criteria)
   - **Create dedicated page**
   - **Add question H2 / FAQ**
   - **Fix cannibalization** (verified competing-intent pairs only)
   Standard tables use: `Priority | Query cluster | Ranking URL(s) | Impressions | Clicks | CTR | Avg pos | Recommended action`.
4. **Next handoff:** Name the top 1 to 3 items ready to draft immediately with [`/write-seo-article`](../write-seo-article/SKILL.md) (or competitor comparisons that should run [`/teardown-competitor-llms`](../teardown-competitor-llms/SKILL.md) first).
