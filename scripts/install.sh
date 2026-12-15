#!/usr/bin/env bash
set -euo pipefail

# Usage: ./install.sh [dsh|claude|codex|cursor|gemini|project] [user|project] [project-root]
agent="${1:-dsh}"
scope="${2:-user}"
project_root="${3:-$PWD}"

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
skill_name="academic-english-toolkit"
source_dir="$script_dir/../skills/$skill_name"

if [[ ! -d "$source_dir" ]]; then
  echo "Skill source not found: $source_dir" >&2
  exit 1
fi

roots=()

if [[ "$scope" == "project" ]]; then
  project_root="$(cd "$project_root" && pwd)"
  case "$agent" in
    dsh)      roots+=("$project_root/.dsh/skills") ;;
    claude)   roots+=("$project_root/.claude/skills") ;;
    project)  roots+=("$project_root/.agents/skills" "$project_root/.claude/skills") ;;
    *)        roots+=("$project_root/.agents/skills") ;;
  esac
else
  case "$agent" in
    dsh)      roots+=("$HOME/.dsh/skills") ;;
    claude)   roots+=("$HOME/.claude/skills") ;;
    codex)    roots+=("$HOME/.agents/skills") ;;
    cursor)   roots+=("$HOME/.cursor/skills") ;;
    gemini)   roots+=("$HOME/.gemini/skills") ;;
    project)  echo "Use 'project' as the scope, not the user scope." >&2; exit 1 ;;
    *)        echo "Unknown agent: $agent" >&2; exit 1 ;;
  esac
fi

for root in "${roots[@]}"; do
  mkdir -p "$root"
  destination="$root/$skill_name"
  rm -rf "$destination"
  cp -R "$source_dir" "$destination"
  echo "Installed: $destination"
done

echo
echo "Start a new session (or reload the agent) and check that the skill is listed."
echo "Example prompt: Use academic-english-toolkit to review my paragraph and its source use."
