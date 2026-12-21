# Install Gabriel skills

For the agent: the user gave you this repo to install, update, or remove the pack. Do it with plain file operations; there is no installer.

## What gets installed

| Part | Source | When |
| --- | --- | --- |
| Contract | `AGENTS.md` | Always |
| Core skills and rules | every folder in `skills/` | Always |
| `ui` addon: motion, UI prototypes, data stress tests, UI craft rules | every folder in `addons/ui/` | If chosen |
| `seo` addon: SEO, AEO, and GEO audits, articles, discovery | every folder in `addons/seo/` | If chosen |

## 1. Get the source

Use the checkout you were given, or shallow clone `https://github.com/Gabriel-Lafrance/Skills` into a temporary folder. Note the commit.

## 2. Ask once

Skip anything the user already said. For an update, keep the recorded scope and addons.

- **Scope:** this repo (recommended), this repo and user level, or user level only.
- **Addons:** `ui`, `seo`, both, or none.

## 3. Copy the skills

| Harness | This repo | User level |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` |
| Codex and others | `.agents/skills/` | `~/.agents/skills/` |

Use the rows for the harnesses the user actually has. The result is one flat skill root:

- Copy each folder in `skills/` into it.
- For each chosen addon, copy its skill folders into it, and copy the files of its `rules/` into `<skill root>/rules/`.
- Copy whole folders, keeping licenses and executable bits.

Then write `<skill root>/.gabriel-skills`, which records what the pack owns:

```text
source: https://github.com/Gabriel-Lafrance/Skills
commit: <sha>
addons: <names or none>
folders: <every folder you copied>
```

**Updating:** delete the folders listed in that file, then copy again. A dropped addon disappears the same way. A folder of the same name that the file does not list and that does not link to the pack is the user's own: keep it and report it.

## 4. Place `AGENTS.md`

A file is the pack's only when it contains `gabriel-skills-agents`. Write or refresh pack files. In anyone else's file, keep their text and append:

```markdown

## Gabriel skills

Also follow https://github.com/Gabriel-Lafrance/Skills/blob/main/AGENTS.md
```

| Scope | Write it to | Also |
| --- | --- | --- |
| This repo | workspace-root `AGENTS.md` | `@AGENTS.md` line in `CLAUDE.md` (Claude Code) or `GEMINI.md` (Gemini CLI); `read: AGENTS.md` in an existing `.aider.conf.yml` |
| Codex, user level | `$CODEX_HOME/AGENTS.md`, else `~/.codex/AGENTS.md` | |
| Claude Code, user level | `~/.claude/AGENTS.md` | `@AGENTS.md` line in `~/.claude/CLAUDE.md` |
| Gemini CLI, user level | `~/.gemini/AGENTS.md` | `@AGENTS.md` line in `~/.gemini/GEMINI.md` |

Cursor has no user-level `AGENTS.md`: say so. Only touch harness homes that already exist.

## 5. Clean up older installs

In the chosen scopes only:

- Delete these retired folders when one of their `.md` files links to the pack (`../rules/`, `../pack-shared/`, or `gabriel-skills`): `analyze`, `architecture`, `ask-gabriel`, `choreograph`, `code-review`, `create-formal-verification-skill`, `create-plan`, `create-test`, `design`, `find-animation-opportunities`, `gabriel-mode`, `gestures`, `goal`, `hillclimb`, `how`, `implement`, `improve-animations`, `just-do-it`, `maintain-formal-verification-skill`, `orchestrate`, `pack-shared`, `pr-review`, `publish`, `remove-animations`, `repair`, `setup-gabriel-skills`, `setup-toolkit`, `split-task`, `takeover-pr`, `task`, `task-with-tests`, `taste`, `trackers`, `validate`, `why`.
- If a target folder is a symlink (older skills.sh installs), remove the link, then copy.
- Delete `~/.claude/gabriel-skills/AGENTS.md` and its `@` line in `~/.claude/CLAUDE.md`, and any `gabriel-skills/follow-agents.mdc` under `.cursor/rules`.
- If a `gabriel-skills` plugin is installed, tell the user to uninstall it: it duplicates these skills and no longer updates.

## 6. Report

One line per action: path, then installed, updated, deleted, skipped, or failed, with the reason. Finish by checking that `<skill root>/rules/code-quality.md` and the placed `AGENTS.md` exist.

**To remove the pack:** delete the folders in `.gabriel-skills`, that file, and the pack's `AGENTS.md` or appended section.

## Extra skills from other repos

Offer these after the install. They stay under their own repo and license.

- `draw-icons` from https://github.com/ronykax/skills: custom SVG icon sets in a product's own style.
