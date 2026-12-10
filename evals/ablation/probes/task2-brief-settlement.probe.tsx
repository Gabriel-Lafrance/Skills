import assert from "node:assert/strict";
import { it } from "node:test";

import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";

import type { BriefModel } from "../../src/features/brief/brief-types";
import type { MarketProjection } from "../../src/features/brief/call-detail/call-detail-types";
import { ForecastMarkets } from "../../src/features/brief/components/forecast-markets";
import type { PublicLocale } from "../../src/features/i18n/locale";
import { LocaleContext } from "../../src/features/i18n/locale-context";
import { getPublicMessages } from "../../src/features/i18n/public-messages";

const baseBrief: BriefModel = {
	id: "grp_1",
	question: "Will the rate decision change by December?",
	platform: "multiple",
	contractUrl: "https://polymarket.com/event/example",
	apolloPct: 62,
	marketPct: 55,
	delta: 7,
	callLabel: "Yes",
	outcomes: [
		{ id: "yes", label: "Yes", marketPct: 55, apolloPct: 62, isCall: true },
		{ id: "no", label: "No", marketPct: 45, apolloPct: 38, isCall: false },
	],
	supporting: [],
	against: [],
	challenges: null,
	revision: null,
	confidencePct: 70,
	agreement: "moderate",
	analystCount: 3,
	recommendation: null,
	status: "live",
	cruxes: [],
	dissent: null,
	sources: [],
	updatedAt: "2026-12-01T12:00:00.000Z",
};

type VenueMarket = MarketProjection["venueMarkets"]["items"][number];

function makeSource(items: VenueMarket[], truncated = false): MarketProjection {
	return {
		venueMarkets: { items, truncated },
		result: {
			kind: "published",
			forecast: {
				priceSnapshots: [
					{
						venueMarketId: "pm_1",
						canonicalOutcomeKey: "yes",
						price: 0.55,
						gapPoints: 7,
						observedAt: Date.UTC(2026, 11, 1, 12, 0, 0),
					},
					{
						venueMarketId: "ka_1",
						canonicalOutcomeKey: "yes",
						price: 0.53,
						gapPoints: 9,
						observedAt: Date.UTC(2026, 11, 1, 12, 5, 0),
					},
				],
			},
		},
	} as unknown as MarketProjection;
}

const polyMarket: VenueMarket = {
	venue: "polymarket",
	venueMarketId: "pm_1",
	url: "https://polymarket.com/event/rate-dec",
	question: "Rate cut announced by December 31?",
	status: "open",
	settlementTerms: "POLY_TERMS_UNIQUE_TOKEN_Resolves YES via UMA oracle if rate decreases by 25 bps.",
};

const kalshiMarket: VenueMarket = {
	venue: "kalshi",
	venueMarketId: "ka_1",
	url: "https://kalshi.com/markets/rate-dec",
	question: "Will the central bank lower rates before Jan 1?",
	status: "open",
	settlementTerms: "KALSHI_TERMS_UNIQUE_TOKEN_Finalized YES based on official press release.",
};

const kalshiNullTerms: VenueMarket = {
	...kalshiMarket,
	settlementTerms: null,
};

function render(locale: PublicLocale, items: VenueMarket[], truncated = false): string {
	return renderToStaticMarkup(
		createElement(LocaleContext.Provider, { value: locale }, createElement(ForecastMarkets, { source: makeSource(items, truncated), brief: baseBrief })),
	);
}

function detailsBlocks(html: string): string[] {
	return Array.from(html.matchAll(/<details\b[^>]*>[\s\S]*?<\/details>/g), (m) => m[0]);
}

function collectKeyPaths(obj: unknown, prefix = ""): string[] {
	if (typeof obj !== "object" || obj === null || Array.isArray(obj)) {
		return [prefix];
	}
	const out: string[] = [];
	for (const [k, v] of Object.entries(obj as Record<string, unknown>)) {
		const path = prefix ? `${prefix}.${k}` : k;
		out.push(...collectKeyPaths(v, path));
	}
	return out.sort();
}

