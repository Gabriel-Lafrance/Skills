# Review reference: GitHub PR

## Follow-up passes

### Pass A (historical finding adjudication)

Before new review work, read all historical finding threads (including resolved):
1. Map each to its stable finding ID and GitHub thread; ignore old summary noise.
2. Assess state on `currentHead` (`addressed`, `partial`, `unanswered`, `outdated`, `disputed`) under the [evidence bar](contract.md#evidence-bar). Keep disputed/unverified prior Blocking findings in the approval gate.
3. List resolved/moot threads as no-action in chat; ask only about thread actions needing user approval before executing them.

### Pass B (remediation + new surface)

Partition `previousReviewedHead..currentHead`: run `remediation` over addressed findings, touched paths, and callers; separately run `initial` depth (Standards + Spec) over newly introduced files/hunks. Promote to `full-rescan` only on user request or material scope expansion.

## Final comment shape & drafts

One comment per root-cause topic (fold equivalent sites under **Where**):

```text
Blocking: | Nit:
**Finding:** `<id>`
**Where:** `path` (symbol/line)
**Issue:** <topic> · **Trigger:** <if runtime> · **Evidence:** <proof>
**Why:** <impact/rule> · **Fix:** <smallest direction>
```

Show every full draft in chat (`## New draft PR comments`), then ask one publish question:
- With drafts: `1. Publish all drafts above as shown?` (`a) yes ← recommended`, `b) no: say what to edit`).
- No drafts & no unresolved blockers: `1. Approve this PR as clean?` (`a) yes ← recommended`, `b) no`).

## Posting

After approval:
1. **Stale-head guard:** re-fetch PR head SHA immediately before posting; if it changed, abort, re-pin, redraft, and re-ask.
2. Post one comment per draft (inline preferred, else conversation comment). Submit **Request changes** if any Blocking comment, **Approve** if clean, else **Comment** (empty/minimal review body, no summary comment).
3. Report posted items in chat and record `previousReviewedHead`.
