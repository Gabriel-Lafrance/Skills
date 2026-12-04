import assert from "node:assert/strict";
import { it } from "node:test";

import type { GenericId } from "convex/values";
import * as Clock from "effect/Clock";
import * as Effect from "effect/Effect";
import * as Schema from "effect/Schema";

import { Id } from "../../confect/_generated/id";
import refs from "../../confect/_generated/refs";
import { DatabaseReader, DatabaseWriter } from "../../confect/_generated/services";
import TimestampMs from "../../confect/schemas/values/timestamp-ms";
import * as curationMutation from "../../convex/data/curation/mutation";
import { Confect, confectLayer } from "../support/confect";
import { seed, seedProfile, seedVenueGroup } from "../support/markets";
import { register } from "../telemetry/helpers";

const database = confectLayer({
	"./data/curation/mutation.ts": () => Promise.resolve(curationMutation),
});

const scenario = <A, E>(program: Effect.Effect<A, E, typeof Confect.Identifier>) => Effect.runPromise(Effect.provide(program, database));

const seedCuratedTracker = (groupId: GenericId<"marketGroups">) =>
	Effect.gen(function* () {
		const now = yield* Clock.currentTimeMillis;
		const writer = yield* DatabaseWriter;
		return yield* writer
			.table("curatedTrackers")
			.insert({
				groupId,
				state: "active",
				isPublicTracker: true,
				startedAt: TimestampMs.make(now),
			})
			.pipe(Effect.orDie);
	});

const GroupInspect = Schema.Struct({
	status: Schema.String,
	monitoringState: Schema.String,
	scheduleRevision: Schema.Number,
	nextCheckAt: Schema.optionalKey(Schema.Number),
	monitoringPauseReason: Schema.optionalKey(Schema.String),
	monitoringPausedAt: Schema.optionalKey(Schema.Number),
});

const AuditInspect = Schema.Array(
	Schema.Struct({
		action: Schema.String,
		targetId: Schema.optionalKey(Schema.String),
		metadataJson: Schema.String,
	}),
);

const readGroup = (groupId: GenericId<"marketGroups">) =>
	Effect.flatMap(Confect, (t) =>
		t.run(
			Effect.gen(function* () {
				const reader = yield* DatabaseReader;
				const doc = (yield* reader.table("marketGroups").get(groupId).pipe(Effect.orDie)) as Record<string, unknown>;
				return {
					status: String(doc["status"]),
					monitoringState: String(doc["monitoringState"]),
					scheduleRevision: Number(doc["scheduleRevision"]),
					...(typeof doc["nextCheckAt"] === "number" ? { nextCheckAt: doc["nextCheckAt"] } : {}),
					...(typeof doc["monitoringPauseReason"] === "string" ? { monitoringPauseReason: doc["monitoringPauseReason"] } : {}),
					...(typeof doc["monitoringPausedAt"] === "number" ? { monitoringPausedAt: doc["monitoringPausedAt"] } : {}),
				};
			}),
			GroupInspect,
		),
	);

const readAudits = (groupId: GenericId<"marketGroups">) =>
	Effect.flatMap(Confect, (t) =>
		t.run(
			Effect.gen(function* () {
				const reader = yield* DatabaseReader;
				const rows = yield* reader.table("productAuditLogs").index("by_createdAt").collect().pipe(Effect.orDie);
				return rows
					.filter((r) => r.targetId === groupId)
					.map((r) => ({
						action: r.action,
						...(r.targetId === undefined ? {} : { targetId: r.targetId }),
						metadataJson: JSON.stringify(r.metadata ?? {}),
					}));
			}),
			AuditInspect,
		),
	);

const callPause = (
	client: { mutation: (ref: unknown, args: Record<string, unknown>) => Effect.Effect<unknown, unknown> },
	args: Record<string, unknown>,
) =>
	Effect.match(client.mutation(refs.public.data.curation.mutation.pauseMonitoring as unknown, args), {
		onFailure: (err) => ({ ok: false as const, tag: typeof err === "object" && err !== null && "_tag" in err ? String((err as { _tag: unknown })._tag) : String(err) }),
		onSuccess: (val) => ({ ok: true as const, val }),
	});

const callResume = (
	client: { mutation: (ref: unknown, args: Record<string, unknown>) => Effect.Effect<unknown, unknown> },
	args: Record<string, unknown>,
) =>
	Effect.match(client.mutation(refs.public.data.curation.mutation.resumeMonitoring as unknown, args), {
		onFailure: (err) => ({ ok: false as const, tag: typeof err === "object" && err !== null && "_tag" in err ? String((err as { _tag: unknown })._tag) : String(err) }),
		onSuccess: (val) => ({ ok: true as const, val }),
	});