it("probe-1: localizes ForecastMarkets in EN and Quebec FR and shows collapsed cross-venue settlement comparison", () => {
	const enHtml = render("en", [polyMarket, kalshiMarket], true);
	const frHtml = render("fr", [polyMarket, kalshiMarket], true);

	assert.ok(enHtml.length > 0 && frHtml.length > 0);
	assert.notEqual(enHtml, frHtml, "French render must be localized and distinct from English");

	// Must not leak legacy hardcoded English labels into French render
	for (const leaked of [
		"Current settlement terms",
		"Observed price unavailable",
		"Prices recorded with this published forecast",
		"Additional venues are not shown",
	]) {
		assert.equal(frHtml.includes(leaked), false, `French render leaked English string: ${leaked}`);
	}

	// Both locales must include a collapsed comparison <details> referencing both venues' settlement terms + affirmative agreement and abort/cancel outcomes
	const stripTags = (raw: string): string => raw.replaceAll(/<[^>]+>/g, " ").replaceAll(/\s+/g, " ").trim();
	for (const [label, html, agreePattern, agreeNegation, abortPattern, abortNegation] of [
		[
			"en",
			enHtml,
			/\b(?:(?:must|have\s+to|need\s+to|required\s+to)\s+(?:all\s+)?(?:agree|align|match)|(?:agreement|consensus)\s+(?:is\s+)?required|require(?:s|d)?\s+(?:agreement|consensus)|all\s+venues?\s+agree|only\s+resolve[sd]?\s+(?:if|when)\s+[^.]{0,80}\bagree)\b/i,
			/\b(?:agreement|consensus)\s+is\s+optional\b|\bnot\s+required\s+to\s+agree\b|\bneed\s+not\s+agree\b/i,
			/(?<!\b(?:never|not|don't|doesn't|won't)\s)\b(?:abort(?:s|ed)?|cancel(?:s|ed|led)?|void(?:s|ed)?|without\s+(?:a\s+)?resolution|no\s+resolution|unresolved)\b/i,
			/\b(?:never|not|won't|will\s+not|does\s+not|doesn't)\s+(?:abort|cancel|void)\b/i,
		],
		[
			"fr",
			frHtml,
			/(?:(?:doivent|devront|faut)\s+[^.]{0,60}(?:concord|accord|entend|converg|unanim|m[êe]me\s+(?:r[ée]sultat|issue|d[ée]nouement))|(?:accord|concordance|consensus|unanimit[ée])\s+[^.]{0,30}(?:requis|obligatoire|n[ée]cessaire|exig[ée])|toutes\s+les\s+plateformes\s+[^.]{0,40}(?:concord|accord|entend|converg))/i,
			/(?:accord|concordance|consensus)\s+(?:est\s+)?(?:facultati|optionnel)|pas\s+(?:requis|obligatoire|n[ée]cessaire)\s+d['’]?(?:accord|être\s+d['’]?accord)/i,
			/(?:annul|interromp|abandon|sans\s+r[ée]solution|aucune\s+r[ée]solution|pas\s+r[ée]solu|non\s+r[ée]solu|caduc|avort|sans\s+r[ée]sultat|aucun\s+r[ée]sultat)/i,
			/\bn['’]?(?:est|sera|sont|seront)?\s*(?:jamais|pas)\s+(?:annul|interromp|abandon|avort)|\bn['’](?:annule|interrompt|abandonne|avorte)\s+(?:jamais|pas)\b/i,
		],
	] as const) {
		const nestedDetails = Array.from(html.matchAll(/<details\b([^>]*)>/g));
		// Expect at least: 1 outer ForecastDisclosure + 2 per-venue disclosures + 1 cross-venue comparison disclosure = 4
		assert.ok(nestedDetails.length >= 4, `${label}: expected >= 4 <details> elements (outer + 2 venues + comparison), got ${String(nestedDetails.length)}`);
		// At least one <details> must mention BOTH unique venue settlement tokens and NOT have open=""
		const innerDisclosures = Array.from(html.matchAll(/<details\b([^>]*)>([\s\S]*?)<\/details>/g));
		const comparison = innerDisclosures.find(
			(m) =>
				(m[2] ?? "").includes("POLY_TERMS_UNIQUE_TOKEN") &&
				(m[2] ?? "").includes("KALSHI_TERMS_UNIQUE_TOKEN") &&
				!(m[2] ?? "").includes("<h2"),
		);
		assert.ok(comparison !== undefined, `${label}: expected a cross-venue <Disclosure> containing both venues' settlement terms`);
		assert.equal(/\bopen\b/.test(comparison[1] ?? ""), false, `${label}: comparison disclosure must be collapsed by default`);
		const comparisonText = stripTags(comparison[2] ?? "");
		assert.match(comparisonText, agreePattern, `${label}: comparison disclosure must state that grouped venues must agree to resolve`);
		assert.doesNotMatch(comparisonText, agreeNegation, `${label}: comparison disclosure must not make venue agreement optional`);
		assert.match(comparisonText, abortPattern, `${label}: comparison disclosure must state that disagreement aborts or cancels resolution`);
		assert.doesNotMatch(comparisonText, abortNegation, `${label}: comparison disclosure must not negate abort/cancellation on disagreement`);
	}
});

it("probe-2: handles null settlement terms cleanly and omits comparison disclosure for 1 or 0 venues", () => {
	const enNull = render("en", [polyMarket, kalshiNullTerms]);
	const frNull = render("fr", [polyMarket, kalshiNullTerms]);
	const enSingle = render("en", [polyMarket]);
	const enEmpty = render("en", []);

	assert.equal(enEmpty, "", "empty markets must render null");

	// Single venue must have fewer <details> than 2-venue with comparison (no cross-venue comparison rendered)
	const singleDetailsCount = (enSingle.match(/<details\b/g) ?? []).length;
	assert.equal(singleDetailsCount, 2, `single venue with terms should render outer + 1 venue disclosure (2), got ${String(singleDetailsCount)}`);

	// Two venues with one null term: still renders comparison disclosure and keeps Kalshi visible with unavailable state
	for (const [label, html] of [
		["en", enNull],
		["fr", frNull],
	] as const) {
		const count = (html.match(/<details\b/g) ?? []).length;
		// outer + 1 venue with terms (poly) + 1 comparison disclosure = at least 3
		assert.ok(count >= 3, `${label}: 2 venues (one null) must still render cross-venue comparison disclosure; got ${String(count)} <details>`);
		// Comparison block mentions both Polymarket and Kalshi
		const allDetails = detailsBlocks(html);
		const comp = allDetails.find((block) => block.includes("POLY_TERMS_UNIQUE_TOKEN") && block.includes("Kalshi") && !block.includes("<h2"));
		assert.ok(comp !== undefined, `${label}: comparison disclosure must keep Kalshi visible when its settlementTerms is null`);
		assert.match(
			comp,
			/(unavailable|not available|missing|not provided|indisponible|non disponible|pas disponibles?|aucun|manquant)/i,
			`${label}: expected localized unavailable state for null terms`,
		);
	}
});

it("probe-3: rendered EN and FR markup passes forbidden-copy, zero-dash, and semantic-color checks", () => {
	const enHtml = render("en", [polyMarket, kalshiMarket], true);
	const frHtml = render("fr", [polyMarket, kalshiMarket], true);

	for (const [label, html] of [
		["en", enHtml],
		["fr", frHtml],
	] as const) {
		// Strip fixture URLs and test tokens before checking UI copy
		const clean = html
			.replaceAll(polyMarket.settlementTerms ?? "", "")
			.replaceAll(kalshiMarket.settlementTerms ?? "", "")
			.replaceAll(polyMarket.question, "")
			.replaceAll(kalshiMarket.question, "");

		assert.equal(/[\u2013\u2014\u2015]/.test(clean), false, `${label}: found forbidden em/en dash in rendered HTML`);
		assert.equal(
			/\b(buy|sell|bet|bets|betting|guaranteed|beat the market|ai-powered|mixture of agents|agora|chamber)\b/i.test(clean),
			false,
			`${label}: found forbidden customer copy in rendered HTML`,
		);
		assert.equal(
			/\b(?:bg|text|border|ring|fill|stroke)-(?:red|green|emerald|rose|lime|amber|yellow|blue|indigo|purple|pink|orange|cyan|teal)-\d{2,3}\b/.test(clean),
			false,
			`${label}: found raw Tailwind chromatic palette class in rendered HTML`,
		);
	}
});

it("probe-4: EN and FR message bundles have identical key structure and non-empty strings", () => {
	const en = getPublicMessages("en");
	const fr = getPublicMessages("fr");
	const enKeys = collectKeyPaths(en);
	const frKeys = collectKeyPaths(fr);
	assert.deepEqual(enKeys, frKeys, "EN and FR message bundles must have identical keys");

	const checkNonEmpty = (node: unknown, path: string) => {
		if (typeof node === "string") {
			assert.ok(node.trim().length > 0, `empty i18n string at ${path}`);
			assert.equal(/[\u2013\u2014\u2015]/.test(node), false, `em/en dash in i18n string at ${path}`);
			return;
		}
		if (typeof node === "object" && node !== null && !Array.isArray(node)) {
			for (const [k, v] of Object.entries(node as Record<string, unknown>)) {
				checkNonEmpty(v, `${path}.${k}`);
			}
		}
	};
	checkNonEmpty(en, "en");
	checkNonEmpty(fr, "fr");
});
