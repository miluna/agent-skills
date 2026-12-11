#!/usr/bin/env bash
# Create or update symlinks from this repo's skills into a skills directory.
#
# Usage: scripts/link_skills.sh [--dry-run] [TARGET_DIR]
#   TARGET_DIR  destination directory (default: ~/workspace/custom-skills)
#   --dry-run   print what would change without touching anything
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
skills_dir="$repo/skills"
target="$HOME/workspace/custom-skills"
dry_run=0

while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) dry_run=1; shift ;;
    -h|--help) sed -n '2,6p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 0 ;;
    -*) echo "unknown option: $1" >&2; exit 2 ;;
    *) target="$1"; shift ;;
  esac
done

# Expand a leading ~ in a quoted argument.
case "$target" in "~"|"~/"*) target="$HOME${target#\~}" ;; esac

run() { if [ "$dry_run" -eq 1 ]; then echo "[dry-run] $*"; else "$@"; fi; }

run mkdir -p "$target"

# 1. Create or update links for every skill folder.
for skill_md in "$skills_dir"/*/SKILL.md; do
  [ -e "$skill_md" ] || continue
  src="$(dirname "$skill_md")"
  name="$(basename "$src")"
  link="$target/$name"

  if [ -L "$link" ]; then
    if [ "$(readlink "$link")" = "$src" ]; then
      echo "ok        $name"
    else
      echo "update    $name"
      run ln -sfn "$src" "$link"
    fi
  elif [ -e "$link" ]; then
    echo "skip      $name (exists and is not a symlink)" >&2
  else
    echo "link      $name"
    run ln -s "$src" "$link"
  fi
done

# 2. Remove broken links that point into this repo (deleted or renamed skills).
for link in "$target"/*; do
  [ -L "$link" ] || continue
  dest="$(readlink "$link")"
  case "$dest" in
    "$skills_dir"/*)
      if [ ! -e "$link" ]; then
        echo "remove    $(basename "$link") (broken)"
        run rm "$link"
      fi
      ;;
  esac
done
