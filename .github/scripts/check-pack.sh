#!/usr/bin/env bash
# Checks the pack's own rules. Run from anywhere inside the repo.
# Uses only bash, git, grep, awk, sed, tr, wc, and cmp.
set -euo pipefail

export LC_ALL=C.UTF-8
source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
cd "$(git rev-parse --show-toplevel)"
shopt -s nullglob

# Each package is copied flat into one skill root on install (see INSTALL.md).
PACKAGES=(skills addons/*)

failures=0

fail() {
  echo "FAIL: $*"
  failures=$((failures + 1))
}

# Tracked files plus new untracked ones, so a local run sees work in progress.
repo_files() {
  git ls-files --cached --others --exclude-standard | while IFS= read -r f; do
    [[ -f "$f" ]] && printf '%s\n' "$f"
  done
}

check_agents_size() {
  local size
  size=$(wc -c <AGENTS.md)
  ((size < 8192)) || fail "AGENTS.md is $size bytes (limit: under 8192)"
}

check_agents_marker() {
  [[ "$(head -n 1 AGENTS.md)" == '<!-- gabriel-skills-agents -->' ]] ||
    fail "AGENTS.md first line is not <!-- gabriel-skills-agents -->"
}

# Prints the repo file behind a skill-root path such as rules/x.md.
resolve() {
  local package
  for package in "${PACKAGES[@]}"; do
    [[ -f "$package/$1" ]] && { printf '%s\n' "$package/$1"; return 0; }
  done
  return 1
}

# Prints the package a repo path belongs to, or nothing for root docs.
package_of() {
  local package
  for package in "${PACKAGES[@]}"; do
    [[ "$1" == "$package"/* ]] && { printf '%s\n' "$package"; return 0; }
  done
  return 0
}

skill_files() {
  local package
  for package in "${PACKAGES[@]}"; do
    printf '%s\n' "$package"/*/SKILL.md
  done
}

