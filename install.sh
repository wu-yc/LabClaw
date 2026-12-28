#!/usr/bin/env bash
# Copy LabClaw skills into an agent's skill folder.
set -euo pipefail

usage() {
  cat <<'TEXT'
Usage: ./install.sh [--dest DIR] [--force] [domain ...]

Domains: bio vision pharma med general literature visualization (default: all)

  --dest DIR   Where to put the skills (default: ~/.openclaw/workspace/skills).
               For Claude Code use ~/.claude/skills.
  --force      Replace skills of the same name that are already there.

Examples:
  ./install.sh bio literature
  ./install.sh --dest ~/.claude/skills pharma
TEXT
}

source_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/skills"
dest="$HOME/.openclaw/workspace/skills"
force=false
domains=()

while [ $# -gt 0 ]; do
  case "$1" in
    --dest) [ $# -ge 2 ] || { usage >&2; exit 2; }; dest="$2"; shift ;;
    --force) force=true ;;
    -h | --help) usage; exit 0 ;;
    -*) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
    *)
      [ -d "$source_dir/$1" ] || { echo "Unknown domain: $1" >&2; usage >&2; exit 2; }
      domains+=("$1") ;;
  esac
  shift
done
[ ${#domains[@]} -gt 0 ] || domains=(bio vision pharma med general literature visualization)

mkdir -p "$dest"
installed=0
skipped=0
for domain in "${domains[@]}"; do
  for skill in "$source_dir/$domain"/*/; do
    name="$(basename "$skill")"
    if [ -e "$dest/$name" ]; then
      if ! $force; then
        skipped=$((skipped + 1))
        continue
      fi
      rm -rf "${dest:?}/${name:?}"
    fi
    cp -R "$skill" "$dest/$name"
    installed=$((installed + 1))
  done
done

echo "Installed $installed skills in $dest"
[ "$skipped" -eq 0 ] || echo "Kept $skipped skills that were already there. Use --force to replace them."

total="$(find "$dest" -name SKILL.md | wc -l | tr -d ' ')"
if [ "$total" -gt 150 ]; then
  cat <<TEXT

$dest now holds $total skills. By default OpenClaw loads at most 200 skills from one
folder and shows the model at most 150. Install fewer domains, or raise the limits:

  openclaw config set skills.limits.maxSkillsLoadedPerSource 400
  openclaw config set skills.limits.maxSkillsInPrompt 400
  openclaw config set skills.limits.maxSkillsPromptChars 120000

The last setting makes every request longer, by up to 120,000 characters.
TEXT
fi
