# Sourced from the clone by install.sh and uninstall.sh; do not run it.

# Claude Code gets the skills as a plugin, so they show up as rjstack:<skill>.
# The other agents have no such prefix and get one link per skill.
claude_skills="$HOME/.claude/skills"
marketplace=dotagents
plugin="rjstack@$marketplace"

# name|home folder|user-level skills folder
agents() {
  printf '%s\n' \
    "Claude Code|$HOME/.claude|$claude_skills" \
    "Codex|$HOME/.codex|$HOME/.codex/skills" \
    "OpenCode|$HOME/.config/opencode|$HOME/.config/opencode/skills" \
    "Gemini CLI|$HOME/.gemini|$HOME/.gemini/skills" \
    "Copilot CLI|$HOME/.copilot|$HOME/.copilot/skills" \
    "Cursor|$HOME/.cursor|$HOME/.cursor/skills"
}

# My skills: the folders under skills/ that git tracks.
my_skills() {
  git -C "$repo" ls-files skills | cut -d/ -f2 | sort -u | while read -r name; do
    if [ -d "$repo/skills/$name" ]; then echo "$name"; fi
  done
}

# Print the links in skills folder $1 that point into my skills, also to one I since removed.
my_links() {
  for link in "$1"/*; do
    if [ -L "$link" ]; then
      case "$(readlink "$link")" in "$repo/skills/"*) echo "$link" ;; esac
    fi
  done
}

# Remove the links in skills folder $1 to skills that no longer exist.
remove_dead_links() {
  my_links "$1" | while read -r link; do
    if [ ! -e "$link" ]; then
      rm "$link"
      echo "removed link ${link##*/}: the skill no longer exists"
    fi
  done
}

# Remove the links in skills folder $1 that point to one of my skills.
remove_links() {
  my_links "$1" | while read -r link; do
    rm "$link"
    echo "removed link ${link##*/}"
  done
}

has_plugin() {
  command -v claude >/dev/null && claude plugin list </dev/null | grep -qF "$plugin"
}

# Ask which of the given "name|skills folder" lines to use; prints the chosen folders.
pick() {
  found=$1 question=$2
  [ -n "$found" ] || { echo "no agents to choose from" >&2; return 1; }
  echo "$found" | awk -F'|' '{ printf "%d) %s  (%s)\n", NR, $1, $2 }' >&2
  printf '%s Numbers separated by spaces, a for all: ' "$question" >&2
  read -r answer </dev/tty || answer=
  [ "$answer" = a ] && answer=$(seq "$(echo "$found" | wc -l)")
  [ -n "$answer" ] || { echo "nothing selected" >&2; return 1; }
  for n in $answer; do
    dir=$(echo "$found" | awk -F'|' -v n="$n" 'NR == n { print $2 }')
    [ -n "$dir" ] || { echo "no agent numbered $n" >&2; return 1; }
    echo "$dir"
  done
}
