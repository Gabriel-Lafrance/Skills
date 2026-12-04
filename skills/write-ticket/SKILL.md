---
name: write-ticket
description: Use when the user asks to write, file, open, draft, refine, or split an implementation-ready Linear or GitHub ticket or issue. Drafts in chat unless asked to write it. Never runs inside /task.
category: Documents
---

# Write Ticket

Develop the final implementation-ready ticket in this chat. User start only (`/task` reads tickets: [ticket context](../task/doctrine.md#ticket-context)); never implement the ticket.

## Read when

- Touched UI flow: [user-experience.md](../rules/user-experience.md#action-and-continuation) (skip for backend-only).
- Investigating/drafting: [code-quality.md](../rules/code-quality.md), [code-structure.md](../rules/code-structure.md), [doctrine.md](doctrine.md).
- Asking/drafting/writing: [Asking the user](../rules/writing-style.md#asking-the-user), [Plain language](../rules/writing-style.md#plain-language), [reference.md](reference.md).

## Process

1. Read the prompt and any named ticket; determine draft-only vs tracker write and infer repo/tracker facts.
2. Investigate the problem and code in chat (no intermediate tickets or saved research files); run [public boundary investigation](doctrine.md#public-boundary-investigation) when warranted.
3. Run `/grill-me` ([decision guidance](doctrine.md#grill), [readiness check](../grill-me/doctrine.md#readiness-check)) for unresolved consequential choices; revise in chat as answers arrive.
4. Draft the [Plan body](reference.md#plan) with dependency-ordered [work items](doctrine.md#implementation-items) and work kind. Split into [PR-sized subissues](doctrine.md#pr-sized-subissues) + [stack handoff](reference.md#stack-handoff) when multiple reviewable PRs help. Scrub to [final-version description](doctrine.md#final-version-description).
5. Run [fresh-executor handoff](doctrine.md#fresh-executor-handoff) and resolve blockers, then show the complete final draft once in a Locked in message (no Questions).
6. Draft-only: stop. Authorized write: gather missing priority/assignee/tracker in one batch, write via [Tracker write](reference.md#tracker-write), read back saved body/links, and report URLs, metadata, stack order, and any gaps without reprinting the body.
