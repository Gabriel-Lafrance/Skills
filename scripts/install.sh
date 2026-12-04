#!/usr/bin/env bash
# Install every Gabriel skill. With --with-addons, also install the curated
# skills from other packs listed in addons.txt (from upstream, never vendored).
# This script copies skill folders only. Run /setup-gabriel-skills in your
# agent chat to place AGENTS.md where your harness reads it.
set -u

usage() {
  cat <<'EOF'
Usage: scripts/install.sh [--with-addons] [--project] [--dry-run]

  (no flags)      Install every Gabriel skill at user level (-g).
  --with-addons   Also install each add-on in scripts/addons.txt.
  --project       Install into this repo instead of user level.
  --dry-run       Print the commands without running them.
EOF
}

WITH_ADDONS=0
DRY_RUN=0
# Single flag or empty. Expanded unquoted on purpose (no spaces possible).
SCOPE_FLAG="-g"
SCOPE_NAME="user level"

for arg in "$@"; do
  case "$arg" in
    --with-addons) WITH_ADDONS=1 ;;
    --project) SCOPE_FLAG=""; SCOPE_NAME="this repo" ;;
    --dry-run) DRY_RUN=1 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown argument: $arg" >&2; usage >&2; exit 2 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

run() {
  if [ "$DRY_RUN" -eq 1 ]; then
    printf '+'
    printf ' %q' "$@"
    printf '\n'
  else
    "$@"
  fi
}

echo "Installing Gabriel skills ($SCOPE_NAME)..."
run npx --yes skills@latest add gabriel-lafrance/skills --all $SCOPE_FLAG || {
  echo "Pack install failed. Add-ons not attempted." >&2
  exit 1
}

if [ "$WITH_ADDONS" -eq 1 ]; then
  ADDONS_FILE="$SCRIPT_DIR/addons.txt"
  if [ ! -f "$ADDONS_FILE" ]; then
    echo "Missing $ADDONS_FILE" >&2
    exit 1
  fi
  failures=0
  while read -r skill repo extra || [ -n "${skill:-}" ]; do
    case "${skill:-}" in
      ''|'#'*) continue ;;
    esac
    if [ -z "${repo:-}" ] || [ -n "${extra:-}" ]; then
      echo "Skipping malformed addons.txt line: $skill $repo $extra" >&2
      failures=$((failures + 1))
      continue
    fi
    if [ -n "$SCOPE_FLAG" ]; then
      installed_dir="$HOME/.agents/skills/$skill"
    else
      installed_dir=".agents/skills/$skill"
    fi
    if [ -e "$installed_dir" ]; then
      echo "Note: $skill already exists at $installed_dir; the skills CLI overwrites by folder name."
    fi
    echo "Installing add-on $skill from $repo ($SCOPE_NAME)..."
    run npx --yes skills@latest add "$repo" --skill "$skill" $SCOPE_FLAG -y || {
      echo "Add-on failed: $skill ($repo)" >&2
      failures=$((failures + 1))
    }
  done < "$ADDONS_FILE"
  if [ "$failures" -gt 0 ]; then
    echo "$failures add-on(s) failed. See lines above." >&2
    exit 1
  fi
fi

echo "Done. Run /setup-gabriel-skills in your agent chat to place AGENTS.md."
echo "Refresh later with: npx skills@latest update $SCOPE_FLAG -y"
