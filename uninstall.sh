#!/bin/sh
# Remove my skills from the agents you pick: the rjstack plugin from Claude Code, the links from the rest.
# Run: curl -fsSL https://raw.githubusercontent.com/robotjoosen/dotagents/main/uninstall.sh | sh
# Only links into ~/.local/share/dotagents are removed. When no agent has any left,
# that clone is deleted too, unless it has local changes.
set -eu

repo="$HOME/.local/share/dotagents"
[ -d "$repo/.git" ] || { echo "not installed: $repo does not exist" >&2; exit 1; }
. "$repo/agents.sh"

linked() {
  agents | while IFS='|' read -r name home dir; do
    if [ -n "$(my_links "$dir")" ] || { [ "$dir" = "$claude_skills" ] && has_plugin; }; then
      echo "$name|$dir"
    fi
  done
}

targets=$(pick "$(linked)" "Uninstall from which agents?") || exit 1

echo "$targets" | while read -r target; do
  echo "== $target"
  if [ "$target" = "$claude_skills" ] && has_plugin; then
    claude plugin uninstall "$plugin" </dev/null
    claude plugin marketplace remove "$marketplace" </dev/null
  fi
  remove_links "$target"
done

if [ -z "$(linked)" ]; then
  if [ -n "$(git -C "$repo" status --porcelain)" ]; then
    echo "kept $repo: it has local changes" >&2
  else
    rm -rf "$repo"
    echo "deleted $repo"
  fi
fi
