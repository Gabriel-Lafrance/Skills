# Shipping

Applies whenever cutting a branch or creating/updating a GitHub PR. Templates and Change diagram rules: [shipping-templates.md](shipping-templates.md). A delegated child leaves shipping to its parent.

## Branch names

`{type}/{ticket}-{slug}` (under ~60 chars, lowercase kebab-case slug):
- `type`: `feature` | `tweak` | `bug` | `refactor` | `chore` (matches ticket kind).
- `ticket`: Linear ID (`IN-1234`), GitHub issue (`42`), or `no-ticket` (only when user says there is none).

## Shipping rules

- A request to commit means commit **and push**: the request authorizes the push of that branch.
- Never commit, push, or force-push to `main`, `master`, `dev`, or the default branch (exception: [solo repos](#solo-repos)).
- A new branch must never track a protected branch (`origin/dev`, `origin/main`, `origin/master`). Push only `HEAD:refs/heads/<new-branch>`.
- Show the complete PR title and body and wait for approval before creating, unless whole-stack publishing is authorized.
- Use the [body template](shipping-templates.md#body-template) ending with [blast radius and merge danger](shipping-templates.md#blast-radius-and-merge-danger). Summarize `/verification` handoff under Notes.
- Pass the [CI mirror](#ci-mirror) before pushing. Use the harness PR tool if present, else `gh pr create`/`gh pr edit`. Update an existing PR on the branch instead of opening a second.

## Solo repos

If repo `AGENTS.md` says `Shipping: solo, push to main` (or user says so for one run): commit on default branch, sync if behind, pass the [CI mirror](#ci-mirror), then `git push origin HEAD:refs/heads/<default>`. Never force-push.

## Stacked pull requests

An explicit request like "implement all children and open stacked PRs" authorizes branches, scoped commits, pushes, and draft PRs (unless ready-for-review was requested) for that set without repeating publish questions (show each title/body first). Excludes merging, force-pushing, and tracker status changes.
- Use each child's ticket ID/kind; first PR targets the integration branch, dependent PRs target their predecessor's branch.
- Review/describe only the child's delta against its PR base; link child, parent, prerequisite PRs, and stack position in Notes.
- Implementing a parent's children: read parent, children, dependencies, existing branches and PRs, and decisions; reuse finished work; cut each child branch from its prerequisite base; verify each against its own base, fixing failures before dependents; then check a tree holding all children. A plan's proposed tests authorize none.
- Every PR in the stack passes its checks before dependent PRs are included or merged; reuse existing PRs on resume; if an ancestor changes or merges, refresh descendants and recheck without force-pushing. Return a summary table of child tickets, PR URLs, branches, and bases.

## Risky changes and the review loop

Risky: auth, permissions, money, data migration or persisted formats, concurrency, public contracts, or anything hard to roll back. Name the risk in the PR (or in the reply when there is no PR) and ask whether the user wants a review loop to confirm it works. [`/review-loop`](../review-loop/SKILL.md) runs only on that yes or an explicit ask (3 rounds under [review budget](../review/contract.md#review-budget)). Merging requires user approval.

## CI mirror

Inspect repo instructions, hooks, CI jobs, and required checks. Run mandatory local commands and checks selected by [verification scope](execution.md#verification-scope); run a full local CI mirror only when required by the repo, requested by the user, or warranted by cross-cutting risk. Never bypass hooks, edit workflows to skip checks, alter branch protection rules, or weaken required checks. Never declare a PR ready or merge while required CI checks are pending or failed on the current head SHA. Fix or report failed/unavailable checks; report remote CI status accurately on the actual head.

## Process

1. **Inspect git:** fetch base; check `git status`, branch, remotes/base, ahead/behind, diff summary. Stop if no commits ahead; sync under [Git sync only](execution.md#git-sync-only) if behind; commit only authorized scoped changes if dirty.
2. **Lock type and ticket:** ask for change type and ticket ([Asking the user](writing-style.md#asking-the-user)) unless already clear.
3. **Branch and push:** announce branch in Locked in; create standalone branch without tracking protected refs (`git switch --no-track -c <new-branch> <base-sha>`, or `git branch --unset-upstream` on existing local branch). Pass [CI mirror](#ci-mirror), confirm upstream is unset or `origin/<new-branch>`, then `git push -u origin HEAD:refs/heads/<new-branch>`. Never force-push.
4. **Draft & publish:** unless whole-stack publishing is authorized, ask whether to publish, draft, or stop at the branch. Build title/body with [body template](shipping-templates.md#body-template), show full draft, and on approval create/update PR via harness PR tool or `gh`. Return PR URL; leave Linear comments/status untouched.
