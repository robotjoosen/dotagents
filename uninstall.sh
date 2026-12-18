#!/bin/sh
# Remove the links install.sh made from the agents you pick.
# Run: gh api repos/robotjoosen/dotagents/contents/uninstall.sh -H 'Accept: application/vnd.github.raw' | sh
# Only links into ~/.local/share/dotagents are removed. When no agent has any left,
# that clone is deleted too, unless it has local changes.
set -eu

repo="$HOME/.local/share/dotagents"
[ -d "$repo/.git" ] || { echo "not installed: $repo does not exist" >&2; exit 1; }
. "$repo/agents.sh"

# Print the links in skills folder $1 that point to one of my skills.
my_links() {
  my_skills | while read -r name; do
    if [ -L "$1/$name" ] && [ "$(readlink "$1/$name")" = "$repo/skills/$name" ]; then
      echo "$1/$name"
    fi
  done
}

linked() {
  agents | while IFS='|' read -r name home dir; do
    if [ -n "$(my_links "$dir")" ]; then echo "$name|$dir"; fi
  done
}

targets=$(pick "$(linked)" "Uninstall from which agents?") || exit 1

echo "$targets" | while read -r target; do
  echo "== $target"
  my_links "$target" | while read -r link; do
    rm "$link"
    echo "removed ${link##*/}"
  done
done

if [ -z "$(linked)" ]; then
  if [ -n "$(git -C "$repo" status --porcelain)" ]; then
    echo "kept $repo: it has local changes" >&2
  else
    rm -rf "$repo"
    echo "deleted $repo"
  fi
fi
