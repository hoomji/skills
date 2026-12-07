#!/usr/bin/env bash
# Symlinks all skill directories into ~/.claude/skills/ (Claude Code)
# and ~/.agents/skills/ (Codex).
# Run once after cloning, and again after adding new skills.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

skill_count=0
discover_skills() {
  local skill_file skill_dir skill_name i
  while IFS= read -r -d '' skill_file; do
    skill_dir="${skill_file%/*}"
    skill_name="${skill_dir##*/}"
    for ((i=0; i<skill_count; i++)); do
      if [[ "${skill_names[i]}" == "$skill_name" ]]; then
        printf 'Duplicate installed skill name "%s":\n  %s\n  %s\nRename one skill directory (and its frontmatter name) before installing. No links were changed.\n' \
          "$skill_name" "${skill_dirs[i]}" "$skill_dir" >&2
        return 1
      fi
    done
    skill_dirs[skill_count]="$skill_dir"
    skill_names[skill_count]="$skill_name"
    skill_count=$((skill_count + 1))
  done < <(find "$SCRIPT_DIR/skills" -type f -name SKILL.md -print0)
}

link_skills() {
  local target_dir="$1" i
  mkdir -p "$target_dir"
  for ((i=0; i<skill_count; i++)); do
    ln -sfn "${skill_dirs[i]}" "$target_dir/${skill_names[i]}"
    echo "  linked: ${skill_names[i]} -> ${skill_dirs[i]}"
  done
}

discover_skills
echo "Installing skills..."
link_skills "$HOME/.claude/skills"
link_skills "$HOME/.agents/skills"
echo "Done."
