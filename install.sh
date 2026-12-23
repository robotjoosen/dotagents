#!/bin/sh
# Install my skills from GitHub into the agents you pick.
# Run: curl -fsSL https://raw.githubusercontent.com/robotjoosen/dotagents/main/install.sh | sh
# Clones the repo to ~/.local/share/dotagents (or updates it). Claude Code gets the
# rjstack plugin; for the other agents each skill is linked into their skills folder.
# Safe to rerun.
set -eu

repo="$HOME/.local/share/dotagents"
url=https://github.com/robotjoosen/dotagents.git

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

# Install the plugin from the clone, or update it, then drop the unprefixed links older versions made.
# The clone, not the URL: Claude Code 2.1.357 cannot update a marketplace from a SHA-256 repo.
# </dev/null: stdin is the target list, or this script itself.
install_plugin() {
  command -v claude >/dev/null || { echo "claude is not on your PATH" >&2; return 1; }
  claude plugin marketplace add "$repo" </dev/null
  claude plugin marketplace update "$marketplace" </dev/null
  claude plugin install "$plugin" </dev/null
  claude plugin update "$plugin" </dev/null
  remove_links "$claude_skills"
}

echo "$targets" | while read -r target; do
  echo "== $target"
  if [ "$target" = "$claude_skills" ]; then
    install_plugin
    continue
  fi
  mkdir -p "$target"
  remove_dead_links "$target"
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
