---
name: review
description: Use when the user asks to review, check, or audit a branch, a diff, or a PR, or a build reaches its review gate. Repeated review and fix rounds go to review-loop.
category: Code
---

# Review

Locate the change via [selective navigation](../rules/main-context.md#selective-navigation), then read the implementations needed to judge it.

## Read when

- Every run: [contract.md](contract.md).
- Selecting a reviewer: [subagent roles](../rules/main-context.md#subagent-roles), [task affinity](../rules/main-context.md#task-affinity).
- Touched UI flow: [user-experience.md](../rules/user-experience.md), `docs/design.md`, [interaction review](contract.md#interaction-review).
- Combined-result gate: [fresh review context](contract.md#fresh-combined-review-context).
- Tests back a claim: [test claim review](contract.md#test-claim-review); recommending a test: [test recommendation](contract.md#test-recommendation).
- Knip / complexity: [static-checks.md](static-checks.md).
- GitHub PR: [reference.md](reference.md).

## Pick the target

- **Local branch diff** (default): results stay in chat. Pick mode (`initial`, `remediation`, `full-rescan`) under [Modes](contract.md#modes).
- **GitHub PR** (user start only): drafts inline/conversation comments and asks one publish question.

## Local branch diff

1. Pin the fixed point and inspect the shipped diff.
2. Bind Spec to parent [execution context](../rules/planning.md#execution-context), else user request -> ticket/PR -> repo docs. With no spec, say so and run Standards only.
3. Run Standards pass and Spec pass over the whole diff with evidence.
4. Report stable finding IDs and `Fix now` / `Follow-up` / `Optional nit` in chat.
   - **Parent owns next step:** return findings to orchestrator ([nested capabilities](../rules/planning.md#nested-capabilities)).
   - **User one-off:** stop after reporting; if fixes were requested, hand off to `/review-loop` (1-round budget).

## GitHub PR

1. Pin `headSha`; load PR body, commits, diff, all review comments/threads (including resolved), and `previousReviewedHead`.
2. Run Standards + Spec + PR extras. On initial review, run `initial`; on follow-up, run **Pass A** then **Pass B** ([reference.md](reference.md#follow-up-passes)).
3. Show all drafts in chat, ask one publish question, run the stale-head guard, and post only after approval ([reference.md](reference.md)).
