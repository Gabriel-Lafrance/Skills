---
name: formal-verification
description: Use only when the user asks for /formal-verification, to model-check a race, retry, state machine, parser, or unsafe code, to prove an invariant tests cannot reach, or to check that an existing formal model still matches the code.
category: Code
disable-model-invocation: true
---

# Formal verification

A test checks the cases someone thought of; formal verification checks every case in a stated scope. The user must be able to trust and act on the result without learning the verification language.

Adapted from pstack's [create](https://github.com/cursor/plugins/tree/b4a4f6151b8e77f8d71045f09f553a733cf0ed37/pstack/skills/create-formal-verification-skill) and [maintain](https://github.com/cursor/plugins/tree/b4a4f6151b8e77f8d71045f09f553a733cf0ed37/pstack/skills/maintain-formal-verification-skill) formal verification skills (MIT).

Read [code-quality.md](../rules/code-quality.md) and [code-structure.md](../rules/code-structure.md) before writing verification code. No project verify skill yet: [Create](#create). One exists and code moved under it: [Maintain](#maintain).

## The bars

- **True to the code**: every part points to code a reviewer can open; one indivisible step in the code is one step in the model; names come from the repo.
- **Able to fail**: a scratch change that removes a guard or reorders a step breaks the property; for a standalone model, replay its counterexample against the broken code.
- **Findings stay findings**: a failing property is reported with its counterexample. Never weaken the property or model to pass, and edit product code only when asked.
- **Honest scope**: state bounds, assumptions, and omissions; a pass covers the model or bound, not the system.
- **Readable without the tool**: property and harm in one sentence each; counterexamples as steps in the code's words.
- **Cheap to rerun**: one command, a reproducible tool version, fast enough to use on every relevant change.
- **In step**: record covered files and functions and the commit last confirmed (the sync commit).

## Create

1. **Pick the target** from the code: the promise whose break costs users most and tests rarely reach, not the easiest to verify. Ask only what you cannot observe.
2. **Let the question pick the tool**: a small TLA+ model for ordering, a code verifier for overflow or data-structure invariants, a proof assistant for every size; prefer what developers can install. When none fits, probe the real code with generated inputs in scratch or propose a test through [verification](../verification/SKILL.md) ([accepted tests](../rules/no-unrequested-tests.md) only), call sampled results sampled, and stop before generating a skill.
3. **Generate the project verify skill** in the existing skill root, readable cold mid-change: covered code, commands, bounds, how to tell a code bug from a modeling error, and the sync commit (for uncommitted code, the revision and diff, with the sync commit unset). For TLA+ results point to [`/statechart`](../statechart/SKILL.md).
4. **Prove it**: run the skill as written on the scratch break, confirm it catches it, drop the scratch changes, confirm the original result.
5. **Hand off**: what was verified, tool and why, bounds, findings, how to run it, what is uncovered.

## Maintain

A pass on a stale description looks like a proof and is not. Give each check one outcome: **in sync**, **updated**, **bug** (the description is current and the code breaks it), or **blocked** (say why).

1. **Find the checks** by what they run. Collect property, covered code, bounds, command, sync commit (absent: the last commit touching verification files, and say so).
2. **Run as is** before changing anything.
3. **Read every change** to covered code since the sync commit, including moved or renamed code and new writers of guarded state. Classify each: no effect; the description no longer matches; the promise changed on purpose (cite the doc, test, changelog, or commit); or the promise may be broken.
4. **Update from the code, not from the result.** Change a property only for an intentional promise change, recording old, new, and evidence. Report any reduced bound.
5. **Rerun and judge.** Pass: prove it can still fail with a scratch break. Fail: replay the counterexample step by step; an impossible step means the verification is wrong, a fully possible one is a bug, so name the introducing commit and the harm.
6. **Update the verify skill**; advance the sync commit only for a completed check on committed code.
7. **Report** per check: outcome, what changed and why, drift versus code bugs, and new code still uncovered.

Keep verification updates in their own change, separate from any product fix.
