#!/bin/sh
# Install my skills from GitHub into the agents you pick.
# Run: gh api repos/robotjoosen/dotagents/contents/install.sh -H 'Accept: application/vnd.github.raw' | sh
# Clones the repo to ~/.local/share/dotagents (or updates it), then links each of my
# skills into the chosen agents' skills folders. Safe to rerun.
set -eu

repo="$HOME/.local/share/dotagents"
url=git@github.com:robotjoosen/dotagents.git

if [ -d "$repo/.git" ]; then
  git -C "$repo" pull --ff-only --quiet
else
  mkdir -p "$(dirname "$repo")"
  git clone --quiet --depth 1 "$url" "$repo"
fi
. "$repo/agents.sh"

found=$(agents | while IFS='|' read -r name home dir; do
  if [ -d "$home" ]; then echo "$name|$dir"; fi
done)
targets=$(pick "$found" "Install for which agents?") || exit 1

echo "$targets" | while read -r target; do
  mkdir -p "$target"
  echo "== $target"
  my_skills | while read -r name; do
    dest="$target/$name"
    if [ -e "$dest" ] && [ ! -L "$dest" ]; then
      echo "skip $name: $dest exists and is not a link" >&2
      continue
    fi
    ln -sfn "$repo/skills/$name" "$dest"
    echo "linked $name"
  done
done
