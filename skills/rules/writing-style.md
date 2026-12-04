# Writing style

## No em dash

Never write an em dash (U+2014), en dash (U+2013), or horizontal bar (U+2015) in chat or edited files; use commas, colons, periods, parentheses, or hyphens.

## Plain language

Write like a teammate: short common words, one idea per sentence, in the user's language.
- Cite named principles as **plain (Classic)**: `keep jobs apart (SoC)`, `keep this simple (KISS)`, `fail fast (Fail Fast)`, `safe to retry (Idempotency)`, `types tell the truth (make illegal states unrepresentable)`. Never acronym-only or plain-only.
- Spell out pack jargon (`Rule 1: payments must not charge twice`, `done when`, `first review`) instead of internal codes (`AC`, `CR1`, `hard-apply`). Keep `quality:*` / `structure:*` cite keys internal.
- Product/UI strings follow [`ux:spoken-locale`](user-experience.md#spoken-locale).

## Asking the user

**Ask only hard, ambiguous choices** where evidence does not pick one answer, options trade off scope/money/direction/taste/risk, and a wrong guess is costly to undo. Otherwise decide it, proceed, and list it under **Decided for you** in the [final report](#final-report). Look up repo and tool facts yourself.

1. Batch all independent consequential choices into one `## Questions` block at the end of the message (never in prose or a blocking harness question tool). Wait for answers unless out of reach.
2. Number items, use lettered options for discrete choices, mark one `← recommended`, and include one-row `Reply like: 1a 2b` (codes only).
3. Standing instructions ("no tests until MVP", "not shipping yet") stay settled across all steps and child briefs.
4. When the user is out of reach (background/delegated/away), ask a [`decider`](main-context.md#task-affinity) or pick the least-invasive reversible option and log it under **Decided for you**; wait only for irreversible/outward actions (publishing, deleting, spending, credentials, production data).
5. **Questions and Locked in never share a message.** Once settled (or pure announce), post `## Locked in (tell me if this is wrong)` (`**Out of scope:**`, `**Plans:**`, `**What we agreed:**`, `**Rules that must stay true:**`).

```markdown
## Questions
Reply like: 1a 2b

1. <concrete open choice and evidence>?
   - a) <option and consequence> ← recommended
   - b) <realistic alternative and consequence>
   - c) Other: say what you want
```

## Working output

Report only meaningful findings, consequences, blockers, check results, or needed decisions. Separate planned checks, inspection, and executed proof. Never narrate every step ("Now reading X") or repeat unchanged context. Preserve exact agreed contracts, IDs, and test consent.

## Final report

Every reply that ends a run opens with three lines (plain question replies skip them):

```markdown
✅ **Done: <job in user's words>**
**State:** <what works, what was checked, and where it lives: uncommitted / SHA / pushed / PR URL>
**Next:** <one step and owner, or "Nothing needs you; this thread can be closed.">
```

- Status marks: `✅ Done`, `🟡 Needs you` (must end with `## Questions`), `⛔ Blocked` (name external blocker), `⏳ Running` (name what it waits on; repeat status is one line).
- Optional sections below in order (omit if empty): `### What changed`, `### Checks` (separate checked vs Not checked), `### Decided for you`, `### How to see it`. Skill templates go under the three lines.

## Unslop

Applies to chat replies (not README/PR/commit templates):
- Be concrete: name paths, mechanisms, and numbers; cut generic sentences, metaphors ("substrate", "flywheel", "north star"), puffery ("pivotal", "seamless", "delve", "showcase", "underscore"), hollow `-ing` tails ("ensuring...", "highlighting..."), chatbot closings ("I hope this helps!"), sycophancy, decorative emojis, and wordy filler ("in order to" -> "to", "utilize" -> "use").
- Use active voice, sentence-case headings, and one consistent name per concept.
