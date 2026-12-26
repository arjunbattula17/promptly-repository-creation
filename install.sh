#!/usr/bin/env bash
set -euo pipefail
unset CDPATH

source_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/skill"
target="$HOME/.claude/skills/promptly"

if [[ ! -f "$source_dir/SKILL.md" ]]; then
  echo "No skill found in $source_dir. Run install.sh from the repository itself, not through a link." >&2
  exit 1
fi
mkdir -p "$(dirname "$target")"
if [[ -L "$target" && "$(readlink "$target")" == "$source_dir" ]]; then
  echo "Already installed: $target"
  exit 0
fi
if [[ -e "$target" || -L "$target" ]]; then
  echo "Something else is already at $target. Move it away first, then run this again." >&2
  exit 1
fi
if [[ -e "$HOME/.claude/commands/promptly.md" ]]; then
  echo "A command named /promptly already exists in $HOME/.claude/commands. Rename it first." >&2
  exit 1
fi
ln -s "$source_dir" "$target"
echo "Installed. Start a new Claude Code session and type: /promptly <rough prompt>"
