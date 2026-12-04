# Write Ticket reference

## Metadata batch

Only for an authorized tracker write when priority, assignee, or tracker is unknown after the draft: ask in one `## Questions` block (1. Priority: No priority / Low / Medium ← recommended / High / Urgent / Keep current; 2. Assignee: Unassigned ← recommended / current user / teammate / Keep current; 3. Tracker: detected Linear or GitHub ← recommended). Discover real options first; new tickets start in **Todo** (GitHub open), updates keep current status.

Show the finished draft once under `## Locked in (tell me if this is wrong)` with no prepended summary.

## Plan

Outcome and Work items first; always keep `Done when` and `Tests`. Omit empty optional sections.

````markdown
**Kind:** Feature | Tweak | Bug | Refactor | Chore

## Outcome
- <who benefits, observable outcome, and why it matters>

## Work items

### 1. <meaningful change or outcome>
- **Depends on:** <item N + contract/state> | independent
- **Do:** <specific change and resulting behavior>
- **Why:** <reason and chosen approach with evidence>
- **How:** <paths/public entries, input/state -> result, edge cases, constraints>
- **Verify:** <planned command/procedure and observable pass criteria; reference Tests>

<fenced exact agreed contract beside owning item when needed>

## Done when
- [ ] <overall observable acceptance>

## Tests
- <headless E2E (default, programmatic interface + digital twins + repeatable artifact), UI E2E (UI or no API), or explicit pre-code TDD; never post-hoc unit tests>: proposed | accepted | refused
- Decision source: <quoted user instruction or decision link; required for accepted/refused>
(or `none: no tests specified`)
````

Optional sections (include only when non-empty):
- `## Diagram` ([plan diagrams](#plan-diagrams))
- `## Rules that must stay true` (stable Rule IDs)
- `## Structure` (shared boundary owner, contract, before/after caller, verification seam)
- `## Foundation` (confirmed areas of modularity, seams, first real impl)
- `## Files` / `## Start here` (entry pointers when items do not already clarify)
- `## UX/UI` (touched user flows only: entry/context, actions by state, carried data, recovery, component reuse under [action and continuation](../rules/user-experience.md#action-and-continuation))
- `## Out of scope` (meaningful exclusions)
- `## Already decided` (shared material decisions, useful rejected alternatives, explicit delegations)

## Stack handoff

Single PR: add `## Delivery` (`One PR` + reason). Split Plan: add to parent (run [stack contract check](doctrine.md#stack-contract-check)); use draft keys (`A`, `B`) until tracker returns real IDs:

```markdown
## Delivery
One child per reviewable PR. Integration branch: <branch>

| Order | Child | Outcome / parent done-when | Depends on | PR base |
| --- | --- | --- | --- | --- |
| 1 | <A: link + title> | … | none | <integration branch> |
| 2 | <B: link + title> | … | A | <A's branch> |

## Final verification
- <flow proving combined parent outcome>

## Execute all children
Implement all children of <parent URL> in dependency order. Read parent and every child first. Preserve PR boundaries, recorded decisions, and explicit test acceptances/refusals. Run each child's review and verification, then parent final checks. Commit, push, and open one draft PR per child against its recorded base with dependency links and a final stack summary. Continue without asking per child. Do not merge.
```

Add to each child Plan:
```markdown
## Parent and dependencies
- Parent: <URL + outcome> · Depends on: <URLs | none> · Required from predecessors: <contract/state | none>
- PR base: <branch> · Scope/exclusions: <paths> · Safe intermediate state: <why it works alone>
```

## Plan diagrams

Use a real `mermaid` fence with researched names only when it clarifies relationships, transitions, or ordering:
- New path: one flowchart under `## Diagram`.
- Changed flow: Before and After (same node IDs).
- Race / concurrency: sequence diagram of failing interleave, then expected order.
- Small local change: omit.

## Tracker write

Write only when requested. Set kind label if present; leave unrelated labels alone; follow [final-version description](doctrine.md#final-version-description). For splits: read existing children first (reuse on refine/resume, never duplicate), create parent then missing children in dependency order (inherit priority; child uses own kind; Todo status), wire native parent/subissue and dependency links (else explicit body links + checklist and disclose fallback), replace draft keys with real IDs/URLs and branch names, then read back and report URLs, relationships, and any partial failure.