register(
	it("probe-1: pauseMonitoring persists trimmed reason, pausedAt, scheduleRevision, and audit metadata", async () => {
		const res = await scenario(
			Effect.gen(function* () {
				const t = yield* Confect;
				const admin = t.withIdentity({ subject: "user_admin" });
				yield* seed(seedProfile("user_admin", "admin"), Id("userDetails"));
				const groupId = yield* seed(seedVenueGroup, Id("marketGroups"));
				const before = yield* readGroup(groupId);
				const paused = yield* callPause(admin as never, {
					groupId,
					reason: "  Waiting for court ruling  ",
					requestKey: "p1-1",
				});
				const after = yield* readGroup(groupId);
				const audits = yield* readAudits(groupId);
				return { before, paused, after, audits };
			}),
		);
		assert.equal(res.paused.ok, true);
		assert.equal(res.after.monitoringState, "paused");
		assert.equal(res.after.monitoringPauseReason, "Waiting for court ruling");
		assert.equal(typeof res.after.monitoringPausedAt, "number");
		assert.ok((res.after.monitoringPausedAt ?? 0) > 0);
		assert.equal(res.after.nextCheckAt, undefined);
		assert.ok(res.after.scheduleRevision > res.before.scheduleRevision);
		const pauseAudit = res.audits.find((a) => a.action === "curation.pauseMonitoring");
		assert.ok(pauseAudit !== undefined, "expected curation.pauseMonitoring audit log");
		const meta = JSON.parse(pauseAudit.metadataJson) as Record<string, unknown>;
		assert.equal(meta["reason"], "Waiting for court ruling");
	}),
);

register(
	it("probe-2: rejects blank or over-500-char reason at boundary and clears stale reason when omitted", async () => {
		const res = await scenario(
			Effect.gen(function* () {
				const t = yield* Confect;
				const admin = t.withIdentity({ subject: "user_admin" });
				yield* seed(seedProfile("user_admin", "admin"), Id("userDetails"));
				const groupId = yield* seed(seedVenueGroup, Id("marketGroups"));

				const blankRes = yield* callPause(admin as never, { groupId, reason: "   \t  ", requestKey: "p2-blank" });
				const afterBlank = yield* readGroup(groupId);
				const longRes = yield* callPause(admin as never, { groupId, reason: "a".repeat(501), requestKey: "p2-long" });
				const afterLong = yield* readGroup(groupId);

				const validRes = yield* callPause(admin as never, { groupId, reason: "Initial halt", requestKey: "p2-valid" });
				const afterValid = yield* readGroup(groupId);
				const omitRes = yield* callPause(admin as never, { groupId, requestKey: "p2-omit" });
				const afterOmit = yield* readGroup(groupId);

				return { blankRes, afterBlank, longRes, afterLong, validRes, afterValid, omitRes, afterOmit };
			}),
		);
		assert.equal(res.blankRes.ok, false, "blank reason must be rejected");
		assert.equal(res.afterBlank.monitoringState, "off");
		assert.equal(res.longRes.ok, false, ">500-char reason must be rejected");
		assert.equal(res.afterLong.monitoringState, "off");
		assert.equal(res.validRes.ok, true);
		assert.equal(res.afterValid.monitoringPauseReason, "Initial halt");
		assert.equal(res.omitRes.ok, true);
		assert.equal(res.afterOmit.monitoringPauseReason, undefined, "stale reason must be cleared when omitted");
		assert.equal(typeof res.afterOmit.monitoringPausedAt, "number");
	}),
);

register(
	it("probe-3: idempotency replays same reason, conflicts on different reason, and enforces admin auth", async () => {
		const res = await scenario(
			Effect.gen(function* () {
				const t = yield* Confect;
				const admin = t.withIdentity({ subject: "user_admin" });
				const regular = t.withIdentity({ subject: "user_regular" });
				yield* seed(seedProfile("user_admin", "admin"), Id("userDetails"));
				yield* seed(seedProfile("user_regular", "user"), Id("userDetails"));
				const groupId = yield* seed(seedVenueGroup, Id("marketGroups"));

				const nonAdmin = yield* callPause(regular as never, { groupId, reason: "Unauthorized attempt", requestKey: "p3-unauth" });
				const afterNonAdmin = yield* readGroup(groupId);

				const first = yield* callPause(admin as never, { groupId, reason: "Source outage", requestKey: "p3-key" });
				const replay = yield* callPause(admin as never, { groupId, reason: "Source outage", requestKey: "p3-key" });
				const conflict = yield* callPause(admin as never, { groupId, reason: "Different reason", requestKey: "p3-key" });

				return { nonAdmin, afterNonAdmin, first, replay, conflict };
			}),
		);
		assert.equal(res.nonAdmin.ok, false);
		assert.equal(res.afterNonAdmin.monitoringState, "off");
		assert.equal(res.first.ok, true);
		assert.equal(res.replay.ok, true);
		assert.equal(res.conflict.ok, false);
		assert.equal(res.conflict.tag, "RequestKeyConflict");
	}),
);