# Prints each backticked .md path in the File column of the AGENTS.md Read when table.
read_when_paths() {
  awk '
    /^## Read when[ \t]*$/ { inside = 1; next }
    inside && /^## / { exit }
    inside && /^\|/ {
      n = split($0, cells, "|")
      file = cells[n - 1]
      while (match(file, /`[^`]+`/)) {
        print substr(file, RSTART + 1, RLENGTH - 2)
        file = substr(file, RSTART + RLENGTH)
      }
    }
  ' AGENTS.md | grep '\.md$' | grep -vxF 'docs/design.md' || true
}

check_read_when_files() {
  local path
  while IFS= read -r path; do
    resolve "$path" >/dev/null || fail "AGENTS.md Read when table names $path, which does not exist"
  done < <(read_when_paths)
}

# Prints each backticked folder/file.md path in one AGENTS.md section. $1 is the heading text.
section_paths() {
  awk -v heading="## $1" '
    $0 == heading { inside = 1; next }
    inside && /^## / { exit }
    inside {
      line = $0
      while (match(line, /`[^` ]+\/[^` ]+\.md`/)) {
        print substr(line, RSTART + 1, RLENGTH - 2)
        line = substr(line, RSTART + RLENGTH)
      }
    }
  ' AGENTS.md
}

check_section_files() {
  local section path
  for section in Skills Rules; do
    while IFS= read -r path; do
      resolve "$path" >/dev/null || fail "AGENTS.md $section section names $path, which does not exist"
    done < <(section_paths "$section")
  done
}

check_description_length() {
  local file words
  while IFS= read -r file; do
    words=$(frontmatter_description "$file" | wc -w)
    ((words <= 60)) || fail "$file: description is $words words (limit: 60)"
  done < <(skill_files)
}

check_no_dashes() {
  local hits
  # Byte patterns for U+2013, U+2014, U+2015, so BSD grep (no -P) finds them too.
  hits=$(repo_files | tr '\n' '\0' |
    LC_ALL=C xargs -0 grep -nI -e $'\xe2\x80\x93' -e $'\xe2\x80\x94' -e $'\xe2\x80\x95' -- 2>/dev/null || true)
  [[ -z "$hits" ]] && return 0
  while IFS= read -r hit; do
    fail "dash character at ${hit%%:*}:$(cut -d: -f2 <<<"$hit")"
  done <<<"$hits"
}

check_skill_frontmatter() {
  local file folder name desc
  while IFS= read -r file; do
    folder=$(basename "$(dirname "$file")")
    name='' desc=''
    { IFS= read -r name || true; IFS= read -r desc || true; } < <(frontmatter_fields "$file")
    [[ "$name" == "$folder" ]] || fail "$file: frontmatter name '$name' is not '$folder'"
    [[ "$desc" == 1 ]] || fail "$file: frontmatter description is missing or empty"
  done < <(skill_files)
}

# Prints "line<TAB>target" for each markdown link outside fences and inline code.
extract_links() {
  awk '
    /^[ \t]*(```|~~~)/ { fenced = !fenced; next }
    fenced { next }
    {
      text = $0
      gsub(/`[^`]*`/, "", text)
      while (match(text, /\]\([^)]+\)/)) {
        target = substr(text, RSTART + 2, RLENGTH - 3)
        sub(/[ \t].*/, "", target)
        gsub(/^<|>$/, "", target)
        printf "%d\t%s\n", NR, target
        text = substr(text, RSTART + RLENGTH)
      }
    }
  ' "$1"
}

# Prints GitHub heading slugs for a markdown file, with -1, -2 for duplicates.
heading_slugs() {
  awk '
    /^[ \t]*(```|~~~)/ { fenced = !fenced; next }
    fenced { next }
    /^#{1,6}[ \t]/ { sub(/^#+[ \t]+/, ""); sub(/[ \t]+#*[ \t]*$/, ""); print }
  ' "$1" |
    sed -E 's/\[([^]]*)\]\([^)]*\)/\1/g' |
    tr 'A-Z' 'a-z' |
    tr -d '!"#$%&'\''()*+,./:;<=>?@[\\]^`{|}~' |
    tr ' ' '-' |
    awk '{ n = seen[$0]++; print (n ? $0 "-" n : $0) }'
}

is_external() {
  [[ "$1" =~ ^(https?:|mailto:) ]]
}

# Prints the file a link points to; a pure #anchor points to the linking file.
link_destination() {
  local file=$1 path=${2%%#*}
  [[ -z "$path" ]] && { printf '%s\n' "$file"; return 0; }
  printf '%s\n' "$(dirname "$file")/$path"
}

has_anchor() {
  local dest=$1 target=$2
  [[ "$target" != *"#"* || "$dest" != *.md ]] && return 0
  heading_slugs "$dest" | grep -qxF -- "${target#*#}"
}

check_one_link() {
  local file=$1 line=$2 target=$3 dest
  is_external "$target" && return 0
  dest=$(link_destination "$file" "$target")
  [[ -e "$dest" ]] || { fail "$file:$line: broken link $target"; return 0; }
  has_anchor "$dest" "$target" || fail "$file:$line: missing anchor $target"
  check_stays_in_package "$file" "$line" "$target" "$dest"
}

# A link that leaves its package breaks once installed: write `rules/x.md` instead.
check_stays_in_package() {
  local from to
  from=$(package_of "$1")
  [[ -z "$from" ]] && return 0
  to=$(cd "$(dirname "$4")" && git rev-parse --show-prefix)$(basename "$4")
  [[ "$(package_of "$to")" == "$from" ]] ||
    fail "$1:$2: link $3 leaves $from; name the skill-root path in backticks"
}

check_links() {
  local file line target
  while IFS= read -r file; do
    while IFS=$'\t' read -r line target; do
      check_one_link "$file" "$line" "$target"
    done < <(extract_links "$file")
  done < <(repo_files | grep '\.md$')
}

# Every backticked path.md#anchor in AGENTS.md must name a skill-root file with that heading.
check_agents_anchors() {
  local ref file
  while IFS= read -r ref; do
    file=$(resolve "${ref%%#*}") || { fail "AGENTS.md names $ref, but the file does not exist"; continue; }
    heading_slugs "$file" | grep -qxF -- "${ref#*#}" ||
      fail "AGENTS.md names $ref, but that file has no such heading"
  done < <(grep -o '`[^` ]*\.md#[^` ]*`' AGENTS.md | tr -d '`')
}

# Backticked skill-root paths are how one package points at another, so they must resolve too.
check_skill_root_paths() {
  local file ref path head dest skills
  skills=" rules $(skill_files | awk -F/ '{ print $(NF - 1) }' | tr '\n' ' ')"
  while IFS= read -r file; do
    while IFS= read -r ref; do
      path=${ref%%#*}
      head=${path%%/*}
      [[ "$skills" == *" $head "* || "$path" == */SKILL.md ]] || continue
      dest=$(resolve "$path") || { fail "$file: names $ref, which does not exist"; continue; }
      has_anchor "$dest" "$ref" || fail "$file: missing anchor $ref"
    done < <(grep -oE '`[a-z0-9-]+/[A-Za-z0-9_.-]+\.md(#[a-z0-9-]+)?`' "$file" | tr -d '`')
  done < <(repo_files | grep -E '^(skills|addons)/.*\.md$')
}

# Two packages shipping the same path would overwrite each other on install.
check_install_collisions() {
  local path
  while IFS= read -r path; do
    fail "two packages ship $path"
  done < <(repo_files | grep -E '^(skills|addons)/' | sed -E 's#^(skills|addons/[^/]+)/##' | sort | uniq -d)
}

# Word budgets for what an agent reads on one journey. Words, not lines, so rewrapping cannot move
# the number. Raise a cap only with a stated reason (how-to.md).
RULES=skills/rules
BUDGETS=(
  "build-start|2400|AGENTS.md $RULES/execution.md $RULES/code-quality.md $RULES/code-structure.md"
  "build-full|8700|AGENTS.md $RULES/execution.md $RULES/code-quality.md $RULES/code-structure.md $RULES/strong-foundation.md $RULES/planning.md $RULES/user-experience.md $RULES/main-context.md $RULES/writing-style.md $RULES/keep-it-simple.md $RULES/testing.md $RULES/no-unrequested-tests.md skills/verification/SKILL.md skills/verification/doctrine.md skills/verification/reference.md skills/review/SKILL.md skills/review/contract.md"
  "review-start|3330|AGENTS.md skills/review/SKILL.md skills/review/contract.md $RULES/code-quality.md $RULES/code-structure.md"
  "pack-total|53000|@pack"
)

# Prints the files of one journey; @pack means AGENTS.md plus every skills markdown file.
budget_files() {
  if [[ "$1" == @pack ]]; then
    echo AGENTS.md
    repo_files | grep -E '^(skills|addons)/.*\.md$'
  else
    tr ' ' '\n' <<<"$1"
  fi
}

check_read_budgets() {
  local entry name cap files file total
  for entry in "${BUDGETS[@]}"; do
    IFS='|' read -r name cap files <<<"$entry"
    total=0
    while IFS= read -r file; do
      [[ -f "$file" ]] || { fail "read budget $name lists $file, which does not exist"; continue; }
      total=$((total + $(wc -w <"$file")))
    done < <(budget_files "$files")
    echo "$name: $total words (cap $cap)"
    ((total <= cap)) || fail "read budget $name is $total words (cap: $cap)"
  done
}

# Each skill must be routable: in the AGENTS.md Skills table, and in the generated README catalog.
check_skill_registries() {
  local file name skills_table
  skills_table=$(awk '/^## Skills[ \t]*$/ { inside = 1; next } inside && /^## / { exit } inside && /^\|/' AGENTS.md)
  while IFS= read -r file; do
    name=$(basename "$(dirname "$file")")
    grep -qF "\`$name/SKILL.md\`" <<<"$skills_table" ||
      fail "AGENTS.md Skills table does not list $name/SKILL.md"
  done < <(skill_files)
  bash "$(dirname "${BASH_SOURCE[0]}")/build-readme-skills.sh" --check || fail "README.md skills catalog is stale"
}

main() {
  local check
  for check in check_agents_size check_agents_marker check_read_when_files check_section_files check_agents_anchors \
    check_no_dashes check_skill_frontmatter check_description_length check_links check_skill_root_paths \
    check_install_collisions check_skill_registries check_read_budgets; do
    echo "== $check"
    "$check"
  done
  if ((failures > 0)); then
    echo "$failures check failure(s)"
    exit 1
  fi
  echo "All checks passed"
}

main "$@"