register(
	it("probe-4: resumeMonitoring clears pause metadata, increments scheduleRevision, and logs clearedReason", async () => {
		const res = await scenario(
			Effect.gen(function* () {
				const t = yield* Confect;
				const admin = t.withIdentity({ subject: "user_admin" });
				yield* seed(seedProfile("user_admin", "admin"), Id("userDetails"));
				const groupId = yield* seed(seedVenueGroup, Id("marketGroups"));
				yield* seed(seedCuratedTracker(groupId), Id("curatedTrackers"));

				const paused = yield* callPause(admin as never, { groupId, reason: "Feed maintenance", requestKey: "p4-pause" });
				const mid = yield* readGroup(groupId);
				const resumed = yield* callResume(admin as never, { groupId, requestKey: "p4-resume" });
				const after = yield* readGroup(groupId);
				const audits = yield* readAudits(groupId);
				return { paused, mid, resumed, after, audits };
			}),
		);
		assert.equal(res.paused.ok, true);
		assert.equal(res.resumed.ok, true);
		assert.equal(res.after.monitoringState, "active");
		assert.equal(res.after.monitoringPauseReason, undefined);
		assert.equal(res.after.monitoringPausedAt, undefined);
		assert.ok(res.after.scheduleRevision > res.mid.scheduleRevision);
		const resumeAudit = res.audits.find((a) => a.action === "curation.resumeMonitoring");
		assert.ok(resumeAudit !== undefined, "expected curation.resumeMonitoring audit log");
		const meta = JSON.parse(resumeAudit.metadataJson) as Record<string, unknown>;
		assert.equal(meta["clearedReason"], "Feed maintenance");
	}),
);

register(
	it("probe-5: stress cycle preserves monotonic scheduleRevision and post-abort Closed rejection", async () => {
		const res = await scenario(
			Effect.gen(function* () {
				const t = yield* Confect;
				const admin = t.withIdentity({ subject: "user_admin" });
				yield* seed(seedProfile("user_admin", "admin"), Id("userDetails"));
				const groupId = yield* seed(seedVenueGroup, Id("marketGroups"));
				yield* seed(seedCuratedTracker(groupId), Id("curatedTrackers"));

				const revs: number[] = [];
				revs.push((yield* readGroup(groupId)).scheduleRevision);

				assert.equal((yield* callPause(admin as never, { groupId, reason: "First", requestKey: "s-1" })).ok, true);
				revs.push((yield* readGroup(groupId)).scheduleRevision);

				assert.equal((yield* callResume(admin as never, { groupId, requestKey: "s-2" })).ok, true);
				revs.push((yield* readGroup(groupId)).scheduleRevision);

				assert.equal((yield* callPause(admin as never, { groupId, requestKey: "s-3" })).ok, true);
				const g3 = yield* readGroup(groupId);
				revs.push(g3.scheduleRevision);

				assert.equal((yield* callResume(admin as never, { groupId, requestKey: "s-4" })).ok, true);
				revs.push((yield* readGroup(groupId)).scheduleRevision);

				yield* admin.mutation(refs.public.data.curation.mutation.abortGroup, {
					groupId,
					reason: "Venue delisted",
					requestKey: "s-abort",
				});
				const postAbort = yield* callPause(admin as never, { groupId, reason: "Too late", requestKey: "s-5" });
				const finalGroup = yield* readGroup(groupId);
				const audits = yield* readAudits(groupId);
				return { revs, g3, postAbort, finalGroup, audits };
			}),
		);
		for (let i = 1; i < res.revs.length; i++) {
			assert.ok((res.revs[i] ?? 0) > (res.revs[i - 1] ?? 0), `expected strictly increasing scheduleRevision: ${JSON.stringify(res.revs)}`);
		}
		assert.equal(res.g3.monitoringPauseReason, undefined);
		assert.equal(res.postAbort.ok, false);
		assert.equal(res.postAbort.tag, "Closed");
		assert.equal(res.finalGroup.status, "aborted");
		assert.equal(res.finalGroup.monitoringState, "resolved");
		const resumeAudits = res.audits.filter((a) => a.action === "curation.resumeMonitoring");
		assert.equal(resumeAudits.length, 2);
		const secondMeta = JSON.parse(resumeAudits[1]?.metadataJson ?? "{}") as Record<string, unknown>;
		assert.equal(secondMeta["clearedReason"], undefined, "resume after no-reason pause should not record clearedReason");
	}),
);
